---
title: "Verified Runnable Python Security Labs"
last_verified: "2026-12-29"
---

# Verified Runnable Python Security Labs (`labs/python/`)

> **Verification Status:** All 10 Python laboratory packages under `labs/python/` and their companion test suites under `tests/labs/` are executed and verified locally on Windows Python 3.12 with `numpy`, `scipy`, `cryptography`, and `pytest`.

Return to [Labs Portal](index.md).

---

## Quick Verification Command

```powershell
python -m pytest -q labs tests/labs
```

Every test suite uses deterministic random seeds (`numpy.random.default_rng` or `random.Random`) so results are reproducible across machines and CI runs.

---

## 1. `mth121_broken_glass` — Algebraic Broken-Glass Lab (`MTH-121`)

- **Source:** `labs/python/mth121_broken_glass/` (`modular.py`, `elliptic_curve.py`, `toy_lwe.py`)
- **Tests:** `tests/labs/test_mth121_broken_glass.py`
- **Verified Invariants:**
  - **Montgomery `REDC` Boundedness:** Verifies $0 \le t_{\text{raw}} < 2N$ and exact modular multiplication equivalence across randomized 64-bit odd moduli using branchless bitmask selection (`ct_select_int`, `ct_cswap`), plus fixed-schedule powering executing identical multiplication counts independent of exponent Hamming weight.
  - **Bellcore CRT Fault & Mitigations:** Demonstrates how a single-branch fault in toy 64-bit RSA-CRT exposes factor $p = \gcd(\tilde{s}^e - m, N)$, and verifies that both post-recombination signature verification (`rsa_crt_sign_verified`) and Shamir's redundant-modulus check (`rsa_crt_sign_shamir`) detect and halt faulted outputs.
  - **Montgomery Ladder & Small-Subgroup Confinement:** On a verified composite-order toy Montgomery curve ($p = 2671$, $A = 18$, order $2760 = 120 \times 23$), verifies that the constant-time projective XZ ladder agrees with naive double-and-add while keeping step counts invariant; demonstrates Pohlig-Hellman / Lim-Lee small-subgroup residue extraction modulo $4 \cdot 3 \cdot 5 = 60$ on an unclamped oracle and proves cofactor clamping + prime-order validation neutralize the leak.
  - **ECDSA Nonce Faults:** Demonstrates exact algebraic recovery under reused nonce $k$, RFC 6979-style deterministic domain-separated signing (`ecdsa_sign_deterministic`), and Kannan-embedded Hidden Number Problem (HNP) recovery via exact rational **LLL** lattice reduction (`lll_reduce`) when 8 MSBs of toy nonces are biased to zero.
  - **Toy Module-LWE:** Implements negacyclic ring multiplication over $\mathbb{Z}_{3329}[x]/(x^{16}+1)$ ($k = 2$, $\eta = 2$), verifies decryption correctness $\|e_{\text{total}}\|_\infty < q/4$, and statistically detects an injected non-zero-mean noise sampler bias.

---

## 2. `sta121_base_rate` — SOC Alert-Triage Base-Rate Simulator (`STA-121`)

- **Source:** `labs/python/sta121_base_rate/simulator.py`
- **Tests:** `tests/labs/test_sta121_base_rate.py`
- **Verified Invariants:**
  - Quantifies the **base-rate fallacy** across $\pi \in [10^{-6}, 10^{-2}]$: even a detector with `TPR = 0.99` and `FPR = 0.01` yields posterior precision $P(\text{Threat} \mid \text{Alert}) < 1\%$ at $\pi = 10^{-4}$ (over `100:1` false-to-true alert ratio).
  - Implements log-odds **sequential Bayesian fusion** across conditionally independent telemetry sources (`NDR`, `EDR`, `IAM-UEBA`), demonstrating precision recovery from `< 1%` to `> 98%` on corroborating alerts.
  - Verifies empirical Monte Carlo convergence (`400,000` synthetic SOC events) against closed-form Bayes posterior, Shannon mutual information $I(T; A) \ge 0$, and asymmetric cost-optimal escalation decisions (`bayes_optimal_alert_action`).

---

## 3. `prg111_streaming_dpi` — Streaming DPI Sketches & Hash-Collision DoS Defense (`PRG-111`)

- **Source:** `labs/python/prg111_streaming_dpi/sketches.py`
- **Tests:** `tests/labs/test_prg111_streaming_dpi.py`
- **Verified Invariants:**
  - **`BloomFilter`:** Optimal $(m, k)$ sizing with keyed BLAKE2b double hashing; verifies zero false negatives and bounded empirical false-positive rate.
  - **`CountMinSketch`:** Width $w = \lceil e/\epsilon \rceil$, depth $d = \lceil \ln(1/\delta) \rceil$; verifies one-sided error guarantee $\hat{f}(x) \ge f(x)$ and accurate heavy-hitter extraction.
  - **Keyed vs. Unkeyed Flow Table:** Demonstrates synthetic colliding keys driving `UnkeyedFlowTable` into $O(N)$ worst-case chain collapse (`max_chain = 200`, `20,100` probes), while `KeyedFlowTable` (keyed BLAKE2b or HMAC-SHA256 per boot epoch) preserves $O(1)$ bucket depth (`max_chain <= 10`) on the exact same adversarial stream.

---

## 4. `prg211_merkle_log` — Append-Only Merkle Transparency Log (`PRG-211`)

- **Source:** `labs/python/prg211_merkle_log/merkle_log.py`
- **Tests:** `tests/labs/test_prg211_merkle_log.py`
- **Verified Invariants:**
  - Enforces RFC 6962 / RFC 9162 domain separation: `SHA-256(0x00 || leaf)` vs. `SHA-256(0x01 || left || right)`, preventing leaf/node second-preimage confusion.
  - Exhaustively verifies logarithmic **inclusion proofs** across power-of-two and non-power-of-two tree sizes (`1..25`) and **append-only consistency proofs** across all `1 <= m <= n <= 20` snapshot pairs.
  - Verifies immediate rejection of leaf tampering, index substitution, single-bit proof corruption, and equivocating history rewrites.

---

## 5. `sta211_cusum_sprt` — Sequential Change-Point Detection & BH-FDR (`STA-211`)

- **Source:** `labs/python/sta211_cusum_sprt/detectors.py`
- **Tests:** `tests/labs/test_sta211_cusum_sprt.py`
- **Verified Invariants:**
  - **Page's CUSUM:** Detects subtle $+0.8\sigma$ mean shifts in noisy synthetic host streams with zero pre-change false alarms at calibrated threshold $h = 6.0$.
  - **Wald's SPRT:** Implements both Bernoulli beacon-rate ($p_0 = 0.02$ vs. $p_1 = 0.12$) and Gaussian sequential log-likelihood ratio tests against boundaries $A = \ln((1-\beta)/\alpha)$ and $B = \ln(\beta/(1-\alpha))$.
  - **Benjamini-Hochberg FDR Control:** Computes monotone step-up adjusted $q$-values across a 200-host fleet (10 compromised low-and-slow hosts), achieving high recall (`>= 90%`) while controlling false discoveries.

---

## 6. `sta311_evt_tail` — Extreme Value Theory POT-GPD Tail-Risk Fitter (`STA-311`)

- **Source:** `labs/python/sta311_evt_tail/evt_tail.py`
- **Tests:** `tests/labs/test_sta311_evt_tail.py`
- **Verified Invariants:**
  - Computes empirical mean-excess profiles $e(u) = \mathbb{E}[X - u \mid X > u]$ confirming heavy-tailed upward slope for $\xi > 0$.
  - Fits Generalized Pareto exceedances via `scipy.stats.genpareto.fit(..., floc=0)`, validates goodness-of-fit via Kolmogorov-Smirnov test, and computes closed-form 1-in-100-year Value-at-Risk (`VaR`) and Expected Shortfall (`ES`), including the continuous $\xi \to 0$ exponential limit.
  - Contrasts EVT tail quantiles against a naive Gaussian model, demonstrating why Normal assumptions severely underprice catastrophic cyber tail losses.

---

## 7. `glp122_fair_mc` — FAIR Monte Carlo Loss Exceedance Curve (`GLP-122`)

- **Source:** `labs/python/glp122_fair_mc/fair_mc.py`
- **Tests:** `tests/labs/test_glp122_fair_mc.py`
- **Verified Invariants:**
  - Maps calibrated 90% subject-matter confidence intervals (`[p05, p95]`) directly into LogNormal parameters $(\mu, \sigma)$.
  - Simulates compound Poisson-LogNormal annual aggregate losses ($L = \sum_{i=1}^N X_i$, including primary + conditional secondary losses) via vectorized NumPy `reduceat`, cross-checked against exact analytical Wald's identity moments $\mathbb{E}[L] = \lambda \mathbb{E}[X]$ and $\mathrm{Var}(L) = \lambda \mathbb{E}[X^2]$.
  - Generates monotone **Inherent vs. Residual Loss Exceedance Curves** $P(L > x)$ and evaluates quantitative Return on Security Investment / Return on Mitigation (`ROSI`/`RoM`, Hubbard & Seiersen, 2016) for candidate controls.

---

## 8. `glp122_gordon_loeb` — Gordon-Loeb Optimal Investment Solver (`GLP-122`)

- **Source:** `labs/python/glp122_gordon_loeb/gordon_loeb.py`
- **Tests:** `tests/labs/test_glp122_gordon_loeb.py`
- **Verified Invariants:**
  - Cross-checks closed-form optimal investment $z^*(v, \lambda)$ against `scipy.optimize.minimize_scalar` across Gordon-Loeb Class I ($v/(\alpha z + 1)^\beta$), Class II ($v^{\alpha z + 1}$), and exponential ($v e^{-\alpha z}$) breach-probability functions.
  - Exhaustively sweeps vulnerability and productivity grids confirming $z^*(v, \lambda) \le \frac{1}{e} v \lambda$ (normalized $z^*/\lambda \le \frac{1}{e} v$), demonstrates exact $1/e$ tightness in Class II, and verifies the classic non-monotonicity of optimal spend as $v \to 1$.

---

## 9. `sys221_raft_sim` — Deterministic Raft Consensus & Chaos Checker (`SYS-221`)

- **Source:** `labs/python/sys221_raft_sim/raft_sim.py`
- **Tests:** `tests/labs/test_sys221_raft_sim.py`
- **Verified Invariants:**
  - Discrete-event priority-queue Raft engine (zero wall-clock sleeps, deterministic seeded PRNG) implementing term-checked `RequestVote`, log up-to-date voting, `AppendEntries` conflict truncation, and the Raft §5.4.2 current-term commit rule.
  - Supports symmetric network partitions, packet drops, and fail-stop node crashes/restarts; demonstrates that a partitioned minority leader cannot commit stale entries and reconciles cleanly upon partition healing.
  - Verifies **Election Safety**, **Log Matching**, **State Machine Safety**, and **Leader Completeness**, plus a negative self-test proving the checker flags artificially injected split-brain and log-divergence faults.

---

## 10. `sec221_timing_demo` — Constant-Time vs. Early-Exit Timing Lab (`SEC-221`)

- **Source:** `labs/python/sec221_timing_demo/timing_demo.py`
- **Tests:** `tests/labs/test_sec221_timing_demo.py`
- **Verified Invariants:**
  - Implements randomized interleaved timing measurements (`time.perf_counter_ns`) with upper-tail OS-spike cropping and `dudect`-style Welch's two-sample unequal-variance $t$-test (`scipy.stats.ttest_ind(..., equal_var=False)`).
  - Demonstrates massive prefix-length leakage ($|t| \gg 4.5$) in `early_exit_compare`, illustrating the gap between idealized cryptographic security models and real-world side-channel oracles (Aumasson, 2018; Ferguson, Schneier & Kohno, 2010), while `branchless_xor_compare` and `hmac.compare_digest` preserve constant control flow ($|t| < 4.5$).

---

## Bibliography

1. Niels Ferguson, Bruce Schneier, and Tadayoshi Kohno, *Cryptography Engineering: Design Principles and Practical Applications*, Wiley, 2010.
2. Jean-Philippe Aumasson, *Serious Cryptography: A Practical Introduction to Modern Encryption*, No Starch Press, 2018.
3. Victor Shoup, *A Computational Introduction to Number Theory and Algebra* (2nd ed.), Cambridge University Press, 2009.
4. David Barber, *Bayesian Reasoning and Machine Learning*, Cambridge University Press, 2012.
5. Jure Leskovec, Anand Rajaraman, and Jeffrey D. Ullman, *Mining of Massive Datasets* (3rd ed.), Cambridge University Press, 2020.
6. Ben Laurie, Adam Langley, and Emilia Kasper, *RFC 6962: Certificate Transparency*, IETF, June 2013 (obsoleted by *RFC 9162: Certificate Transparency Version 2.0*, December 2021, which retains the identical `0x00`/`0x01` Merkle domain separation).
7. Yoav Benjamini and Yosef Hochberg, "Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing," *Journal of the Royal Statistical Society: Series B*, Vol. 57, No. 1 (1995), pp. 289–300.
8. Jón Daníelsson, *Financial Risk Forecasting: The Theory and Practice of Forecasting Market Risk, with Implementation in R and Matlab*, Wiley, 2011.
9. Douglas W. Hubbard, *The Failure of Risk Management: Why It's Broken and How to Fix It*, Wiley, 2009; and Douglas W. Hubbard and Richard Seiersen, *How to Measure Anything in Cybersecurity Risk*, Wiley, 2016.
10. Lawrence A. Gordon and Martin P. Loeb, "The Economics of Information Security Investment," *ACM Transactions on Information and System Security (TISSEC)*, Vol. 5, No. 4 (2002), pp. 438–457.
11. Diego Ongaro and John Ousterhout, "In Search of an Understandable Consensus Algorithm," *USENIX ATC*, 2014.
12. Oscar Reparaz, Josep Balasch, and Ingrid Verbauwhede, "Dude, is my code constant time?," *DATE*, 2017.
