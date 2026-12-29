---
title: "Optional ABET EAC Physics Dual-Track (+16 ECTS)"
program: "eac"
additional_ects: 16
total_bsc_with_eac_ects: 256
last_verified: "2026-12-29"
---

# Optional ABET EAC Physics Dual-Track (`+16 ECTS`)

![Optional ABET EAC Physics Dual-Track Program Cover](../assets/images/institution/program-eac.webp)

Edition `v1.1` audited CyberHeaven University's standard `240-ECTS` B.Sc. ASCE against both **ABET Computing Accreditation Commission (CAC — Cybersecurity)** and **ABET Engineering Accreditation Commission (EAC — Cybersecurity Engineering)** criteria (see [ABET CAC & EAC Accreditation Analysis](../institution/accreditation/abet-cac-eac.md)). While the standard `240-ECTS` curriculum aligns strongly with **ABET CAC**, **ABET EAC** enforces a strict statutory floor of **`30 US credit hours` (`60 ECTS` at `2:1`) in college-level mathematics and basic sciences** (including experimental natural science).

---

## Closing the ABET EAC Math & Basic Sciences Shortfall

| Accounting Component | Standard B.Sc. (240 ECTS) | With Optional EAC Dual-Track (256 ECTS) |
| :--- | :---: | :---: |
| **Dedicated Mathematics (`MTH`)** | `25 ECTS` (`12.5 US CH`) | `25 ECTS` (`12.5 US CH`) |
| **Dedicated Statistics (`STA`)** | `14 ECTS` (`7.0 US CH`) | `14 ECTS` (`7.0 US CH`) |
| **Optional Calculus-Based Physics (`PHY-131/231/331`)** | `0 ECTS` (`0.0 US CH`) | **`16 ECTS` (`8.0 US CH`)** |
| **Subtotal Dedicated Math & Basic Sciences** | `39 ECTS` (`19.5 US CH`) | **`55 ECTS` (`27.5 US CH`)** |
| **Documented Embedded Physics (`SYS-111`, `NET-211`, `SYS-321`)** | `~4–6 ECTS` (`~2.0–3.0 US CH`) | **`5 ECTS` (`2.5 US CH`)** |
| **Combined Math & Basic Sciences Total** | `43–45 ECTS` (**shortfall `15–17 ECTS`** vs. `60`) | **`60 ECTS` (`30.0 US CH` — exact EAC floor)** |

*(Note: Under v1.0's legacy `1.875:1` ratio, `39 ECTS = 20.8 US CH`, leaving a `17.25 ECTS` dedicated shortfall or `11.25–13.25 ECTS` net shortfall. Under CHU Edition v1.1's canonical `2:1` conversion, adding `+16 ECTS` of dedicated calculus-based physics cleanly closes the entire gap to exact `30.0 US CH`.)*

---

## The Three EAC Physics Courses (`+16 ECTS` Outside the 240 Core)

| Sem | Code | Course Title | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | Labs | Prerequisites | Security & Hardware Link |
| :-: | :--- | :--- | :-: | :-: | :-: | :--- | :--- | :--- |
| `S1` | [`PHY-131`](../bsc/eac/phy-131.md) | Calculus-Based Mechanics & Waves | `6` | `3.0` | `3-2-1` | Silicon | None | Oscillators, wave propagation, acoustic/mechanical tamper physics, drone/CPS dynamics ([`SYS-322`](../bsc/year-3/sys-322.md)) |
| `S3` | [`PHY-231`](../bsc/eac/phy-231.md) | Electromagnetism & Circuits | `5` | `2.5` | `3-2-0` | Silicon, RF & Orbital | `PHY-131`, `MTH-112` | Maxwell equations, RF antennas, Faraday shielding, EMFI probes, DPA power-rail modeling ([`NET-211`](../bsc/year-2/net-211.md), [`SYS-321`](../bsc/year-3/sys-321.md)) |
| `S5` | [`PHY-331`](../bsc/eac/phy-331.md) | Semiconductor & Photonics Lab | `5` | `2.5` | `2-3-0` | Silicon | `PHY-231`, `SYS-111` | CMOS transistor physics, laser/optical fault injection (LFI), photon emission microscopy, PUF silicon entropy ([`SYS-321`](../bsc/year-3/sys-321.md), [`ELC-401`](../bsc/electives/elc-401.md)) |
| **Sum** | **3 Units** | **ABET EAC Basic Sciences Sequence** | **`16`** | **`8.0`** | — | — | — | **Bridges physical law directly into HeavenForge hardware labs** |

---

## Workload & Enrollment Guidance

- **Opt-In Track:** Standard B.Sc. ASCE students graduate at `240 ECTS` (`ABET CAC` + `NVAO` trajectory). Students pursuing North American **ABET EAC** engineering licensure or hardware/silicon/RF research tracks opt into [`PHY-131`](../bsc/eac/phy-131.md), [`PHY-231`](../bsc/eac/phy-231.md), and [`PHY-331`](../bsc/eac/phy-331.md) (`256 ECTS` total across 4 years, adding `~1.0–1.5 h/wk` averaged over the active year or scheduled partially across Summer transition windows).
- **Zero Disruption to Core Arithmetic:** Because `PHY-131`, `PHY-231`, and `PHY-331` carry `program: "eac"` in `registry/courses.yaml`, they remain cleanly separated from the `240-ECTS` B.Sc. core buckets while sharing the exact same `v1.1` syllabus rigor, 16-week schedule, and Five-Phase Signature Lab standards.

```mermaid
flowchart LR
    P1["PHY-131 (S1, 6 ECTS)<br/>Mechanics & Waves"] --> P2["PHY-231 (S3, 5 ECTS)<br/>Electromagnetism & Circuits"]
    M1["MTH-112 (S1)<br/>Linear Algebra"] --> P2
    P2 --> P3["PHY-331 (S5, 5 ECTS)<br/>Semiconductor & Photonics Lab"]
    S1["SYS-111 (S1)<br/>Digital Logic & Systems"] --> P3
    P2 -. "Physics Foundation" .-> N2["NET-211 (S3)<br/>RF / 5G / Orbital"]
    P3 -. "Silicon & LFI Physics" .-> S3["SYS-321 (S6)<br/>Side-Channels & CHERIoT"]
```
