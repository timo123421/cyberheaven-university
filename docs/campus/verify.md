---
title: "Verify Certificate — Ed25519 & W3C Bitstring Status List Verifier"
last_verified: "2026-12-29"
---

# Cryptographic Certificate Verifier

Verify any CyberHeaven University Open Campus certificate using native WebCrypto **Ed25519** (`eddsa-jcs-2022`) and **W3C Bitstring Status List v1.0** revocation checking. There is no CHU-operated server: the cryptographic Ed25519 signatures are verified locally in your browser using public JSON fetched from GitHub, and CHU runs no tracking or analytics.

Pass a certificate ID via `?id=<certificate-id>`, enter an ID below, or paste a signed W3C VCDM 2.0 / Open Badges 3.0 JSON-LD credential for offline inspection.

<div id="chu-verify-app" data-issuer-key="../issuer-key.json" data-assets="../../assets/">
  <div class="chu-loading">Initializing Ed25519 Certificate Verifier&hellip;</div>
</div>

<noscript>
  <div class="chu-alert chu-alert--warn">
    JavaScript with WebCrypto Ed25519 is required for in-browser cryptographic verification. To verify offline from a repository clone (Node.js 20+), see the offline command below.
  </div>
</noscript>

---

## Verification Scope & Mandatory Disclaimer

- **What Cryptographic Verification Proves:** A green **VERIFIED** badge proves mathematically that (1) the credential JSON was signed by CyberHeaven University Open Campus's published Ed25519 key (`docs/campus/issuer-key.json`), (2) no field has been altered since issuance, (3) the signed `certificates/status.json` Bitstring Status List is authentic, and (4) the certificate's revocation bit equals `0` (active).
- **Mandatory Institutional Notice:** *Certificate of Completion — CyberHeaven University Open Curriculum. Attests successful completion of this course's online assessment. Not an accredited academic degree or official academic credit.*
- **Revocation Propagation Delay:** newly committed revocations reach `raw.githubusercontent.com` CDN caches within about 5 minutes (they are visible immediately through the GitHub Contents API), so a freshly revoked certificate may briefly still show as valid in the browser verifier.
- **Offline Command-Line Verification (Node.js 20+, from a repository clone):**

  ```bash
  node -e "const v=require('./docs/javascripts/verify.js'),fs=require('fs'),r=p=>JSON.parse(fs.readFileSync(p,'utf8'));v.verifyCredential({credential:r('certificates/<cert-id>.json'),statusListCredential:r('certificates/status.json'),issuerKey:r('docs/campus/issuer-key.json')}).then(x=>console.log(JSON.stringify({valid:x.valid,revoked:x.revoked,errors:x.errors},null,2)))"
  ```

  The Python reference CLI (`tools/shadow-transcript/cli.py verify --public-key <pub.pem> --vc <cert.json> --status-list <status.json>`) is also available; see [Dual Shadow Transcript Architecture](../assessment/shadow-transcript.md).
