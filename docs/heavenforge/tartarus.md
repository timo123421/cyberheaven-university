---
title: "Tartarus Tier-4 Cyber Range"
last_verified: "2026-12-29"
---

# 1. Tartarus Tier-4 Cyber Range

**Air-Gapped Bare-Metal Living Adversary Infrastructure (`>2,000` Cores, Hardware BGP Pods & Physical Kill-Switches).**

![Tartarus Tier-4 Air-Gapped Cyber Range](../assets/images/institution/lab-tartarus.webp)

**Tartarus** is CyberHeaven University's flagship cyber-operations and systems-hardening range. Static virtual-machine labs breed fragile graduates who freeze when confronted with realistic enterprise noise, multi-hop identity federation, BGP route leaks, expired certificates, or coordinated supply-chain poisoning. Tartarus solves this structural deficit by maintaining permanent, multi-tenant **synthetic digital twins** of critical-infrastructure sectors — a regional **hospital network**, a **DORA-regulated retail and settlement bank**, and a **regional ISP/telecom core** — executed on bare-metal server monoliths completely air-gapped from the university campus network.

---

## Core Hardware & Compute Specification

| Subsystem | Launch Fleet (`200–400` students) | Full Scale (`800–1,200` students) | Engineering Purpose |
| :--- | :--- | :--- | :--- |
| **Bare-Metal Compute Fabric** | `>2,000` physical CPU cores (high-density dual-socket rack servers with IOMMU/VT-d & SR-IOV) | `~3,800+` physical cores across isolated range pods | True kernel, hypervisor, eBPF, microkernel (`seL4`), and multi-host enterprise emulation without nested-VM timing distortion |
| **Hardware Routing & BGP Pods** | Dedicated hardware top-of-rack (ToR) switches & physical BGP/RPKI border routers | Redundant multi-AS backbone pods (`AS64512–AS65534` synthetic internet core) | Realistic `NET-121`, `ELC-409`, and `SYS-421` BGP hijacking, Anycast DDoS defense, and DNSSEC root-to-authoritative experiments |
| **Storage & Snapshot Engine** | NVMe-backed Ceph/ZFS pool supporting copy-on-write golden templates | Dual-tier NVMe + immutable forensic archive pool | Sub-minute deterministic range rollback between exercises, `GATE-III` crisis cohorts, and automated PoV verification |
| **Traffic & Noise Synthesis** | Dedicated deterministic traffic-generation appliances simulating benign enterprise users, TLS 1.3/QUIC flows, and synthetic DNS/mail traffic | Multi-sector behavioral traffic generators scaled across 3 simultaneous sector twins | Defeats "quiet-network" detection shortcuts; forces statistically calibrated detection engineering (`STA-211`, `SEC-311`) |
| **Physical Isolation & Kill-Switch** | Hard electrical/optical air-gap from campus LAN; guarded mechanical rotary kill-switch console in Vault Airlock | Dual-redundant per-pod physical link-cut and PDU emergency power-off (EPO) matrix | Guarantees instantaneous physical containment independent of compromised kernels, BMCs, or hypervisors |
| **Indicative CapEx (Q4 2026)** | **`$3.5M`** *(illustrative estimate)* | **`$6.7M`** *(illustrative estimate)* | Equipment & rack fit-out only (building/MEP excluded; see [CapEx Overview](index.md)) |

---

## Range Isolation, Audit Independence & Snapshot Architecture

A central architectural hazard in academic cyber ranges is **audit-plane collapse**: if range participants can reach hypervisor management interfaces, grading log stores, or campus networks, exercise integrity and containment both fail. Tartarus enforces strict three-plane physical separation inspired by sovereign reference architectures (NATO STO; NSA Network Infrastructure Security Guidance) and cloud auditor-isolation principles (Dotson, 2019):

```mermaid
flowchart TB
    subgraph PODS["Synthetic Range Enclave (Strict Physical Air-Gap from Campus & Internet)"]
        subgraph BGP["Synthetic Internet Core (Hardware BGP/RPKI Pods & 12-Node Anycast DNS Root)"]
            AS1["Synthetic Tier-1 ISP<br/>BGP + RPKI ROAs"]
            DNS["Synthetic Root / TLD / Auth DNS<br/>(DNSSEC Validating + Misconfig Zones)"]
        end
        subgraph TWINS["Living Enterprise Digital Twins (Bare-Metal + MicroVM / K8s Pods)"]
            HOSP["Hospital Twin<br/>(EHR, Clinical VLAN, Active Directory)"]
            BANK["Banking Twin<br/>(Payment Core, Swift-Sim, Zero-Trust Mesh)"]
            TELCO["Telecom Twin<br/>(Core Routing, DNS/DHCP, Cloud Control Plane)"]
        end
        TRAF["Deterministic Background Traffic & Chaos Generator"]
        AS1 <--> TWINS
        DNS <--> TWINS
        TRAF --> TWINS
    end

    subgraph CTRL["Hardware Kill-Switch & Snapshot Control Plane (Zone C — Out-of-Band)"]
        KS["Guarded Physical Rotary Kill-Switch<br/>(Optical Bypass Cut + PDU Shunt Trip)"]
        SNAP["Immutable ZFS/Ceph Golden Image Store<br/>(<60s Pod Re-Image & Scrub)"]
        OOB["Dedicated Out-of-Band Audit & Grading Store<br/>(Unreachable from Range Data Plane)"]
    end

    subgraph TAP_OUT["Unidirectional Telemetry Egress"]
        TAP["Hardware Optical Network TAPs<br/>(Read-Only Mirror, Zero Reverse Path)"]
        AEGIS["Aegis Commons 24/7 SOC<br/>(Split-Pipeline SIEM & Velociraptor/Timesketch)"]
    end

    KS ==>|"Hard Physical Cut-Off"| PODS
    SNAP -->|"Signed Clean Rollback"| TWINS
    PODS -->|"Out-of-Band Hypervisor & Switch Logs"| OOB
    PODS -->|"Passive Full-Packet & Flow Mirror"| TAP --> AEGIS
```

### Key Range Engineering Subsystems

1. **Deterministic IaC & Ephemeral Pod Provisioning:** Range environments are defined declaratively as versioned Infrastructure-as-Code (Terraform + Ansible playbooks + immutable base images) so every cohort in `SEC-211`, `SYS-221`, and `GATE-III` receives a mathematically identical starting topology. After every exercise, bare-metal hosts undergo automated firmware/BMC verification and full golden-snapshot restoration.
2. **Synthetic Backbone & DNS Resilience Sandboxes:** Incorporating empirical lessons from OECD's analysis of systemic DNS vulnerabilities (OECD, 2022) and the October 2021 cascading BGP-to-DNS outage, Tartarus models dual **Resolution** and **Registration** planes—complete with synthetic multi-operator Anycast root servers, DNSSEC-signed and intentionally misconfigured authoritative zones, and simulated open-resolver amplification defenses—so students validate both cryptographic origin integrity (`DNSSEC`) and routing-plane hardening (`RPKI`).
3. **Zero-Trust Micro-Perimeters & Hybrid Identity Twins:** Range topologies deploy synthetic Active Directory, federated OIDC/SPIFFE workload identities, Kubernetes clusters with eBPF enforcement, and Policy Engine / Policy Enforcement Point (PE/PEP) boundaries aligned with NIST SP 800-207 so students empirically test confused-deputy, lateral-movement, and control-plane isolation failures in `SYS-221` and `SEC-411`.
4. **Malware & Binary Detonation Containment:** Dynamic analysis labs for `SEC-312` and `ELC-410` operate inside dedicated, non-persistent Tartarus detonation pods with synthetic network sinks, hardware memory-acquisition hooks (Volatility-compatible memory dumps), and automated artifact scrubbing prior to snapshot reset.

---

## Living Adversary Cadence & Purple-Team Operations

Rather than grading students solely on static vulnerabilities, Tartarus runs a continuous **Living Adversary** schedule modeled on structured **Purple Team Exercise Framework (PTEF v4)** two-week sprints and **CAPTR** crown-jewel scoping (Wolffenbuttel, 2026):

- **Rotating Adversary Cadres:** Senior B.Sc. auditors (`SEC-421`), M.Sc. Track E researchers (`CHU-6E1..6E2`), and vetted resident practitioners rotate as synthetic red teams exercising strictly authorized, defender-framed playbooks against student-hardened sector twins.
- **Assume-Breach Validation Loops:** Exercises test both perimeter prevention and downstream assume-breach detection (evaluating breakout headroom and MTTD/MTTC bands on a graded 0–5 rubric) while pushing telemetry passively across hardware TAPs into [Aegis Commons](aegis-soc.md).
- **Qualifying Gate III (`48-Hour Full-Stack Crisis`):** Tartarus hosts the core infrastructure of `GATE-III`, pairing a synthetic hybrid cloud-and-OT compromise with live forensic acquisition, patch engineering (`SLSA v1.2` attested via the [Foundry](formal-foundry.md)), and statutory incident reporting (`DORA` `<=4h` from classification & `<=24h` from awareness per `Del. Reg. (EU) 2025/301` Art. 4(1)(a) / `NL Cbw 24h` / `CRA 24h–72h`).

---

## Safety, Legal & Dual-Use Containment Boundary

Tartarus enforces CHU's strictest operational safety rules (`CONTRIBUTING-AGENTS.md` §3):

1. **Synthetic Targets Only:** Every IP block (`RFC 1918` / `RFC 5737` / private ASNs), domain name (`.tartarus.internal`), enterprise identity, and clinical/financial record inside Tartarus is 100% synthetic. Zero real external networks, production systems, or third-party credentials may ever enter the enclave.
2. **Zero Weaponized Export:** All offensive exercises in `SEC-211`, `SEC-311`, `SEC-421`, `ELC-402`, `ELC-410`, and M.Sc. Track E are framed strictly around vulnerability root causes, reproducible Proofs-of-Vulnerability (PoVs) on synthetic targets, detection invariants, and verified patches. Unscreened offensive tooling is prohibited from leaving the physical air-gap and falls under CHU's [EU Dual-Use Export Compliance ICP](export-compliance.md).
3. **Mandatory Adversarial Covenant:** Physical badge + biometric entry to the Tartarus operations floor requires an active signed **CHU Adversarial Covenant** acknowledging immediate dismissal and statutory referral for any unauthorized access outside approved range boundaries.

---

## References & Bibliography

- Andriesse, D. (2018). *Practical Binary Analysis: Build Your Own Linux Tools for Binary Instrumentation, Analysis, and Disassembly*. No Starch Press, San Francisco, CA.
- Bejtlich, R. (2013). *The Practice of Network Security Monitoring: Understanding Incident Detection and Response*. No Starch Press, San Francisco, CA.
- Dotson, C. (2019). *Practical Cloud Security: A Guide for Secure Design and Deployment*. O'Reilly Media, Sebastopol, CA.
- Eagle, C., & Nance, K. (2020). *The Ghidra Book: The Definitive Guide*. No Starch Press, San Francisco, CA.
- Matrosov, A., Rodionov, E., & Bratus, S. (2019). *Rootkits and Bootkits: Reversing Modern Malware and Next Generation Threats*. No Starch Press, San Francisco, CA.
- National Security Agency (NSA). (2022). *Network Infrastructure Security Guide* (Version 1.0). U.S. Department of Defense, Fort Meade, MD.
- Organisation for Economic Co-operation and Development (OECD). (2022). *Security of the Domain Name System (DNS): An Introduction for Policy Makers* (OECD Digital Economy Papers, No. 331). OECD Publishing, Paris.
- Sikorski, M., & Honig, A. (2012). *Practical Malware Analysis: The Hands-On Guide to Dissecting Malicious Software*. No Starch Press, San Francisco, CA.
- Wolffenbuttel, T. (2026). *Defending Against Agent-Based Cyber-Attacks: Hands-On Purple Teaming, Identity Defense, Detection-as-Code, and Securing AI Agents in the Real World* (1st ed.). Cyberheaven Press, Netherlands.
