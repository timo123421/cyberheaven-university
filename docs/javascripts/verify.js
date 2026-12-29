/*
 * CyberHeaven University (CHU) — Open Campus Cryptographic Certificate Verifier
 *
 * Implements W3C VCDM 2.0 / 1EdTech Open Badges 3.0 Ed25519 DataIntegrityProof
 * (`eddsa-jcs-2022`) verification and W3C Bitstring Status List v1.0 revocation
 * checking in pure browser WebCrypto + Web Streams (with zero third-party deps).
 *
 * Byte-for-byte compatible with `tools/shadow-transcript/` (Python).
 * Dual-export UMD: attaches `globalThis.ChuVerify` in browsers and exports via
 * `module.exports` in Node.js 20+ for automated cross-verification tests.
 */
(function (root, factory) {
  "use strict";
  var api = factory();
  if (typeof module !== "undefined" && module.exports) {
    module.exports = api;
  }
  if (root && typeof root === "object") {
    root.ChuVerify = api;
  }
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  "use strict";

  var RAW_BASE = "https://raw.githubusercontent.com/timo123421/cyberheaven-university/main/";
  var SITE_BASE = "https://timo123421.github.io/cyberheaven-university/";
  var VCDM2_CONTEXT = "https://www.w3.org/ns/credentials/v2";
  var OB3_CONTEXT = "https://purl.imsglobal.org/spec/ob/v3p0/context-3.0.3.json";
  var PROOF_CRYPTOSUITE = "eddsa-jcs-2022";
  var MANDATORY_DISCLAIMER =
    "Certificate of Completion \u2014 CyberHeaven University Open Curriculum. " +
    "Attests successful completion of this course's online assessment. " +
    "Not an accredited academic degree or official academic credit.";

  function getCrypto() {
    if (typeof globalThis !== "undefined" && globalThis.crypto && globalThis.crypto.subtle) {
      return globalThis.crypto.subtle;
    }
    if (typeof require === "function") {
      try {
        var nodeCrypto = require("node:crypto");
        if (nodeCrypto && nodeCrypto.webcrypto && nodeCrypto.webcrypto.subtle) {
          return nodeCrypto.webcrypto.subtle;
        }
      } catch (_) {
        // Ignore when running outside Node.
      }
    }
    return null;
  }

  /**
   * Canonical JSON matching Python:
   *   json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
   * Note: Signed CHU credentials contain zero floating-point values.
   */
  function canonicalizeValue(value) {
    if (value === null || typeof value !== "object") {
      return value;
    }
    if (Array.isArray(value)) {
      return value.map(canonicalizeValue);
    }
    var keys = Object.keys(value).sort(function (a, b) {
      return a < b ? -1 : a > b ? 1 : 0;
    });
    var sorted = {};
    for (var i = 0; i < keys.length; i++) {
      var k = keys[i];
      if (value[k] !== undefined) {
        sorted[k] = canonicalizeValue(value[k]);
      }
    }
    return sorted;
  }

  function canonicalJson(obj) {
    return JSON.stringify(canonicalizeValue(obj));
  }

  function utf8Encode(str) {
    if (typeof TextEncoder !== "undefined") {
      return new TextEncoder().encode(str);
    }
    return new Uint8Array(Buffer.from(str, "utf8"));
  }

  function canonicalJsonBytes(obj) {
    return utf8Encode(canonicalJson(obj));
  }

  function b64urlDecode(encoded) {
    if (typeof encoded !== "string" || encoded.length === 0) {
      throw new Error("Empty base64url input");
    }
    if (!/^[A-Za-z0-9_-]+={0,2}$/.test(encoded)) {
      throw new Error("Invalid characters in base64url string");
    }
    var b64 = encoded.replace(/-/g, "+").replace(/_/g, "/");
    var pad = (4 - (b64.length % 4)) % 4;
    b64 += "=".repeat(pad);

    if (typeof atob === "function") {
      var bin = atob(b64);
      var bytes = new Uint8Array(bin.length);
      for (var i = 0; i < bin.length; i++) {
        bytes[i] = bin.charCodeAt(i);
      }
      return bytes;
    }
    return new Uint8Array(Buffer.from(b64, "base64"));
  }

  function b64urlEncode(bytes) {
    var arr = bytes instanceof Uint8Array ? bytes : new Uint8Array(bytes);
    var b64;
    if (typeof btoa === "function") {
      var bin = "";
      for (var i = 0; i < arr.length; i++) {
        bin += String.fromCharCode(arr[i]);
      }
      b64 = btoa(bin);
    } else {
      b64 = Buffer.from(arr).toString("base64");
    }
    return b64.replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/g, "");
  }

  function bytesToHex(bytes) {
    var out = "";
    for (var i = 0; i < bytes.length; i++) {
      out += bytes[i].toString(16).padStart(2, "0");
    }
    return out;
  }

  function extractRawEd25519PublicKey(issuerKey) {
    if (issuerKey instanceof Uint8Array) {
      if (issuerKey.length === 32) {
        return issuerKey;
      }
      if (issuerKey.length === 34 && issuerKey[0] === 0xed && issuerKey[1] === 0x01) {
        return issuerKey.slice(2);
      }
      throw new Error("Raw Ed25519 public key must be 32 bytes");
    }
    if (typeof issuerKey === "string") {
      var rawStr = issuerKey.startsWith("u") ? issuerKey.slice(1) : issuerKey;
      var decoded = b64urlDecode(rawStr);
      if (decoded.length === 34 && decoded[0] === 0xed && decoded[1] === 0x01) {
        return decoded.slice(2);
      }
      if (decoded.length === 32) {
        return decoded;
      }
      throw new Error("Decoded Ed25519 public key has unexpected length: " + decoded.length);
    }
    if (issuerKey && typeof issuerKey === "object") {
      if (issuerKey.jwk && typeof issuerKey.jwk.x === "string") {
        var jwkBytes = b64urlDecode(issuerKey.jwk.x);
        if (jwkBytes.length !== 32) {
          throw new Error("JWK Ed25519 'x' parameter must decode to 32 bytes");
        }
        return jwkBytes;
      }
      if (typeof issuerKey.x === "string") {
        var directX = b64urlDecode(issuerKey.x);
        if (directX.length !== 32) {
          throw new Error("JWK Ed25519 'x' parameter must decode to 32 bytes");
        }
        return directX;
      }
      if (typeof issuerKey.publicKeyMultibase === "string") {
        return extractRawEd25519PublicKey(issuerKey.publicKeyMultibase);
      }
    }
    throw new Error("Unsupported issuerKey format: expected JWK, issuer-key.json object, multibase string, or 32-byte Uint8Array");
  }

  async function sha256(bytes) {
    var webCrypto = getCrypto();
    if (!webCrypto) {
      throw new Error("WebCrypto SubtleCrypto is unavailable in this environment");
    }
    var digest = await webCrypto.digest("SHA-256", bytes);
    return new Uint8Array(digest);
  }

  async function computeSigningInput(docWithoutProof, proofOptions) {
    var optHash = await sha256(canonicalJsonBytes(proofOptions));
    var docHash = await sha256(canonicalJsonBytes(docWithoutProof));
    var combined = new Uint8Array(64);
    combined.set(optHash, 0);
    combined.set(docHash, 32);
    return combined;
  }

  async function supportsEd25519WebCrypto() {
    var webCrypto = getCrypto();
    if (!webCrypto) {
      return false;
    }
    try {
      var probe = new Uint8Array(32);
      probe[0] = 1;
      await webCrypto.importKey("raw", probe, { name: "Ed25519" }, false, ["verify"]);
      return true;
    } catch (_) {
      return false;
    }
  }

  async function gunzipBytes(compressed) {
    if (typeof DecompressionStream === "function") {
      var stream = new Blob([compressed]).stream().pipeThrough(new DecompressionStream("gzip"));
      var buf = await new Response(stream).arrayBuffer();
      return new Uint8Array(buf);
    }
    if (typeof require === "function") {
      var zlib = require("node:zlib");
      return new Uint8Array(zlib.gunzipSync(Buffer.from(compressed)));
    }
    throw new Error("Gzip decompression (DecompressionStream) is not supported in this browser");
  }

  async function verifyDocumentSignature(signedDocument, issuerKey, expectedVerificationMethod) {
    if (!signedDocument || typeof signedDocument !== "object" || Array.isArray(signedDocument)) {
      return { valid: false, detail: "Document is not a JSON object" };
    }
    var proof = signedDocument.proof;
    if (!proof || typeof proof !== "object" || Array.isArray(proof)) {
      return { valid: false, detail: "Missing or malformed 'proof' block" };
    }
    if (proof.type !== "DataIntegrityProof") {
      return { valid: false, detail: "Unsupported proof type: " + String(proof.type) };
    }
    if (proof.cryptosuite !== PROOF_CRYPTOSUITE) {
      return { valid: false, detail: "Unsupported cryptosuite: " + String(proof.cryptosuite) };
    }

    var expectedVm =
      expectedVerificationMethod ||
      (issuerKey && typeof issuerKey === "object" && (issuerKey.verificationMethod || (issuerKey.jwk && issuerKey.jwk.kid))) ||
      null;
    if (expectedVm && proof.verificationMethod !== expectedVm) {
      return {
        valid: false,
        detail: "verificationMethod mismatch: got " + String(proof.verificationMethod) + ", expected " + String(expectedVm),
      };
    }

    if (typeof proof.proofValue !== "string" || !proof.proofValue.startsWith("u")) {
      return { valid: false, detail: "Missing or non-multibase-'u' proofValue" };
    }

    var sigBytes;
    try {
      sigBytes = b64urlDecode(proof.proofValue.slice(1));
    } catch (err) {
      return { valid: false, detail: "Failed to decode proofValue: " + err.message };
    }
    if (sigBytes.length !== 64) {
      return { valid: false, detail: "Ed25519 signature must be 64 bytes (got " + sigBytes.length + ")" };
    }

    var rawPub;
    try {
      rawPub = extractRawEd25519PublicKey(issuerKey);
    } catch (err) {
      return { valid: false, detail: "Invalid issuer public key: " + err.message };
    }

    var unsigned = {};
    var docKeys = Object.keys(signedDocument);
    for (var i = 0; i < docKeys.length; i++) {
      if (docKeys[i] !== "proof") {
        unsigned[docKeys[i]] = signedDocument[docKeys[i]];
      }
    }

    var proofOptions = {};
    var proofKeys = Object.keys(proof);
    for (var j = 0; j < proofKeys.length; j++) {
      if (proofKeys[j] !== "proofValue") {
        proofOptions[proofKeys[j]] = proof[proofKeys[j]];
      }
    }

    var webCrypto = getCrypto();
    if (!webCrypto) {
      return { valid: false, detail: "WebCrypto SubtleCrypto is unavailable", unsupportedCrypto: true };
    }

    var cryptoKey;
    try {
      cryptoKey = await webCrypto.importKey("raw", rawPub, { name: "Ed25519" }, false, ["verify"]);
    } catch (err) {
      return {
        valid: false,
        detail: "This browser does not support WebCrypto Ed25519 verification (" + err.message + ")",
        unsupportedCrypto: true,
      };
    }

    var signingInput = await computeSigningInput(unsigned, proofOptions);
    var ok = false;
    try {
      ok = await webCrypto.verify({ name: "Ed25519" }, cryptoKey, sigBytes, signingInput);
    } catch (err) {
      return { valid: false, detail: "Ed25519 verification error: " + err.message };
    }

    if (!ok) {
      return { valid: false, detail: "Ed25519 signature verification failed (tampered payload or wrong key)" };
    }
    return { valid: true, detail: "Valid Ed25519 DataIntegrityProof" };
  }

  async function checkBitstringRevocation(credential, statusListCredential, issuerKey) {
    var statusEntry = credential && credential.credentialStatus;
    if (!statusEntry || typeof statusEntry !== "object") {
      return {
        valid: false,
        statusListSignatureValid: false,
        revoked: false,
        statusIndex: null,
        detail: "Credential is missing 'credentialStatus' entry",
      };
    }
    if (statusEntry.type !== "BitstringStatusListEntry") {
      return {
        valid: false,
        statusListSignatureValid: false,
        revoked: false,
        statusIndex: null,
        detail: "Unexpected credentialStatus.type: " + String(statusEntry.type),
      };
    }
    if (!statusListCredential || typeof statusListCredential !== "object") {
      return {
        valid: false,
        statusListSignatureValid: false,
        revoked: false,
        statusIndex: null,
        detail: "Missing BitstringStatusListCredential",
      };
    }
    if (statusListCredential.id !== statusEntry.statusListCredential) {
      return {
        valid: false,
        statusListSignatureValid: false,
        revoked: false,
        statusIndex: null,
        detail:
          "Status list credential id mismatch: got " +
          String(statusListCredential.id) +
          ", expected " +
          String(statusEntry.statusListCredential),
      };
    }
    var slTypes = statusListCredential.type;
    if (!Array.isArray(slTypes) || slTypes.indexOf("BitstringStatusListCredential") === -1) {
      return {
        valid: false,
        statusListSignatureValid: false,
        revoked: false,
        statusIndex: null,
        detail: "Status list credential missing 'BitstringStatusListCredential' type",
      };
    }

    var slSigValid = true;
    if (issuerKey) {
      var slSigRes = await verifyDocumentSignature(statusListCredential, issuerKey);
      slSigValid = slSigRes.valid;
      if (!slSigValid) {
        return {
          valid: false,
          statusListSignatureValid: false,
          revoked: false,
          statusIndex: null,
          detail: "BitstringStatusListCredential signature invalid: " + slSigRes.detail,
        };
      }
    }

    var subj = statusListCredential.credentialSubject;
    if (!subj || subj.type !== "BitstringStatusList") {
      return {
        valid: false,
        statusListSignatureValid: slSigValid,
        revoked: false,
        statusIndex: null,
        detail: "Status list credentialSubject.type must be 'BitstringStatusList'",
      };
    }
    if (subj.statusPurpose !== statusEntry.statusPurpose) {
      return {
        valid: false,
        statusListSignatureValid: slSigValid,
        revoked: false,
        statusIndex: null,
        detail: "statusPurpose mismatch between credential entry and status list",
      };
    }

    var idxRaw = String(statusEntry.statusListIndex);
    if (!/^\d+$/.test(idxRaw)) {
      return {
        valid: false,
        statusListSignatureValid: slSigValid,
        revoked: false,
        statusIndex: null,
        detail: "Invalid statusListIndex: " + idxRaw,
      };
    }
    var idx = Number(idxRaw);

    var encoded = subj.encodedList;
    if (typeof encoded !== "string" || !encoded.startsWith("u")) {
      return {
        valid: false,
        statusListSignatureValid: slSigValid,
        revoked: false,
        statusIndex: idx,
        detail: "encodedList must be a multibase 'u' (base64url) string",
      };
    }

    var rawBytes;
    try {
      var compressed = b64urlDecode(encoded.slice(1));
      rawBytes = await gunzipBytes(compressed);
    } catch (err) {
      return {
        valid: false,
        statusListSignatureValid: slSigValid,
        revoked: false,
        statusIndex: idx,
        detail: "Failed to decompress bitstring status list: " + err.message,
      };
    }

    var maxBits = rawBytes.length * 8;
    if (idx < 0 || idx >= maxBits) {
      return {
        valid: false,
        statusListSignatureValid: slSigValid,
        revoked: false,
        statusIndex: idx,
        detail: "Bitstring index " + idx + " out of bounds [0, " + (maxBits - 1) + "]",
      };
    }

    var byteIdx = idx >> 3;
    var bitMask = 1 << (7 - (idx & 7));
    var revoked = (rawBytes[byteIdx] & bitMask) !== 0;

    return {
      valid: slSigValid && !revoked,
      statusListSignatureValid: slSigValid,
      revoked: revoked,
      statusIndex: idx,
      detail: revoked
        ? "Credential REVOKED at BitstringStatusList index " + idx + " (bit=1)"
        : "Credential active at BitstringStatusList index " + idx + " (bit=0)",
    };
  }

  function extractSummary(credential) {
    var subj = (credential && credential.credentialSubject) || {};
    var ach = subj.achievement || {};
    var issuerObj = credential && credential.issuer;
    var issuerId = typeof issuerObj === "string" ? issuerObj : (issuerObj && issuerObj.id) || "";
    var issuerName = (issuerObj && typeof issuerObj === "object" && issuerObj.name) || "CyberHeaven University (Open Curriculum)";
    var proof = (credential && credential.proof) || {};
    var status = (credential && credential.credentialStatus) || {};

    return {
      certificateId: subj.certificateId || (credential && credential.id) || "",
      credentialKind: subj.credentialKind || "course",
      learnerName: subj.name || subj.id || "Open Campus Learner",
      githubLogin: subj.githubLogin || "",
      courseCode: ach.code || "",
      achievementName: ach.name || (credential && credential.name) || "Open Curriculum Certificate",
      achievementDescription: ach.description || "",
      ectsReference: ach.ectsReference !== undefined ? ach.ectsReference : null,
      assessmentSummary: subj.assessmentSummary || null,
      issuedAt: (credential && credential.validFrom) || "",
      validUntil: (credential && credential.validUntil) || null,
      statusIndex: status.statusListIndex !== undefined ? Number(status.statusListIndex) : null,
      issuerDid: issuerId,
      issuerName: issuerName,
      verificationMethod: proof.verificationMethod || "",
      cryptosuite: proof.cryptosuite || "",
      disclaimer: subj.openCampusDisclaimer || MANDATORY_DISCLAIMER,
    };
  }

  async function verifyCredential(opts) {
    var credential = opts && opts.credential;
    var statusListCredential = opts && opts.statusListCredential;
    var issuerKey = opts && opts.issuerKey;
    var nowDate = (opts && opts.now instanceof Date) ? opts.now : new Date();

    var errors = [];
    var checks = {};
    var summary = extractSummary(credential);

    // 1. Structural VCDM 2.0 / Open Badges 3.0 check
    var ctx = credential && credential["@context"];
    var types = credential && credential.type;
    var schemaOk =
      !!credential &&
      typeof credential === "object" &&
      Array.isArray(ctx) &&
      ctx.indexOf(VCDM2_CONTEXT) !== -1 &&
      ctx.indexOf(OB3_CONTEXT) !== -1 &&
      Array.isArray(types) &&
      types.indexOf("VerifiableCredential") !== -1 &&
      types.indexOf("OpenBadgeCredential") !== -1 &&
      typeof credential.validFrom === "string" &&
      !!credential.credentialSubject &&
      typeof credential.credentialSubject === "object";
    checks.vcdm2_ob3_schema = schemaOk;
    if (!schemaOk) {
      errors.push("Credential fails W3C VCDM 2.0 / Open Badges 3.0 structural schema check");
    }

    // 2. Issuer DID alignment (if issuerKey specifies issuerDid)
    var expectedIssuerDid = issuerKey && typeof issuerKey === "object" ? issuerKey.issuerDid : null;
    if (expectedIssuerDid) {
      var issuerOk = summary.issuerDid === expectedIssuerDid;
      checks.issuer_did = issuerOk;
      if (!issuerOk) {
        errors.push("Issuer DID mismatch: got " + String(summary.issuerDid) + ", expected " + String(expectedIssuerDid));
      }
    }

    // 3. Ed25519 DataIntegrityProof signature verification
    var sigRes = await verifyDocumentSignature(credential, issuerKey);
    var signatureValid = sigRes.valid;
    checks.ed25519_signature = signatureValid;
    if (!signatureValid) {
      errors.push(sigRes.detail);
    }

    // 4. Validity window check
    var timeOk = true;
    try {
      var vfMs = Date.parse(credential.validFrom);
      if (Number.isNaN(vfMs)) {
        timeOk = false;
        errors.push("Invalid validFrom timestamp: " + String(credential.validFrom));
      } else if (nowDate.getTime() < vfMs) {
        timeOk = false;
        errors.push("Credential is not yet valid (validFrom=" + credential.validFrom + ")");
      }
      if (credential.validUntil) {
        var vuMs = Date.parse(credential.validUntil);
        if (Number.isNaN(vuMs)) {
          timeOk = false;
          errors.push("Invalid validUntil timestamp: " + String(credential.validUntil));
        } else if (nowDate.getTime() > vuMs) {
          timeOk = false;
          errors.push("Credential has expired (validUntil=" + credential.validUntil + ")");
        }
      }
    } catch (err) {
      timeOk = false;
      errors.push("Validity timestamp check failed: " + err.message);
    }
    checks.validity_window = timeOk;

    // 5. Bitstring Status List revocation & signature verification
    var statusListSignatureValid = false;
    var revoked = false;
    if (statusListCredential) {
      var revRes = await checkBitstringRevocation(credential, statusListCredential, issuerKey);
      statusListSignatureValid = revRes.statusListSignatureValid;
      revoked = revRes.revoked;
      checks.status_list_signature = statusListSignatureValid;
      checks.bitstring_status_active = revRes.valid;
      if (!revRes.valid) {
        errors.push(revRes.detail);
      }
    } else if (credential && credential.credentialStatus) {
      checks.status_list_signature = false;
      checks.bitstring_status_active = false;
      errors.push("Status list credential not supplied; revocation status unverified");
    } else {
      statusListSignatureValid = true;
    }

    // 6. Canonical digest for audit inspector
    var canonicalDigestHex = "";
    try {
      if (credential && typeof credential === "object") {
        var unsignedCopy = {};
        var ks = Object.keys(credential);
        for (var i = 0; i < ks.length; i++) {
          if (ks[i] !== "proof") {
            unsignedCopy[ks[i]] = credential[ks[i]];
          }
        }
        canonicalDigestHex = bytesToHex(await sha256(canonicalJsonBytes(unsignedCopy)));
      }
    } catch (_) {
      canonicalDigestHex = "";
    }

    var valid =
      schemaOk &&
      signatureValid &&
      timeOk &&
      statusListSignatureValid &&
      !revoked &&
      errors.length === 0;

    return {
      valid: valid,
      signatureValid: signatureValid,
      statusListSignatureValid: statusListSignatureValid,
      revoked: revoked,
      unsupportedCrypto: !!sigRes.unsupportedCrypto,
      errors: errors,
      checks: checks,
      canonicalDigestSha256: canonicalDigestHex,
      summary: summary,
    };
  }

  // =========================================================================
  // Browser Interactive UI Controller (`docs/campus/verify.md`)
  // Strictly zero innerHTML with untrusted data (DOM builders + textContent).
  // =========================================================================

  function el(tag, attrs, text) {
    var node = document.createElement(tag);
    if (attrs) {
      var keys = Object.keys(attrs);
      for (var i = 0; i < keys.length; i++) {
        var k = keys[i];
        var v = attrs[k];
        if (v === null || v === undefined || v === false) {
          continue;
        }
        if (k === "className") {
          node.className = v;
        } else if (k === "textContent") {
          node.textContent = String(v);
        } else if (k === "href" || k === "src") {
          if (isSafeUrl(String(v))) {
            node.setAttribute(k, String(v));
          }
        } else {
          node.setAttribute(k, String(v));
        }
      }
    }
    if (text !== undefined && text !== null) {
      node.textContent = String(text);
    }
    return node;
  }

  function isSafeUrl(url) {
    return (
      url.startsWith("https://") ||
      url.startsWith("http://localhost") ||
      url.startsWith("http://127.0.0.1") ||
      url.startsWith("/") ||
      url.startsWith("./") ||
      url.startsWith("../") ||
      url.startsWith("#") ||
      url.startsWith("blob:")
    );
  }

  function isSafeCertId(id) {
    return typeof id === "string" && /^[A-Za-z0-9._-]{3,128}$/.test(id);
  }

  function formatUtcDate(iso) {
    if (!iso) {
      return "\u2014";
    }
    var d = new Date(iso);
    if (Number.isNaN(d.getTime())) {
      return String(iso);
    }
    return d.toLocaleDateString("en-GB", {
      year: "numeric",
      month: "long",
      day: "numeric",
      timeZone: "UTC",
    }) + " (UTC)";
  }

  function buildLinkedInUrl(summary, certId) {
    var verifyUrl = SITE_BASE + "campus/verify/?id=" + encodeURIComponent(certId || summary.certificateId || "");
    var d = summary.issuedAt ? new Date(summary.issuedAt) : null;
    var params = new URLSearchParams();
    params.set("startTask", "CERTIFICATION_NAME");
    params.set("name", summary.achievementName + " (CHU Open Curriculum)");
    params.set("organizationName", "CyberHeaven University (Open Curriculum)");
    if (d && !Number.isNaN(d.getTime())) {
      params.set("issueYear", String(d.getUTCFullYear()));
      params.set("issueMonth", String(d.getUTCMonth() + 1));
    }
    params.set("certUrl", verifyUrl);
    if (certId || summary.certificateId) {
      params.set("certId", certId || summary.certificateId);
    }
    return "https://www.linkedin.com/profile/add?" + params.toString();
  }

  async function fetchJson(url) {
    var res = await fetch(url, { cache: "no-store" });
    if (!res.ok) {
      var err = new Error("HTTP " + res.status + " fetching " + url);
      err.status = res.status;
      throw err;
    }
    return res.json();
  }

  async function loadIssuerKey(mount) {
    var localPath = (mount && mount.getAttribute("data-issuer-key")) || "../issuer-key.json";
    try {
      return await fetchJson(localPath);
    } catch (_) {
      return await fetchJson(RAW_BASE + "docs/campus/issuer-key.json");
    }
  }

  function renderUnsupportedNotice(container, certId) {
    container.textContent = "";
    var box = el("div", { className: "chu-alert chu-alert--warn" });
    box.appendChild(el("h3", null, "Browser Missing Native WebCrypto Ed25519 / Gzip Support"));
    box.appendChild(
      el(
        "p",
        null,
        "Your current browser does not expose native WebCrypto Ed25519 or DecompressionStream('gzip'). " +
          "Use a modern Chrome 113+, Firefox 129+, Safari 17+, or Edge browser \u2014 or verify offline from a repository clone with Node.js 20+:"
      )
    );
    var pre = el("pre", { className: "chu-code-block" });
    var cmd =
      "node -e \"const v=require('./docs/javascripts/verify.js'),fs=require('fs'),r=p=>JSON.parse(fs.readFileSync(p,'utf8'));" +
      "v.verifyCredential({credential:r('certificates/" +
      (certId || "<cert-id>") +
      ".json'),statusListCredential:r('certificates/status.json'),issuerKey:r('docs/campus/issuer-key.json')})" +
      ".then(x=>console.log(JSON.stringify({valid:x.valid,revoked:x.revoked,errors:x.errors},null,2)))\"";
    pre.appendChild(el("code", null, cmd));
    box.appendChild(pre);
    container.appendChild(box);
  }

  function renderVerificationResult(outputEl, result, credential, certId, assetPrefix) {
    outputEl.textContent = "";
    var s = result.summary;

    if (result.unsupportedCrypto) {
      renderUnsupportedNotice(outputEl, certId || s.certificateId);
      return;
    }

    // 1. Status Banner
    var statusVariant = result.valid
      ? "valid"
      : result.revoked
      ? "revoked"
      : "invalid";
    var statusTitle = result.valid
      ? "Cryptographically Verified \u2014 Active Credential"
      : result.revoked
      ? "REVOKED \u2014 Credential Invalidated on Status List"
      : "Verification Failed \u2014 Invalid or Tampered Credential";

    var banner = el("div", {
      className: "chu-verify-banner chu-verify-banner--" + statusVariant,
      role: "status",
      "aria-live": "polite",
    });
    var bannerHead = el("div", { className: "chu-verify-banner__head" });
    bannerHead.appendChild(
      el("span", { className: "chu-badge chu-badge--" + statusVariant }, result.valid ? "VERIFIED" : result.revoked ? "REVOKED" : "INVALID")
    );
    bannerHead.appendChild(el("h2", { className: "chu-verify-banner__title" }, statusTitle));
    banner.appendChild(bannerHead);

    var checksRow = el("div", { className: "chu-verify-checks" });
    var checkSpecs = [
      ["vcdm2_ob3_schema", "W3C VCDM 2.0 / OB3"],
      ["ed25519_signature", "Ed25519 Proof"],
      ["status_list_signature", "Status List Sig"],
      ["bitstring_status_active", result.revoked ? "Revoked (Bit=1)" : "Active (Bit=0)"],
      ["validity_window", "Validity Window"],
    ];
    for (var i = 0; i < checkSpecs.length; i++) {
      var key = checkSpecs[i][0];
      var label = checkSpecs[i][1];
      if (result.checks[key] !== undefined) {
        var passed = !!result.checks[key];
        checksRow.appendChild(
          el(
            "span",
            { className: "chu-check-pill chu-check-pill--" + (passed ? "pass" : "fail") },
            (passed ? "\u2713 " : "\u2717 ") + label
          )
        );
      }
    }
    banner.appendChild(checksRow);

    if (result.errors.length > 0) {
      var errList = el("ul", { className: "chu-verify-errors" });
      for (var e = 0; e < result.errors.length; e++) {
        errList.appendChild(el("li", null, result.errors[e]));
      }
      banner.appendChild(errList);
    }
    outputEl.appendChild(banner);

    // 2. Action Bar (screen-only, hidden in print)
    var actions = el("div", { className: "chu-verify-actions chu-no-print" });

    var printBtn = el("button", { type: "button", className: "chu-btn chu-btn--primary" }, "Print / Save as PDF");
    printBtn.addEventListener("click", function () {
      window.print();
    });
    actions.appendChild(printBtn);

    if (result.valid) {
      var liUrl = buildLinkedInUrl(s, certId || s.certificateId);
      actions.appendChild(
        el(
          "a",
          {
            href: liUrl,
            target: "_blank",
            rel: "noopener noreferrer",
            className: "chu-btn chu-btn--secondary",
          },
          "Add to LinkedIn"
        )
      );
    }

    if (certId && isSafeCertId(certId)) {
      actions.appendChild(
        el(
          "a",
          {
            href: RAW_BASE + "certificates/" + encodeURIComponent(certId) + ".svg",
            target: "_blank",
            rel: "noopener noreferrer",
            className: "chu-btn chu-btn--ghost",
          },
          "Official Certificate SVG"
        )
      );
    }

    var dlBtn = el("button", { type: "button", className: "chu-btn chu-btn--ghost" }, "Download Signed JSON-LD");
    dlBtn.addEventListener("click", function () {
      var blob = new Blob([JSON.stringify(credential, null, 2)], { type: "application/ld+json" });
      var url = URL.createObjectURL(blob);
      var a = el("a", { href: url, download: (certId || s.certificateId || "chu-certificate") + ".json" });
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      setTimeout(function () {
        URL.revokeObjectURL(url);
      }, 1500);
    });
    actions.appendChild(dlBtn);

    if (certId && isSafeCertId(certId)) {
      var copyBtn = el("button", { type: "button", className: "chu-btn chu-btn--ghost" }, "Copy Verify Link");
      copyBtn.addEventListener("click", function () {
        var shareUrl = SITE_BASE + "campus/verify/?id=" + encodeURIComponent(certId);
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(shareUrl).then(function () {
            copyBtn.textContent = "Link Copied";
            setTimeout(function () {
              copyBtn.textContent = "Copy Verify Link";
            }, 2000);
          });
        }
      });
      actions.appendChild(copyBtn);
    }

    outputEl.appendChild(actions);

    // 3. Official Printable Diploma / Certificate Sheet
    var certStage = el("section", {
      className: "chu-cert-stage" + (result.revoked ? " chu-cert-stage--revoked" : !result.valid ? " chu-cert-stage--invalid" : ""),
      "aria-label": "Official Certificate Preview",
    });

    var frameImg = el("img", {
      className: "chu-cert-stage__frame",
      src: assetPrefix + "brand/certificate-frame.svg",
      alt: "",
      "aria-hidden": "true",
    });
    certStage.appendChild(frameImg);

    var overlay = el("div", { className: "chu-cert-overlay" });

    // Main typography zone (aligned to certificate-frame.svg safe zone y=220..565)
    var bodyZone = el("div", { className: "chu-cert-body" });
    var kindLabelMap = {
      course: "CERTIFICATE OF COURSE COMPLETION",
      year: "CERTIFICATE OF YEAR-LEVEL COMPLETION",
      program: "CERTIFICATE OF FULL PROGRAM COMPLETION",
      honors: "CERTIFICATE OF INTEGRATED HONORS COMPLETION",
      endorsement: "CERTIFICATE OF TRACK ENDORSEMENT",
    };
    bodyZone.appendChild(
      el("p", { className: "chu-cert-kicker" }, kindLabelMap[s.credentialKind] || "CERTIFICATE OF COMPLETION")
    );
    bodyZone.appendChild(el("p", { className: "chu-cert-preamble" }, "This certifies that"));
    bodyZone.appendChild(el("h3", { className: "chu-cert-learner" }, s.learnerName));
    if (s.githubLogin) {
      bodyZone.appendChild(el("p", { className: "chu-cert-handle" }, "GitHub: @" + s.githubLogin));
    }
    bodyZone.appendChild(
      el("p", { className: "chu-cert-preamble" }, "has successfully satisfied the online assessment requirements for")
    );
    bodyZone.appendChild(
      el(
        "h4",
        { className: "chu-cert-achievement" },
        s.courseCode && s.achievementName.indexOf(s.courseCode) !== 0
          ? s.courseCode + " \u2014 " + s.achievementName
          : s.achievementName
      )
    );

    if (s.assessmentSummary) {
      var detailParts = [];
      if (typeof s.assessmentSummary.examScorePercent === "number") {
        detailParts.push("Graded Exam: " + s.assessmentSummary.examScorePercent + "%");
      }
      if (s.ectsReference !== null && s.ectsReference !== undefined) {
        detailParts.push("Curriculum Reference: " + s.ectsReference + " ECTS equiv.");
      }
      if (Array.isArray(s.assessmentSummary.completedCourses) && s.assessmentSummary.completedCourses.length > 0) {
        detailParts.push(s.assessmentSummary.completedCourses.length + " Verified Units Completed");
      }
      if (s.assessmentSummary.assignmentCommit) {
        detailParts.push("Artifact Commit: " + String(s.assessmentSummary.assignmentCommit).slice(0, 10));
      }
      if (detailParts.length > 0) {
        bodyZone.appendChild(el("p", { className: "chu-cert-metrics" }, detailParts.join("  \u2022  ")));
      }
    }

    if (result.revoked) {
      bodyZone.appendChild(el("div", { className: "chu-cert-watermark-stamp" }, "REVOKED"));
    } else if (!result.valid) {
      bodyZone.appendChild(el("div", { className: "chu-cert-watermark-stamp" }, "UNVERIFIED"));
    }
    overlay.appendChild(bodyZone);

    // Footer row (metadata left, official CHU seal center, verification badge right)
    var footerRow = el("div", { className: "chu-cert-footer" });

    var metaCol = el("div", { className: "chu-cert-meta" });
    metaCol.appendChild(el("div", { className: "chu-cert-meta__line" }, "Issued: " + formatUtcDate(s.issuedAt)));
    metaCol.appendChild(el("div", { className: "chu-cert-meta__line chu-mono" }, "ID: " + (s.certificateId || certId || "\u2014")));
    metaCol.appendChild(el("div", { className: "chu-cert-meta__label" }, "ED25519 CRYPTOGRAPHICALLY SIGNED"));
    footerRow.appendChild(metaCol);

    var sealCol = el("div", { className: "chu-cert-seal-wrap" });
    sealCol.appendChild(
      el("img", {
        className: "chu-cert-seal",
        src: assetPrefix + "brand/chu-seal.svg",
        alt: "Official Seal of CyberHeaven University",
      })
    );
    footerRow.appendChild(sealCol);

    var qrCol = el("div", { className: "chu-cert-qr-box" });
    qrCol.appendChild(
      el("div", { className: "chu-cert-qr-status chu-cert-qr-status--" + statusVariant }, result.valid ? "ED25519 VALID" : result.revoked ? "REVOKED" : "INVALID")
    );
    qrCol.appendChild(
      el("div", { className: "chu-cert-qr-caption" }, "Verify at timo123421.github.io/cyberheaven-university/campus/verify/")
    );
    if (s.statusIndex !== null && !Number.isNaN(s.statusIndex)) {
      qrCol.appendChild(el("div", { className: "chu-cert-qr-idx chu-mono" }, "Status Bit #" + s.statusIndex));
    }
    footerRow.appendChild(qrCol);
    overlay.appendChild(footerRow);

    // Mandatory honest disclaimer footer band
    var discBand = el("div", { className: "chu-cert-disclaimer" }, s.disclaimer || MANDATORY_DISCLAIMER);
    overlay.appendChild(discBand);

    certStage.appendChild(overlay);
    outputEl.appendChild(certStage);

    // 4. Cryptographic Proof Inspector (collapsible, screen-only)
    var detailsEl = el("details", { className: "chu-inspector chu-no-print" });
    detailsEl.appendChild(el("summary", null, "Cryptographic Proof & Bitstring Audit Details"));
    var dl = el("dl", { className: "chu-kv-list" });
    var pairs = [
      ["Issuer DID", s.issuerDid || "\u2014"],
      ["Verification Method", s.verificationMethod || "\u2014"],
      ["Cryptosuite", s.cryptosuite || "\u2014"],
      ["Canonical Payload SHA-256", result.canonicalDigestSha256 || "\u2014"],
      ["Status List Index", s.statusIndex !== null ? String(s.statusIndex) : "\u2014"],
      ["Revocation Bit", result.revoked ? "1 (REVOKED)" : "0 (ACTIVE)"],
    ];
    for (var p = 0; p < pairs.length; p++) {
      dl.appendChild(el("dt", null, pairs[p][0]));
      dl.appendChild(el("dd", { className: "chu-mono" }, pairs[p][1]));
    }
    detailsEl.appendChild(dl);
    var jsonPre = el("pre", { className: "chu-code-block chu-code-block--scroll" });
    jsonPre.appendChild(el("code", null, JSON.stringify(credential, null, 2)));
    detailsEl.appendChild(jsonPre);
    outputEl.appendChild(detailsEl);
  }

  async function initVerifyApp() {
    if (typeof document === "undefined") {
      return;
    }
    var mount = document.getElementById("chu-verify-app");
    if (!mount || mount.getAttribute("data-initialized") === "true") {
      return;
    }
    mount.setAttribute("data-initialized", "true");

    var assetPrefix = mount.getAttribute("data-assets") || "../../assets/";
    mount.textContent = "";

    // Build lookup + manual JSON controls cleanly via DOM
    var panel = el("div", { className: "chu-panel chu-no-print" });
    var form = el("form", { className: "chu-inline-form", id: "chu-verify-lookup-form" });
    var label = el("label", { for: "chu-cert-id-input", className: "chu-sr-only" }, "Certificate ID");
    var input = el("input", {
      id: "chu-cert-id-input",
      type: "text",
      className: "chu-input chu-mono",
      placeholder: "Enter Certificate ID (e.g. chu-mth-121-2027-abc123)",
      autocomplete: "off",
      spellcheck: "false",
    });
    var submitBtn = el("button", { type: "submit", className: "chu-btn chu-btn--primary" }, "Verify Certificate");
    form.appendChild(label);
    form.appendChild(input);
    form.appendChild(submitBtn);
    panel.appendChild(form);

    // Offline / manual pasted JSON verifier toggle
    var pasteDetails = el("details", { className: "chu-paste-verifier" });
    pasteDetails.appendChild(el("summary", null, "Or paste a signed Certificate JSON-LD directly (offline verification)"));
    var pasteArea = el("textarea", {
      id: "chu-cert-json-input",
      className: "chu-textarea chu-mono",
      rows: "8",
      placeholder: "{\n  \"@context\": [...],\n  \"type\": [\"VerifiableCredential\", \"OpenBadgeCredential\"],\n  \"proof\": { ... }\n}",
    });
    var pasteActions = el("div", { className: "chu-paste-actions" });
    var verifyJsonBtn = el("button", { type: "button", className: "chu-btn chu-btn--secondary" }, "Verify Pasted JSON");
    pasteActions.appendChild(verifyJsonBtn);
    pasteDetails.appendChild(pasteArea);
    pasteDetails.appendChild(pasteActions);
    panel.appendChild(pasteDetails);

    mount.appendChild(panel);

    var outputEl = el("div", { className: "chu-verify-output", id: "chu-verify-output" });
    mount.appendChild(outputEl);

    async function runLookupById(rawId) {
      var certId = (rawId || "").trim();
      outputEl.textContent = "";
      if (!isSafeCertId(certId)) {
        var warn = el("div", { className: "chu-alert chu-alert--warn" });
        warn.appendChild(el("p", null, "Please enter a valid Certificate ID (letters, digits, '.', '_' or '-', 3\u2013128 chars)."));
        outputEl.appendChild(warn);
        return;
      }

      outputEl.appendChild(el("p", { className: "chu-loading" }, "Fetching signed credential, issuer public key, and revocation bitstring\u2026"));

      try {
        var cryptoOk = await supportsEd25519WebCrypto();
        if (!cryptoOk) {
          renderUnsupportedNotice(outputEl, certId);
          return;
        }
        var issuerKey = await loadIssuerKey(mount);
        var statusUrl = issuerKey.statusListUrl || RAW_BASE + "certificates/status.json";
        var certUrl = RAW_BASE + "certificates/" + encodeURIComponent(certId) + ".json";

        var settled = await Promise.all([fetchJson(certUrl), fetchJson(statusUrl)]);
        var credential = settled[0];
        var statusList = settled[1];

        var res = await verifyCredential({
          credential: credential,
          statusListCredential: statusList,
          issuerKey: issuerKey,
        });
        renderVerificationResult(outputEl, res, credential, certId, assetPrefix);
      } catch (err) {
        outputEl.textContent = "";
        var box = el("div", { className: "chu-alert chu-alert--error" });
        if (err && err.status === 404) {
          box.appendChild(el("h3", null, "Certificate Not Found"));
          box.appendChild(
            el(
              "p",
              null,
              "No public certificate record exists for ID \"" +
                certId +
                "\". Verify the ID spelling or confirm that the issuance workflow has completed."
            )
          );
        } else {
          box.appendChild(el("h3", null, "Verification Lookup Error"));
          box.appendChild(el("p", null, err ? err.message : "Unexpected error loading certificate data."));
        }
        outputEl.appendChild(box);
      }
    }

    async function runPastedJson() {
      var raw = (pasteArea.value || "").trim();
      outputEl.textContent = "";
      if (!raw) {
        outputEl.appendChild(el("div", { className: "chu-alert chu-alert--warn" }, "Paste a signed credential JSON document first."));
        return;
      }
      var parsed;
      try {
        parsed = JSON.parse(raw);
      } catch (err) {
        outputEl.appendChild(el("div", { className: "chu-alert chu-alert--error" }, "Invalid JSON: " + err.message));
        return;
      }

      outputEl.appendChild(el("p", { className: "chu-loading" }, "Verifying Ed25519 proof and live status list\u2026"));
      try {
        var cryptoOk = await supportsEd25519WebCrypto();
        if (!cryptoOk) {
          renderUnsupportedNotice(outputEl, parsed && parsed.credentialSubject && parsed.credentialSubject.certificateId);
          return;
        }
        var issuerKey = await loadIssuerKey(mount);
        var statusList = null;
        try {
          var statusUrl = issuerKey.statusListUrl || RAW_BASE + "certificates/status.json";
          statusList = await fetchJson(statusUrl);
        } catch (_) {
          statusList = null;
        }
        var res = await verifyCredential({
          credential: parsed,
          statusListCredential: statusList,
          issuerKey: issuerKey,
        });
        var cid = parsed && parsed.credentialSubject && parsed.credentialSubject.certificateId;
        renderVerificationResult(outputEl, res, parsed, cid || "", assetPrefix);
      } catch (err) {
        outputEl.textContent = "";
        outputEl.appendChild(el("div", { className: "chu-alert chu-alert--error" }, "Verification error: " + err.message));
      }
    }

    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var val = input.value.trim();
      if (val && typeof window !== "undefined" && window.history && window.history.replaceState) {
        var nextUrl = new URL(window.location.href);
        nextUrl.searchParams.set("id", val);
        window.history.replaceState(null, "", nextUrl.toString());
      }
      runLookupById(val);
    });

    verifyJsonBtn.addEventListener("click", runPastedJson);

    var params = new URLSearchParams(window.location.search);
    var initialId = params.get("id");
    if (initialId) {
      input.value = initialId.trim();
      runLookupById(initialId.trim());
    } else {
      var hint = el("div", { className: "chu-empty-state" });
      hint.appendChild(el("p", null, "Enter a CyberHeaven University Open Campus Certificate ID above, or paste a signed W3C VCDM 2.0 / Open Badges 3.0 JSON-LD credential to inspect its Ed25519 cryptographic proof and Bitstring Status List revocation state directly in your browser."));
      outputEl.appendChild(hint);
    }
  }

  if (typeof document !== "undefined") {
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", initVerifyApp);
    } else {
      initVerifyApp();
    }
    if (typeof window !== "undefined" && window.document$ && typeof window.document$.subscribe === "function") {
      window.document$.subscribe(initVerifyApp);
    }
  }

  return {
    canonicalJson: canonicalJson,
    canonicalJsonBytes: canonicalJsonBytes,
    b64urlDecode: b64urlDecode,
    b64urlEncode: b64urlEncode,
    extractRawEd25519PublicKey: extractRawEd25519PublicKey,
    computeSigningInput: computeSigningInput,
    verifyDocumentSignature: verifyDocumentSignature,
    checkBitstringRevocation: checkBitstringRevocation,
    verifyCredential: verifyCredential,
    initVerifyApp: initVerifyApp,
    MANDATORY_DISCLAIMER: MANDATORY_DISCLAIMER,
  };
});
