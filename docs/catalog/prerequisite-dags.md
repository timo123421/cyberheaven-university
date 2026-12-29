# Prerequisite Dependency Graphs (DAGs)

Auto-generated from `registry/courses.yaml` (`115` nodes, `241` directed prerequisite edges, verified **acyclic** via NetworkX). Solid arrows denote strictly earlier-semester prerequisites; dashed arrows denote same-semester Gate co-requisites.

## B.Sc. ASCE — Year 1 (Semesters 1–2)

```mermaid
flowchart LR
    subgraph S1["Semester 1"]
        MTH_111["MTH-111: Discrete Structures, Proof & Sy..."]
        MTH_112["MTH-112: Linear Algebra for Crypto, ML &..."]
        PRG_111["PRG-111: Algorithmic Thinking & Memory-C..."]
        SYS_111["SYS-111: From Transistors to Processes:..."]
        SEC_111["SEC-111: Adversarial Foundations & Threa..."]
        GLP_111["GLP-111: Cyber Law, Ethics, Epistemology..."]
    end
    subgraph S2["Semester 2"]
        MTH_121["MTH-121: Number Theory, Abstract Algebra..."]
        STA_121["STA-121: Probability, Information Entrop..."]
        PRG_121["PRG-121: C, Assembly, Linkers & Compiler..."]
        PRG_122["PRG-122: Memory-Safe Systems Programming..."]
        NET_121["NET-121: Packet-to-Backbone Networking &..."]
        GLP_122["GLP-122: Economics of Security, Risk Qua..."]
        GATE_I["GATE-I: Qualifying Gate I: Bare-Metal,..."]
    end
    MTH_111 --> MTH_121
    MTH_112 --> MTH_121
    MTH_111 --> STA_121
    MTH_112 --> STA_121
    PRG_111 --> PRG_121
    SYS_111 --> PRG_121
    PRG_111 --> PRG_122
    PRG_111 --> NET_121
    SYS_111 --> NET_121
    SEC_111 --> NET_121
    GLP_111 --> GLP_122
    MTH_111 --> GATE_I
    MTH_112 --> GATE_I
    PRG_111 --> GATE_I
    SYS_111 --> GATE_I
    SEC_111 --> GATE_I
    GLP_111 --> GATE_I
    MTH_121 -.-> GATE_I
    STA_121 -.-> GATE_I
    PRG_121 -.-> GATE_I
    PRG_122 -.-> GATE_I
    NET_121 -.-> GATE_I
    GLP_122 -.-> GATE_I
```

## B.Sc. ASCE — Year 2 (Semesters 3–4)

```mermaid
flowchart LR
    subgraph Prior["Prior Prerequisites"]
        GATE_I["GATE-I: Qualifying Gate I: Bare-Metal,..."]
        GLP_111["GLP-111: Cyber Law, Ethics, Epistemology..."]
        GLP_122["GLP-122: Economics of Security, Risk Qua..."]
        MTH_111["MTH-111: Discrete Structures, Proof & Sy..."]
        MTH_112["MTH-112: Linear Algebra for Crypto, ML &..."]
        MTH_121["MTH-121: Number Theory, Abstract Algebra..."]
        NET_121["NET-121: Packet-to-Backbone Networking &..."]
        PRG_111["PRG-111: Algorithmic Thinking & Memory-C..."]
        PRG_121["PRG-121: C, Assembly, Linkers & Compiler..."]
        PRG_122["PRG-122: Memory-Safe Systems Programming..."]
        SEC_111["SEC-111: Adversarial Foundations & Threa..."]
        STA_121["STA-121: Probability, Information Entrop..."]
        SYS_111["SYS-111: From Transistors to Processes:..."]
    end
    subgraph S3["Semester 3"]
        MTH_211["MTH-211: Computability, Complexity Theor..."]
        STA_211["STA-211: Statistical Inference, Anomaly..."]
        PRG_211["PRG-211: Secure Software Architecture, T..."]
        SYS_211["SYS-211: Operating System Kernels, Isola..."]
        NET_211["NET-211: Wireless, RF, 5G/6G Core & Non-..."]
        SEC_211["SEC-211: Offensive Engineering: Binary,..."]
    end
    subgraph S4["Semester 4"]
        MTH_221["MTH-221: Lattice Cryptography, Coding Th..."]
        PRG_221["PRG-221: Formal Verification: Theorem Pr..."]
        SYS_221["SYS-221: Distributed Systems, Cloud Cont..."]
        SEC_221["SEC-221: Applied Cryptography, PQC Migra..."]
        AIS_221["AIS-221: Machine Learning Foundations &..."]
        GLP_221["GLP-221: EU & Global Cyber Regulation: C..."]
        GATE_II["GATE-II: Qualifying Gate II: Integrated..."]
    end
    MTH_111 --> MTH_211
    MTH_121 --> MTH_211
    STA_121 --> STA_211
    MTH_112 --> STA_211
    PRG_111 --> PRG_211
    PRG_122 --> PRG_211
    SYS_111 --> SYS_211
    PRG_121 --> SYS_211
    PRG_122 --> SYS_211
    MTH_112 --> NET_211
    NET_121 --> NET_211
    SEC_111 --> SEC_211
    PRG_121 --> SEC_211
    NET_121 --> SEC_211
    MTH_112 --> MTH_221
    MTH_121 --> MTH_221
    MTH_211 --> MTH_221
    MTH_111 --> PRG_221
    PRG_122 --> PRG_221
    PRG_211 --> PRG_221
    NET_121 --> SYS_221
    SYS_211 --> SYS_221
    MTH_121 --> SEC_221
    STA_121 --> SEC_221
    PRG_122 --> SEC_221
    SEC_211 --> SEC_221
    MTH_112 --> AIS_221
    STA_211 --> AIS_221
    PRG_111 --> AIS_221
    GLP_111 --> GLP_221
    GLP_122 --> GLP_221
    GATE_I --> GATE_II
    MTH_211 --> GATE_II
    STA_211 --> GATE_II
    PRG_211 --> GATE_II
    SYS_211 --> GATE_II
    NET_211 --> GATE_II
    SEC_211 --> GATE_II
    MTH_221 -.-> GATE_II
    PRG_221 -.-> GATE_II
    SYS_221 -.-> GATE_II
    SEC_221 -.-> GATE_II
    AIS_221 -.-> GATE_II
    GLP_221 -.-> GATE_II
```

## B.Sc. ASCE — Year 3 (Semesters 5–6)

```mermaid
flowchart LR
    subgraph Prior["Prior Prerequisites"]
        AIS_221["AIS-221: Machine Learning Foundations &..."]
        GATE_II["GATE-II: Qualifying Gate II: Integrated..."]
        GLP_221["GLP-221: EU & Global Cyber Regulation: C..."]
        MTH_221["MTH-221: Lattice Cryptography, Coding Th..."]
        NET_121["NET-121: Packet-to-Backbone Networking &..."]
        NET_211["NET-211: Wireless, RF, 5G/6G Core & Non-..."]
        PRG_121["PRG-121: C, Assembly, Linkers & Compiler..."]
        PRG_211["PRG-211: Secure Software Architecture, T..."]
        PRG_221["PRG-221: Formal Verification: Theorem Pr..."]
        SEC_211["SEC-211: Offensive Engineering: Binary,..."]
        SEC_221["SEC-221: Applied Cryptography, PQC Migra..."]
        STA_211["STA-211: Statistical Inference, Anomaly..."]
        SYS_111["SYS-111: From Transistors to Processes:..."]
        SYS_211["SYS-211: Operating System Kernels, Isola..."]
        SYS_221["SYS-221: Distributed Systems, Cloud Cont..."]
    end
    subgraph S5["Semester 5"]
        FRG_251["FRG-251: Summer Forge I: Operational Res..."]
        STA_311["STA-311: Stochastic Processes, Extreme V..."]
        SYS_311["SYS-311: Trusted Hardware, Confidential..."]
        SEC_311["SEC-311: Live Red/Blue/Purple Operations..."]
        SEC_312["SEC-312: Digital Forensics, Incident Res..."]
        AIS_311["AIS-311: Agentic AI Security & Cyber Rea..."]
    end
    subgraph S6["Semester 6"]
        PRG_321["PRG-321: Verified Compilers, Sandboxing..."]
        SYS_321["SYS-321: Silicon Security, Side-Channels..."]
        SYS_322["SYS-322: Cyber-Physical Systems: OT/ICS,..."]
        SEC_321["SEC-321: Software Supply Chain Security,..."]
        SEC_322["SEC-322: Privacy-Enhancing Technologies..."]
        GLP_321["GLP-321: Geopolitics, Dual-Use Controls..."]
        GATE_III["GATE-III: Qualifying Gate III: 48-Hour Fu..."]
    end
    GATE_II --> FRG_251
    PRG_211 --> FRG_251
    SEC_221 --> FRG_251
    STA_211 --> STA_311
    AIS_221 --> STA_311
    SYS_211 --> SYS_311
    SYS_221 --> SYS_311
    SEC_221 --> SYS_311
    SEC_211 --> SEC_311
    SYS_221 --> SEC_311
    SYS_211 --> SEC_312
    NET_121 --> SEC_312
    SEC_211 --> SEC_312
    AIS_221 --> AIS_311
    SEC_211 --> AIS_311
    PRG_211 --> AIS_311
    PRG_121 --> PRG_321
    PRG_221 --> PRG_321
    SYS_211 --> PRG_321
    SYS_111 --> SYS_321
    SYS_311 --> SYS_321
    SEC_221 --> SYS_321
    NET_211 --> SYS_322
    SYS_211 --> SYS_322
    SYS_311 --> SYS_322
    PRG_211 --> SEC_321
    SEC_221 --> SEC_321
    SEC_311 --> SEC_321
    MTH_221 --> SEC_322
    SEC_221 --> SEC_322
    GLP_221 --> SEC_322
    GLP_221 --> GLP_321
    SEC_312 --> GLP_321
    GATE_II --> GATE_III
    FRG_251 --> GATE_III
    STA_311 --> GATE_III
    SYS_311 --> GATE_III
    SEC_311 --> GATE_III
    SEC_312 --> GATE_III
    AIS_311 --> GATE_III
    PRG_321 -.-> GATE_III
    SYS_321 -.-> GATE_III
    SYS_322 -.-> GATE_III
    SEC_321 -.-> GATE_III
    SEC_322 -.-> GATE_III
    GLP_321 -.-> GATE_III
```

## B.Sc. ASCE — Year 4 (Semesters 7–8)

```mermaid
flowchart LR
    subgraph Prior["Prior Prerequisites"]
        AIS_311["AIS-311: Agentic AI Security & Cyber Rea..."]
        FRG_251["FRG-251: Summer Forge I: Operational Res..."]
        GATE_III["GATE-III: Qualifying Gate III: 48-Hour Fu..."]
        GLP_321["GLP-321: Geopolitics, Dual-Use Controls..."]
        PRG_221["PRG-221: Formal Verification: Theorem Pr..."]
        SEC_221["SEC-221: Applied Cryptography, PQC Migra..."]
        SEC_311["SEC-311: Live Red/Blue/Purple Operations..."]
        SEC_312["SEC-312: Digital Forensics, Incident Res..."]
        SEC_321["SEC-321: Software Supply Chain Security,..."]
        SYS_221["SYS-221: Distributed Systems, Cloud Cont..."]
        SYS_311["SYS-311: Trusted Hardware, Confidential..."]
        SYS_322["SYS-322: Cyber-Physical Systems: OT/ICS,..."]
    end
    subgraph S7["Semester 7"]
        FRG_351["FRG-351: Summer Forge II: Frontier Engin..."]
        SEC_411["SEC-411: Sovereign & Enterprise Security..."]
        AIS_411["AIS-411: Autonomous Defense, Guardrails..."]
        GLP_411["GLP-411: Crisis Command, Cyber Litigatio..."]
        ELC_4xx_A["ELC-4xx-A: Technical Concentration Electiv..."]
        FRG_412["FRG-412: Project Phoenix I: Threat Proof..."]
    end
    subgraph S8["Semester 8"]
        SEC_421["SEC-421: Independent Adversarial Audit &..."]
        SYS_421["SYS-421: Chaos Engineering, SRE & Cyber..."]
        GLP_421["GLP-421: Boardroom Governance, Cyber Lia..."]
        ELC_4xx_B["ELC-4xx-B: Technical Concentration Electiv..."]
        FRG_421["FRG-421: Project Phoenix II: Production..."]
        GATE_IV["GATE-IV: Qualifying Gate IV: Project Pho..."]
    end
    GATE_III --> FRG_351
    FRG_251 --> FRG_351
    SYS_221 --> SEC_411
    SEC_221 --> SEC_411
    SEC_321 --> SEC_411
    AIS_311 --> AIS_411
    PRG_221 --> AIS_411
    SYS_311 --> AIS_411
    GLP_321 --> GLP_411
    SEC_312 --> GLP_411
    GATE_III --> ELC_4xx_A
    GATE_III --> FRG_412
    PRG_221 --> FRG_412
    SEC_321 --> FRG_412
    SEC_311 --> SEC_421
    SEC_321 --> SEC_421
    GLP_411 --> SEC_421
    SYS_221 --> SYS_421
    SYS_322 --> SYS_421
    SEC_411 --> SYS_421
    GLP_321 --> GLP_421
    GLP_411 --> GLP_421
    GATE_III --> ELC_4xx_B
    FRG_412 --> FRG_421
    FRG_351 --> FRG_421
    GATE_III --> GATE_IV
    FRG_412 --> GATE_IV
    FRG_421 -.-> GATE_IV
    SEC_421 -.-> GATE_IV
    SYS_421 -.-> GATE_IV
    GLP_421 -.-> GATE_IV
```

## B.Sc. Technical Electives & Optional EAC Physics

```mermaid
flowchart LR
    subgraph Prior["Prior Prerequisites"]
        AIS_221["AIS-221: Machine Learning Foundations &..."]
        GLP_221["GLP-221: EU & Global Cyber Regulation: C..."]
        GLP_321["GLP-321: Geopolitics, Dual-Use Controls..."]
        MTH_112["MTH-112: Linear Algebra for Crypto, ML &..."]
        MTH_221["MTH-221: Lattice Cryptography, Coding Th..."]
        NET_121["NET-121: Packet-to-Backbone Networking &..."]
        NET_211["NET-211: Wireless, RF, 5G/6G Core & Non-..."]
        PRG_121["PRG-121: C, Assembly, Linkers & Compiler..."]
        PRG_122["PRG-122: Memory-Safe Systems Programming..."]
        PRG_221["PRG-221: Formal Verification: Theorem Pr..."]
        PRG_321["PRG-321: Verified Compilers, Sandboxing..."]
        SEC_211["SEC-211: Offensive Engineering: Binary,..."]
        SEC_221["SEC-221: Applied Cryptography, PQC Migra..."]
        SEC_311["SEC-311: Live Red/Blue/Purple Operations..."]
        SEC_312["SEC-312: Digital Forensics, Incident Res..."]
        SEC_322["SEC-322: Privacy-Enhancing Technologies..."]
        STA_211["STA-211: Statistical Inference, Anomaly..."]
        SYS_111["SYS-111: From Transistors to Processes:..."]
        SYS_211["SYS-211: Operating System Kernels, Isola..."]
        SYS_221["SYS-221: Distributed Systems, Cloud Cont..."]
        SYS_311["SYS-311: Trusted Hardware, Confidential..."]
        SYS_321["SYS-321: Silicon Security, Side-Channels..."]
        SYS_322["SYS-322: Cyber-Physical Systems: OT/ICS,..."]
    end
    subgraph S1["Semester 1"]
        PHY_131["PHY-131: Calculus-Based Mechanics & Waves"]
    end
    subgraph S3["Semester 3"]
        PHY_231["PHY-231: Electromagnetism & Circuits"]
    end
    subgraph S5["Semester 5"]
        PHY_331["PHY-331: Semiconductor & Photonics Lab"]
    end
    subgraph S7["Semester 7"]
        ELC_401["ELC-401: Quantum Networking, QKD & Post-..."]
        ELC_402["ELC-402: Kernel & Hypervisor Vulnerabili..."]
        ELC_403["ELC-403: Advanced Rust Formal Verificati..."]
        ELC_404["ELC-404: GPU, TPU & AI-Accelerator Archi..."]
        ELC_405["ELC-405: Smart-Contract, DeFi, MEV & Cry..."]
        ELC_406["ELC-406: Bio-Cybersecurity, Genomic Priv..."]
        ELC_407["ELC-407: Maritime, Aviation & Rail Cyber..."]
        ELC_408["ELC-408: Anonymity Networks, Mixnets & A..."]
        ELC_409["ELC-409: Subsea Cables, ISP Core Defense..."]
        ELC_410["ELC-410: Malware Research, Threat Actor..."]
        ELC_411["ELC-411: Usable Privacy, UX Engineering..."]
        ELC_412["ELC-412: Open-Source Silicon Tape-Out St..."]
    end
    MTH_221 --> ELC_401
    SEC_221 --> ELC_401
    NET_211 --> ELC_401
    SYS_211 --> ELC_402
    SEC_211 --> ELC_402
    PRG_321 --> ELC_402
    PRG_122 --> ELC_403
    PRG_221 --> ELC_403
    SYS_311 --> ELC_404
    SYS_321 --> ELC_404
    AIS_221 --> ELC_404
    SYS_221 --> ELC_405
    PRG_221 --> ELC_405
    SEC_221 --> ELC_405
    SYS_322 --> ELC_406
    SEC_322 --> ELC_406
    GLP_221 --> ELC_406
    NET_211 --> ELC_407
    SYS_322 --> ELC_407
    NET_121 --> ELC_408
    SEC_221 --> ELC_408
    SEC_322 --> ELC_408
    NET_121 --> ELC_409
    SYS_221 --> ELC_409
    SEC_311 --> ELC_409
    PRG_121 --> ELC_410
    SEC_211 --> ELC_410
    SEC_312 --> ELC_410
    STA_211 --> ELC_411
    SEC_322 --> ELC_411
    GLP_321 --> ELC_411
    SYS_111 --> ELC_412
    SYS_321 --> ELC_412
    PHY_131 --> PHY_231
    MTH_112 --> PHY_231
    PHY_231 --> PHY_331
    SYS_111 --> PHY_331
```

## M.Sc. FCAD — Bridge, Universal Core, Seminars & Capstone

```mermaid
flowchart LR
    subgraph S0["Pre-Term"]
        CHU_500["CHU-500: Pre-Term Diagnostic Bridge"]
    end
    subgraph S1["Semester 1"]
        CHU_501["CHU-501: Frontier Threat Calculus & Geop..."]
        CHU_502["CHU-502: Formal Assurance & Specificatio..."]
        CHU_503["CHU-503: Autonomous Cyber Systems & Eval..."]
        CHU_504["CHU-504: Research Methods, Ethics & Dual..."]
    end
    subgraph S2["Semester 2"]
        CHU_6S1["CHU-6S1: Paper Replication & Artifact Ev..."]
        CHU_6S2["CHU-6S2: Security Economics & Mechanism..."]
        CHU_6S3["CHU-6S3: Usable Security & Human Factors..."]
        CHU_6S4["CHU-6S4: AI Governance & Frontier Evals"]
        CHU_6S5["CHU-6S5: Systems Security Reading Group"]
        CHU_6S6["CHU-6S6: Cryptographic Standardization P..."]
    end
    subgraph S3["Semester 3"]
        CHU_701["CHU-701: Graduate Residency / Lab Rotation"]
    end
    subgraph S4["Semester 4"]
        CHU_702["CHU-702: M.Sc. Thesis / Landmark Artifac..."]
    end
    CHU_500 --> CHU_501
    CHU_500 --> CHU_502
    CHU_500 --> CHU_503
    CHU_500 --> CHU_504
    CHU_504 --> CHU_6S1
    CHU_501 --> CHU_6S2
    CHU_504 --> CHU_6S3
    CHU_503 --> CHU_6S4
    CHU_504 --> CHU_6S4
    CHU_502 --> CHU_6S5
    CHU_502 --> CHU_6S6
    CHU_501 --> CHU_701
    CHU_502 --> CHU_701
    CHU_503 --> CHU_701
    CHU_504 --> CHU_701
    CHU_701 --> CHU_702
```

## M.Sc. FCAD — Track A — Autonomous AI Security & CRS

```mermaid
flowchart LR
    subgraph Prior["Prior Prerequisites"]
        CHU_500["CHU-500: Pre-Term Diagnostic Bridge"]
        CHU_502["CHU-502: Formal Assurance & Specificatio..."]
        CHU_503["CHU-503: Autonomous Cyber Systems & Eval..."]
        CHU_504["CHU-504: Research Methods, Ethics & Dual..."]
    end
    subgraph S1["Semester 1"]
        CHU_6A1["CHU-6A1: Advanced Fuzzing & Symbolic Exe..."]
        CHU_6A2["CHU-6A2: Multi-Agent CRS Architecture"]
    end
    subgraph S2["Semester 2"]
        CHU_6A3["CHU-6A3: Runtime Policy & ACS/AgBOM Enfo..."]
        CHU_6A4["CHU-6A4: Benchmark Design & Anti-Contami..."]
        CHU_6A5["CHU-6A5: Mechanistic Interpretability fo..."]
        CHU_6A6["CHU-6A6: Autonomous Patch Verification"]
    end
    CHU_500 --> CHU_6A1
    CHU_500 --> CHU_6A2
    CHU_503 --> CHU_6A3
    CHU_6A2 --> CHU_6A3
    CHU_503 --> CHU_6A4
    CHU_504 --> CHU_6A4
    CHU_503 --> CHU_6A5
    CHU_6A2 --> CHU_6A5
    CHU_502 --> CHU_6A6
    CHU_6A1 --> CHU_6A6
    CHU_6A2 --> CHU_6A6
```

## M.Sc. FCAD — Track B — PQC & Privacy-Enhancing Technologies

```mermaid
flowchart LR
    subgraph Prior["Prior Prerequisites"]
        CHU_500["CHU-500: Pre-Term Diagnostic Bridge"]
        CHU_501["CHU-501: Frontier Threat Calculus & Geop..."]
        CHU_502["CHU-502: Formal Assurance & Specificatio..."]
        CHU_503["CHU-503: Autonomous Cyber Systems & Eval..."]
    end
    subgraph S1["Semester 1"]
        CHU_6B1["CHU-6B1: Advanced Lattice & Code-Based C..."]
        CHU_6B2["CHU-6B2: Constant-Time Hardware/Software..."]
    end
    subgraph S2["Semester 2"]
        CHU_6B3["CHU-6B3: Threshold & MPC Protocols"]
        CHU_6B4["CHU-6B4: Zero-Knowledge Proofs & Verifia..."]
        CHU_6B5["CHU-6B5: Differential Privacy for LLMs"]
        CHU_6B6["CHU-6B6: Cryptographic Standardization &..."]
    end
    CHU_500 --> CHU_6B1
    CHU_500 --> CHU_6B2
    CHU_502 --> CHU_6B3
    CHU_6B1 --> CHU_6B3
    CHU_502 --> CHU_6B4
    CHU_6B1 --> CHU_6B4
    CHU_503 --> CHU_6B5
    CHU_6B1 --> CHU_6B5
    CHU_501 --> CHU_6B6
    CHU_6B1 --> CHU_6B6
    CHU_6B2 --> CHU_6B6
```

## M.Sc. FCAD — Track C — Silicon, CPS & Space Security

```mermaid
flowchart LR
    subgraph Prior["Prior Prerequisites"]
        CHU_500["CHU-500: Pre-Term Diagnostic Bridge"]
        CHU_501["CHU-501: Frontier Threat Calculus & Geop..."]
        CHU_502["CHU-502: Formal Assurance & Specificatio..."]
        CHU_503["CHU-503: Autonomous Cyber Systems & Eval..."]
    end
    subgraph S1["Semester 1"]
        CHU_6C1["CHU-6C1: Microarchitectural & Optical Fa..."]
        CHU_6C2["CHU-6C2: CHERI/CHERIoT Pure-Capability O..."]
    end
    subgraph S2["Semester 2"]
        CHU_6C3["CHU-6C3: Confidential GPU & Rack-Scale A..."]
        CHU_6C4["CHU-6C4: Industrial Control & Energy Gri..."]
        CHU_6C5["CHU-6C5: Automotive & Avionics Safety-Se..."]
        CHU_6C6["CHU-6C6: 6G Non-Terrestrial & Orbital Ne..."]
    end
    CHU_500 --> CHU_6C1
    CHU_500 --> CHU_6C2
    CHU_503 --> CHU_6C3
    CHU_6C1 --> CHU_6C3
    CHU_501 --> CHU_6C4
    CHU_6C2 --> CHU_6C4
    CHU_502 --> CHU_6C5
    CHU_6C2 --> CHU_6C5
    CHU_501 --> CHU_6C6
    CHU_6C1 --> CHU_6C6
```

## M.Sc. FCAD — Track D — Formal Verification, Verified OS & Compilers

```mermaid
flowchart LR
    subgraph Prior["Prior Prerequisites"]
        CHU_500["CHU-500: Pre-Term Diagnostic Bridge"]
        CHU_502["CHU-502: Formal Assurance & Specificatio..."]
        CHU_503["CHU-503: Autonomous Cyber Systems & Eval..."]
    end
    subgraph S1["Semester 1"]
        CHU_6D1["CHU-6D1: Machine-Checked OS Verification..."]
        CHU_6D2["CHU-6D2: RefinedRust 2, Verus & Lean 4 B..."]
    end
    subgraph S2["Semester 2"]
        CHU_6D3["CHU-6D3: Hypervisor & TEE Model Checking"]
        CHU_6D4["CHU-6D4: Verified Compilers & LLVM Sound..."]
        CHU_6D5["CHU-6D5: Agentic Proof Generation"]
        CHU_6D6["CHU-6D6: Rocq 9.3 Metaprogramming"]
    end
    CHU_500 --> CHU_6D1
    CHU_500 --> CHU_6D2
    CHU_502 --> CHU_6D3
    CHU_6D1 --> CHU_6D3
    CHU_502 --> CHU_6D4
    CHU_6D2 --> CHU_6D4
    CHU_502 --> CHU_6D5
    CHU_503 --> CHU_6D5
    CHU_6D2 --> CHU_6D5
    CHU_502 --> CHU_6D6
    CHU_6D1 --> CHU_6D6
```

## M.Sc. FCAD — Track E — Offensive Research, CTI & Supply Chain

```mermaid
flowchart LR
    subgraph Prior["Prior Prerequisites"]
        CHU_500["CHU-500: Pre-Term Diagnostic Bridge"]
        CHU_501["CHU-501: Frontier Threat Calculus & Geop..."]
        CHU_502["CHU-502: Formal Assurance & Specificatio..."]
        CHU_504["CHU-504: Research Methods, Ethics & Dual..."]
    end
    subgraph S1["Semester 1"]
        CHU_6E1["CHU-6E1: Kernel, Browser & Baseband Vuln..."]
        CHU_6E2["CHU-6E2: Zero-Day Triage & Automated PoV..."]
    end
    subgraph S2["Semester 2"]
        CHU_6E3["CHU-6E3: Firmware Reverse Engineering"]
        CHU_6E4["CHU-6E4: State-Actor CTI & Campaign Attr..."]
        CHU_6E5["CHU-6E5: SLSA v1.2 Ecosystem Hardening"]
        CHU_6E6["CHU-6E6: Dual-Use & Responsible Disclosu..."]
    end
    CHU_500 --> CHU_6E1
    CHU_500 --> CHU_6E2
    CHU_504 --> CHU_6E3
    CHU_6E1 --> CHU_6E3
    CHU_501 --> CHU_6E4
    CHU_504 --> CHU_6E4
    CHU_502 --> CHU_6E5
    CHU_6E2 --> CHU_6E5
    CHU_504 --> CHU_6E6
    CHU_6E1 --> CHU_6E6
    CHU_6E2 --> CHU_6E6
```

## M.Sc. FCAD — Track F — Cyber Resilience, Law, Governance & Crisis

```mermaid
flowchart LR
    subgraph Prior["Prior Prerequisites"]
        CHU_500["CHU-500: Pre-Term Diagnostic Bridge"]
        CHU_501["CHU-501: Frontier Threat Calculus & Geop..."]
        CHU_503["CHU-503: Autonomous Cyber Systems & Eval..."]
        CHU_504["CHU-504: Research Methods, Ethics & Dual..."]
    end
    subgraph S1["Semester 1"]
        CHU_6F1["CHU-6F1: Comparative Cyber Law"]
        CHU_6F2["CHU-6F2: International Cyber Diplomacy &..."]
    end
    subgraph S2["Semester 2"]
        CHU_6F3["CHU-6F3: Cyber Insurance & Supply-Chain..."]
        CHU_6F4["CHU-6F4: Epistemic Warfare & C2PA Proven..."]
        CHU_6F5["CHU-6F5: Crisis Communication & Director..."]
        CHU_6F6["CHU-6F6: AI Compliance Audit of High-Ris..."]
    end
    CHU_500 --> CHU_6F1
    CHU_500 --> CHU_6F2
    CHU_501 --> CHU_6F3
    CHU_6F1 --> CHU_6F3
    CHU_501 --> CHU_6F4
    CHU_503 --> CHU_6F4
    CHU_504 --> CHU_6F5
    CHU_6F1 --> CHU_6F5
    CHU_6F2 --> CHU_6F5
    CHU_503 --> CHU_6F6
    CHU_504 --> CHU_6F6
    CHU_6F1 --> CHU_6F6
```
