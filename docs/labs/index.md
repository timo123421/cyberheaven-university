---
title: "Executable & Source-Only Security Labs"
last_verified: "2026-12-29"
---

# CyberHeaven University — Executable & Source-Only Security Labs

![CyberHeaven University Executable Security Labs Portal](../assets/images/institution/portal-labs.webp)

CyberHeaven University's **Math-to-Metal Traceability** doctrine pairs every mathematical theorem, statistical estimator, cryptographic protocol, and distributed-systems invariant with tangible software artifacts. To uphold strict scientific honesty across this Curriculum-as-Code repository (Edition `v1.1`, verified `2026-12-29`), all laboratory artifacts are explicitly partitioned into two verification tiers:

1. **Verified Runnable Python Labs (`labs/python/`, tested via `tests/labs/`):** Ten self-contained Python 3.12 security, cryptography, statistics, risk-economics, and consensus laboratories continuously executed and verified via `python -m pytest -q labs tests/labs` using `numpy`, `scipy`, `cryptography`, and `pytest`.
2. **Source-Only Uncompiled Labs (`labs/source-only/`):** Five complete, idiomatic source artifacts in **Lean 4**, **Rocq 9.3.0**, **TLA+**, **Rust / Verus**, and **Tartarus-Lite IaC** (`OpenTofu`, `Kubernetes + SPIFFE/SPIRE`, `NixOS Flake`). Every source-only file carries an explicit uncompiled status banner because external proof assistants, Rust/Verus, and virtualization toolchains are not installed on this documentation host; these artifacts are designed for mechanical checking inside the **HeavenForge Formal Verification Foundry** and **Tartarus Cyber Range**.

---

## Lab Architecture & Assurance Pipeline

```mermaid
flowchart TB
    subgraph COURSES["CHU v1.1 Course Spines"]
        C1["Year 1 Foundations<br/>MTH-111 · MTH-121 · STA-121<br/>PRG-111 · GLP-122"]
        C2["Year 2 Systems & Crypto<br/>PRG-211 · PRG-221 · STA-211<br/>SYS-221 · SEC-221"]
        C3["Year 3 Tail-Risk & Ops<br/>STA-311 · SEC-311"]
    end

    subgraph RUNNABLE["Verified Runnable Python Labs (10 Suites)"]
        PY1["Crypto & Timing<br/>mth121_broken_glass<br/>sec221_timing_demo"]
        PY2["Stats & Risk Economics<br/>sta121_base_rate · sta211_cusum_sprt<br/>sta311_evt_tail · glp122_fair_mc<br/>glp122_gordon_loeb"]
        PY3["Systems & Integrity<br/>prg111_streaming_dpi<br/>prg211_merkle_log · sys221_raft_sim"]
    end

    subgraph SOURCEONLY["Source-Only Uncompiled Labs (5 Stacks)"]
        FM["Formal & Verified Rust<br/>Lean 4 · Rocq 9.3.0<br/>TLA+/TLC · Rust + Verus"]
        IAC["Tartarus-Lite Air-Gapped IaC<br/>OpenTofu · K8s Zero-Trust/SPIFFE<br/>NixOS Flake"]
    end

    subgraph CHECKS["Verification Boundary"]
        PT["Executed Locally:<br/>pytest (labs + tests/labs)<br/>scripts/validate.py hygiene"]
        HF["Executed in HeavenForge:<br/>lake · rocq · tlc · verus<br/>tofu · kubectl · nix"]
    end

    C1 --> PY1 & PY2 & PY3 & FM
    C2 --> PY1 & PY2 & PY3 & FM & IAC
    C3 --> PY2 & IAC
    PY1 & PY2 & PY3 --> PT
    FM & IAC --> HF
    FM & IAC -. "Static hygiene scan" .-> PT
```

---

## Verification Matrix: Verified Runnable vs. Source-Only Labs

### Tier A — Verified Runnable Python Labs (Executed via `pytest`)

| # | Lab Package (`labs/python/`) | Course | Core Security / Mathematical Mechanism | Pytest Suite (`tests/labs/`) | Status |
| :-: | :--- | :---: | :--- | :--- | :---: |
| 1 | `mth121_broken_glass` | [`MTH-121`](../bsc/year-1/mth-121.md) | 64-bit Montgomery `REDC`, Bellcore CRT fault + Shamir/verify defenses, small-subgroup confinement, Montgomery ladder, ECDSA reused/biased nonce LLL recovery, toy Module-LWE | `test_mth121_broken_glass.py` | **Verified Runnable** |
| 2 | `sta121_base_rate` | `STA-121` | SOC base-rate fallacy across $\pi \in [10^{-6}, 10^{-2}]$, sequential Bayesian fusion, mutual information, Monte Carlo convergence | `test_sta121_base_rate.py` | **Verified Runnable** |
| 3 | `prg111_streaming_dpi` | `PRG-111` | Bloom filter, Count-Min Sketch heavy hitters, unkeyed vs. keyed BLAKE2b/HMAC flow table defeating hash-collision DoS | `test_prg111_streaming_dpi.py` | **Verified Runnable** |
| 4 | `prg211_merkle_log` | `PRG-211` | RFC 6962 / RFC 9162 domain-separated SHA-256 append-only Merkle log with inclusion proofs, consistency proofs, and tamper rejection | `test_prg211_merkle_log.py` | **Verified Runnable** |
| 5 | `sta211_cusum_sprt` | `STA-211` | Page's CUSUM, Wald SPRT (Bernoulli & Gaussian), and Benjamini-Hochberg FDR control catching stealth low-and-slow beacons | `test_sta211_cusum_sprt.py` | **Verified Runnable** |
| 6 | `sta311_evt_tail` | `STA-311` | Extreme Value Theory Peaks-Over-Threshold GPD (`scipy.stats.genpareto`) computing 1-in-100-year VaR & Expected Shortfall vs. Gaussian baseline | `test_sta311_evt_tail.py` | **Verified Runnable** |
| 7 | `glp122_fair_mc` | `GLP-122` | Open FAIR compound Poisson-LogNormal Monte Carlo Loss Exceedance Curve (LEC), 90%-CI calibration, and ROSI evaluation | `test_glp122_fair_mc.py` | **Verified Runnable** |
| 8 | `glp122_gordon_loeb` | `GLP-122` | Gordon-Loeb optimal spend solver verifying $z^*(v, \lambda) \le \frac{1}{e} v \lambda$ across Class I, Class II, and exponential models | `test_glp122_gordon_loeb.py` | **Verified Runnable** |
| 9 | `sys221_raft_sim` | `SYS-221` | Deterministic discrete-event Raft simulation with partition/crash/drop chaos and Election Safety, Log Matching, State Machine Safety & Leader Completeness checker | `test_sys221_raft_sim.py` | **Verified Runnable** |
| 10 | `sec221_timing_demo` | `SEC-221` | Early-exit byte compare vs. branchless XOR & `hmac.compare_digest` timing-leak demo with `dudect`-style Welch's $t$-test | `test_sec221_timing_demo.py` | **Verified Runnable** |

### Tier B — Source-Only Uncompiled Labs (Not Mechanically Checked on Host)

| # | Artifact Path (`labs/source-only/`) | Course | Target Toolchain (HeavenForge) | Core Invariants Specified | Status |
| :-: | :--- | :---: | :--- | :--- | :---: |
| 1 | `lean4/Mth111Foundations.lean` | `MTH-111` | Lean 4 (`Init` core) | Propositional/predicate duality, induction sums, binary-tree leaf theorem, graph trust-boundary non-interference | **Source-Only (Uncompiled)** |
| 2 | `rocq/Prg221AuthMonitor.v` | `PRG-221` | Rocq `9.3.0` | Capability reference monitor soundness, immediate revocation denial, multi-step enclave isolation | **Source-Only (Uncompiled)** |
| 3 | `tla/Sys221RaftSafety.tla` + `.cfg` | `SYS-221` | TLA+ / TLC | `TypeOK`, `ElectionSafety`, `LogMatching`, `StateMachineSafety`, `LeaderCompleteness` | **Source-Only (Uncompiled)** |
| 4 | `rust-verus/src/lib.rs` + `Cargo.toml` | `PRG-122`, `PRG-221` | Rust 2021 + Verus | Panic-free wire frame parser, Verus `requires`/`ensures` bounds proofs, audited `unsafe` C-ABI FFI shim | **Source-Only (Uncompiled)** |
| 5 | `tartarus-lite/` (`main.tf`, `k8s-zero-trust.yaml`, `flake.nix`, `README.md`) | `SYS-221`, `PRG-211`, `SEC-311` | OpenTofu, Kubernetes/SPIRE, NixOS | Air-gapped zero-egress range VPC, default-deny `NetworkPolicy`, SPIFFE X.509-SVIDs, immutable NixOS enclave | **Source-Only (Uncompiled)** |

---

## Navigation

- [**Verified Runnable Python Labs Guide**](python-labs.md) — Mathematical specifications, test coverage, and local execution instructions for all 10 Python suites.
- [**Formal Verification & Verified Rust Sources**](formal-and-rust-sources.md) — Detailed walkthrough of the Lean 4, Rocq 9.3.0, TLA+, and Rust/Verus source-only proofs and Foundry checking commands.
- [**Tartarus-Lite Air-Gapped IaC Blueprint**](tartarus-lite-iac.md) — Declarative network zoning, Zero-Trust Kubernetes/SPIFFE workload identity, NixOS reproducibility, and EU Dual-Use controls.

---

## Safety, Dual-Use & Verification Hygiene

Every lab in this repository strictly respects `CONTRIBUTING-AGENTS.md` §3:

- **Synthetic Toy Scope Only:** Cryptographic fault labs operate solely on toy 64-bit integers, small-prime curves, and didactic reduced-dimension Module-LWE rings. Timing and hash-collision demos execute strictly against local in-memory toy functions. Zero weaponized exploits, malware, or production-targeting code exist in the repository.
- **Export Control & Governance:** Range infrastructure blueprints enforce air-gapped non-routable addressing (`10.240.0.0/16`, `allow_external_egress = false`) aligned with **EU Dual-Use Regulation (EU) 2021/821** (Annex I replaced by *Commission Delegated Regulation (EU) 2026/2288*, effective November 20, 2026) and the **CHU Adversarial Covenant**.
- **Automated Hygiene Verification:** Run both commands from the repository root to verify all Python labs and static hygiene constraints (zero placeholders, zero proof stubs, zero legacy v1.0 course codes):

```powershell
python -m pytest -q labs tests/labs
python scripts/validate.py
```

---

## Selected Bibliography

1. Niels Ferguson, Bruce Schneier, and Tadayoshi Kohno, *Cryptography Engineering: Design Principles and Practical Applications*, Wiley, 2010.
2. Jean-Philippe Aumasson, *Serious Cryptography: A Practical Introduction to Modern Encryption*, No Starch Press, 2018.
3. Douglas W. Hubbard and Richard Seiersen, *How to Measure Anything in Cybersecurity Risk*, Wiley, 2016.
4. Jón Daníelsson, *Financial Risk Forecasting: The Theory and Practice of Forecasting Market Risk, with Implementation in R and Matlab*, Wiley, 2011.
5. David Barber, *Bayesian Reasoning and Machine Learning*, Cambridge University Press, 2012.
6. Jure Leskovec, Anand Rajaraman, and Jeffrey D. Ullman, *Mining of Massive Datasets* (3rd ed.), Cambridge University Press, 2020.
7. Scott Rose, Oliver Borchert, Stu Mitchell, and Sean Connelly, *Zero Trust Architecture* (NIST SP 800-207, DOI: `10.6028/NIST.SP.800-207`), National Institute of Standards and Technology, 2020.
8. Kevin Cardwell, *Building Virtual Pentesting Labs for Advanced Penetration Testing*, Packt Publishing, 2014 (ISBN `978-1-78328-477-1`).
