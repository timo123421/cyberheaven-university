# CyberHeaven University (CHU) — Visual Identity & Art Pipeline Style Guide (`v1.1`)

**Owner:** Visual Director & Art Pipeline Lead (`@art`)  
**Scope:** Exclusive specification for all imagery under `docs/assets/images/**` across CyberHeaven University (`B.Sc. ASCE`, `M.Sc. FCAD`, `4+1 Honors`, `HeavenForge Labs`, `Qualifying Gates I–IV`, and Institutional Architecture).  
**Edition Alignment:** Synchronized strictly with Founding Charter **Editie v1.1** (`2026-12-29`).

---

## 1. Visual Direction & Aesthetic Philosophy

CyberHeaven University's visual identity embodies **Dutch-Nordic modernist architectural precision fused with high-assurance scientific instrumentation**. Every illustration communicates calm institutional permanence, *Math-to-Metal Traceability*, and *Living Adversary Infrastructure* — never generic sci-fi clichés, neon cyberpunk clutter, or glowing stock-photo hackers.

### Core Medium & Rendering Style
- **Primary Style (Hard Style Lock):** **Architectural-technical editorial line-art illustration with crisp ink linework** (refined Ligne Claire technical monograph style, crisp dark ink outlines and stylized cel-shaded architectural surfaces — **strictly NOT photorealistic and NOT a 3D photo render**). Every AI-generated cover MUST match this exact illustrated line-art cohesion across the entire university.
- **Perspective:**
  - **Courses, Labs & Technical Systems:** Clean elevated three-quarter isometric or cutaway architectural perspective (`30°–40°` pitch) showcasing spatial clarity, physical trust boundaries, and precision engineering geometry.
  - **Campus Hero & Monumental Halls (e.g., Qualifying Gates, Moot Court):** Restrained elevated architectural overview or clean one-point architectural perspective with strong symmetry and calm spatial depth.
- **Materials & Texture Language:** Matte anodized dark slate, fluted obsidian-navy concrete and basalt, precision-machined brushed aluminum and slate steel, optical borosilicate and fractured obsidian glass, brushed copper/brass shielding and instrumentation, clean woven optical fiber conduits, and architectural warm oak/slate surfaces in civic halls.
- **Lighting Doctrine:** Deep, controlled architectural studio or European blue-hour dusk lighting. Primary illumination comes from **cool cyber-teal optical/structural pathways** balanced against **warm laboratory amber practical light** (tungsten desk lamps, precision brass instrumentation, guarded mechanical switches, interior workshop glow), accented by crisp **soft slate rim highlights**.

---

## 2. Canonical Color Palette

Every generated asset MUST adhere strictly to this unified palette:

| Role | Name | Hex | Usage Guidelines |
| :--- | :--- | :--- | :--- |
| **Primary Canvas / Shadows** | **Deep Obsidian Navy** | `#0B132B` | Deep architectural massing, negative space, twilight sky, shadow core, basalt & dark acoustic walls |
| **Structural Midtone** | **Midnight Slate** | `#1C2541` | Matte anodized enclosures, server monoliths, architectural concrete ribs, workbench tops, floor decks |
| **Primary Technical Accent** | **Cyber Teal** | `#00B4D8` | Optical light beams, fiber conduits, crystalline lattice refraction, subtle structural edge glow, defensive shield geometry *(secondary tint `#48CAE4`, deep `#0077B6`)* |
| **Primary Human / Physical Accent** | **Warm Laboratory Amber** | `#F59E0B` | Physical kill-switches, tungsten desk lamps, copper Faraday baffles, interior lab warmth, circuit-healing arcs, fracture caustics *(secondary `#FBBF24` / `#D97706`)* |
| **Specular & Drafting Accent** | **Soft Slate Highlights** | `#94A3B8` | Crisp rim lighting, beveled glass edges, brushed metal reflections, fine etched workbench grids *(bright accent `#CBD5E1`)* |

**Color Balance Rule:** Target roughly **60–70% Deep Obsidian Navy & Midnight Slate**, **15–20% Cyber Teal**, **10–15% Warm Laboratory Amber**, and **5–10% Soft Slate Highlights**. Avoid saturated purple, hot magenta, acid neon green, or blown-out white backgrounds.

---

## 3. Hard Non-Negotiable Content Rules

> [!CAUTION]
> **HARD RULE — STRICTLY ZERO TEXT IN ANY IMAGE**
> Every generated image MUST contain **ZERO**:
> - Text, letters, words, acronyms, course codes, or Latin/Greek characters
> - Numbers, numerals, clock faces with digits, binary strings (`0101`), or hex dumps
> - Mathematical equations, chalk/whiteboard notation, code snippets, or terminal output
> - UI labels, monitor readouts, HUD overlays, button legends, or keycap letters
> - Building signage, street signs, book-spine titles, plaques, flags with emblems, logos, seals, or watermarks

### Anti-Text Composition Safeguards
Because image generation models frequently hallucinate garbled glyphs on screens, panels, papers, and architectural facades, all prompts MUST:
1. Replace monitors/terminals with **turned-off matte obsidian displays, frosted dark glass with pure geometric light gradients, or physical optical/mechanical instruments**.
2. Avoid chalkboards, whiteboards, open books, printed documents, clocks, control-panel labels, and facade signage.
3. Explicitly include a tailored anti-text constraint clause at the end of every prompt.
4. Pass mandatory human-eye visual inspection via `read_file` before entering `manifest.json`; **any single stray character, fake glyph, or watermark triggers immediate rejection and regeneration**.

### Dual-Use & Academic Safety Rule
All offensive/adversarial themes (`SEC-211`, `SEC-311`, `SEC-421`, Track E, Tartarus) are visualized strictly as **architectural defense, optical cryptanalysis, isolated range hardware, structural fault containment, and precision engineering** — never depictions of real-world targets, weapons, violence, or recognizable commercial brands/trademarks.

---

## 4. Technical Delivery Specification & Naming Convention

### Image Parameters
| Property | Standard Specification |
| :--- | :--- |
| **Format** | **WebP** (lossy, Pillow `quality=82–88`, `method=6`, `sRGB`, stripped EXIF/XMP metadata) |
| **Aspect Ratio** | **16:9 widescreen** (`1600 × 900` standard target) for all course headers, lab banners, track headers, gate banners, and hero banners |
| **Max Dimensions** | **≤ 1600 px** on longest edge (strictly enforced by `scripts/image_audit.py`; never upscale beyond source resolution if source is smaller, otherwise downscale with `PIL.Image.Resampling.LANCZOS`) |
| **Target File Size** | **~150–300 KB** per WebP (tune quality within `82–88`, stepping down only if needed to remain crisp and lightweight without banding) |
| **Color Profile** | Standard `RGB` (no alpha channel unless explicitly required; convert `RGBA`/`P` cleanly to `RGB`) |

### Directory & Naming Convention (Edition `v1.1` Codes Only)
Never use deprecated `v1.0` course codes (`frg-311`, `frg-411`, `chu-511..521`, `chu-611..666`, `chu-711`, `chu-721`).

- **Course Images (`111` files):**  
  `docs/assets/images/courses/<code-lowercase>.webp`  
  Examples: `mth-121.webp`, `prg-221.webp`, `sys-311.webp`, `frg-251.webp`, `frg-421.webp`, `chu-501.webp`, `chu-6a1.webp`, `chu-6s1.webp`, `chu-702.webp`, `elc-401.webp`, `phy-131.webp`
- **Institution, Lab, Track, Year, Gate & Portal Banners (`33` files):**  
  `docs/assets/images/institution/<slug>.webp`  
  Canonical slugs (matching `docs/assets/images/manifest.json` 1:1):
  - Campus & Programs (`5`): `hero-campus.webp`, `program-bsc.webp`, `program-msc.webp`, `program-honors-4plus1.webp`, `program-eac.webp`
  - Eight HeavenForge Labs (`8`): `lab-tartarus.webp`, `lab-silicon.webp`, `lab-ot-ics.webp`, `lab-rf-orbital.webp`, `lab-prometheus.webp`, `lab-aegis.webp`, `lab-foundry.webp`, `lab-moot-court.webp`
  - Six M.Sc. Tracks (`6`): `track-a-ai-crs.webp`, `track-b-pqc-pets.webp`, `track-c-silicon-cps.webp`, `track-d-formal-os.webp`, `track-e-offensive-cti.webp`, `track-f-policy-risk.webp`
  - Four B.Sc. Years (`4`): `year-1.webp`, `year-2.webp`, `year-3.webp`, `year-4.webp`
  - Four Qualifying Gates (`4`): `gate-1.webp`, `gate-2.webp`, `gate-3.webp`, `gate-4.webp`
  - Institutional Portals (`6`): `portal-charter.webp`, `portal-governance.webp`, `portal-accreditation.webp`, `portal-assessment.webp`, `portal-shadow-transcript.webp`, `portal-labs.webp`

---

## 5. Discipline Visual Motif Matrix (Cohesion Across ~145 Wave 1 Assets)

To ensure all 115+ course pages and ~30 institutional banners read as a single curated monograph while remaining visually distinct per subject:

| Category / Discipline | Primary Visual Vocabulary | Teal vs. Amber Balance |
| :--- | :--- | :--- |
| **`MTH` (Mathematics & Crypto Math)** | Optical benches, precision geometric polyhedra, elliptic-curve crystal lattices, fractured obsidian prisms, brass calipers, interference caustics | Teal incident beams refracting into amber anomaly rays |
| **`STA` (Probability, Entropy & Tail Risk)** | Sculptural wave-topography chambers, physical Galton/stochastic glass bead arrays, extreme-value ridge contours in milled slate and amber glass | Balanced slate relief with amber tail-peak highlights |
| **`PRG` (Programming, Rust & Formal Verification)** | Interlocking precision-milled mechanical puzzle blocks, watertight modular bulkheads, proof-tree brass/crystal armatures, isolated memory vaults | Cool teal structural linkages, amber safety-boundary locks |
| **`NET` (Networking, RF, 5G/6G & Orbital)** | Sweeping subterranean fiber-optic routing manifolds, anechoic RF pyramid chambers, parabolic waveguides, orbital satellite geometric arcs | Dominant teal wave/fiber geometry, amber antenna feeds |
| **`SYS` (Silicon, OS, TEEs, OT/ICS & Space)** | Silicon wafer die cross-sections, layered enclave concentric vaults, industrial turbine/substation architectural micro-twins, CHERI capability rings | Dark matte silicon/slate with amber copper buses and teal core glows |
| **`SEC` (Offensive, Defensive, PQC, Supply Chain, PETs)** | Hardened vault airlocks, cryptographic key-forge monoliths, provenance chain glass links, concentric threat-containment baffles | High-contrast obsidian vaults with amber tamper seals and teal shields |
| **`AIS` (ML, Adversarial AI & Cyber Reasoning Systems)** | Suspended crystalline neural polyhedra, layered translucent containment shields, automated golden circuit-healing arcs, isolated inference cores | Luminous teal neural lattice framed by amber self-healing arcs |
| **`GLP` (Law, Governance, Economics & Epistemic Security)** | Modernist Hague-style architectural debating amphitheaters, dark slate civic chambers, warm timber/brass acoustic panels, glass provenance prisms | Predominantly warm amber architectural lighting with cool teal clerestory accents |
| **`FRG` / `PHX` (Summer Forges & Project Phoenix)** | Multi-bay architectural engineering foundries, crane-lit integration halls uniting hardware, optical compute, and civic documentation | Dramatic amber foundry glow balanced by teal precision optical rigs |
| **`HeavenForge Labs` & `Gates I–IV`** | Monumental physical European research infrastructure: underground server vaults, cleanroom photonics tables, Faraday chambers, austere air-gapped exam halls | Strong architectural symmetry, physical brass/amber controls, cool teal structural lines |

---

## 6. Standardized Prompt Formula

Every prompt passed to `image-generator` follows a 5-part structure:

1. **Medium & Framing (Style Lock):** `Architectural-technical editorial line-art illustration with crisp ink linework (refined Ligne Claire technical monograph style, strictly NOT photorealistic and NOT a 3D photo render) in 16:9 widescreen composition, [clean isometric three-quarter / architectural cutaway / elevated architectural overview] perspective.`
2. **Physical Subject & Setting:** Concrete architectural, optical, or engineering objects rendered in tactile real-world materials (obsidian basalt, anodized slate, borosilicate glass, brushed brass/copper, optical fiber).
3. **Palette & Lighting Lock:** Explicit anchoring to `deep obsidian navy (#0B132B)`, `dark slate (#1C2541)`, `cyber teal (#00B4D8)`, `warm laboratory amber (#F59E0B)`, and `soft slate (#94A3B8)` rim lighting.
4. **Quality & Mood:** `Museum-grade editorial illustration aesthetic, razor-sharp crisp geometry, calm institutional gravitas, controlled volumetric studio lighting.`
5. **Anti-Text Negative Guardrail:** `Strictly no text, no letters, no numbers, no equations, no symbols, no readable monitors, no labels, no signage, no logos, no watermarks.`

---

## 7. Dual-Source Pipeline (Procedural Baseline + AI Upgrade), QA & Manifest

To guarantee the university site and validation suite never stall on upstream image-model capacity (`HTTP 503`), CHU runs a **dual-source deterministic pipeline** inside `docs/assets/images/_pipeline/`:

1. **Deterministic Procedural Cover Art (`_pipeline/procedural_cover.py`):**
   - Renders high-craft, 2× supersampled (`3200×1800` → LANCZOS → `1600×900`) text-free WebP covers in the canonical palette using Pillow + NumPy, seeded deterministically by asset ID (`SHA-256`) with distinct geometric/architectural motif families per discipline, lab, track, and gate.
   - Ships immediately with `"source": "procedural"` in `manifest.json` so every course and institutional page has crisp, zero-text visual art from day one.
2. **Seamless AI Upgrade Ingestion (`_pipeline/ingest_ai.py` + `_pipeline/ai_prompts.json`):**
   - Stores canonical art-directed prompts in `_pipeline/ai_prompts.json` for every asset.
   - When `image-generator` outputs raw PNG/JPEG files, `ingest_ai.py` converts/resizes them (`<= 1600px` max side, quality `82–88`, `method=6`, sRGB RGB) to the **exact same WebP path** and atomically updates `manifest.json` from `"source": "procedural"` to `"source": "ai"`.
   - Zero Markdown edits are ever required during AI upgrades because filenames remain invariant.

### 7.1 Post-Processing Standard (Pillow)
1. Open raw generated PNG/JPEG with `PIL.Image.open(...)` and convert to `RGB`.
2. Enforce 16:9 widescreen framing and resize so `max(width, height) <= 1600` using `Image.Resampling.LANCZOS` (standard output `1600 × 900` when source is ≥ 1600 px wide; exact source ratio preserved when already 16:9 and ≤ 1600 px).
3. Save as WebP (`format="WEBP"`, `quality=82–88`, `method=6`, tuning downward within `82–88` if needed to land cleanly inside `~150–300 KB` while preserving crisp gradients and sharp edges).

### 7.2 Mandatory Visual Inspection Checklist (`read_file`)
Every single generated WebP (both `"procedural"` and `"ai"`) MUST be opened directly via `read_file` and audited against 5 criteria:
- [ ] **Zero Text/Glyphs:** Zero letters, pseudo-letters, numbers, equations, UI words, logos, or watermarks anywhere (including tiny background surfaces or reflections).
- [ ] **Palette Cohesion:** Dominated by deep obsidian navy & dark slate, with disciplined cyber teal and warm laboratory amber accents.
- [ ] **Style Consistency:** Matches the cinematic isometric / architectural-technical editorial aesthetic across the whole set.
- [ ] **Subject Fidelity:** Clearly represents the specific CHU course, lab, track, or gate theme from `v1.1-nl.md`.
- [ ] **Technical Spec:** Verified WebP, `max(w, h) <= 1600`, clean 16:9 aspect ratio, target file size without compression artifacts.

### 7.3 Asset Registry (`docs/assets/images/manifest.json`)
Every verified asset is registered in `docs/assets/images/manifest.json`, keyed by canonical Asset ID (`"MTH-121"`, `"hero-campus"`, `"lab-tartarus"`, `"track-a-ai-crs"`, `"gate-1"`, etc.):

```json
{
  "MTH-121": {
    "path": "docs/assets/images/courses/mth-121.webp",
    "width": 1600,
    "height": 900,
    "size_kb": 214.5,
    "prompt": "...",
    "category": "course",
    "source": "procedural",
    "verified": true
  }
}
```

- Valid `category` values: `"course"`, `"institution"`, `"lab"`, `"track"`, `"gate"`.
- Valid `source` values: `"procedural"` (deterministic baseline) or `"ai"` (upgraded AI illustration).
- The `prompt` field ALWAYS stores the canonical AI-generation upgrade target prompt (even while `"source": "procedural"`), keeping each asset ID coupled to its exact art-directed prompt for automated AI ingestion via `_pipeline/ingest_ai.py`.
- Every entry MUST have `"verified": true` only after direct visual inspection via `read_file` succeeds.

---

## 8. Official Brand Identity Vectors (`docs/assets/brand/`)

Four standalone, XML-validated SVG vector marks establish CyberHeaven University's institutional brand identity across the MkDocs Material site, browser chrome, and W3C Verifiable Credential diploma exports. All four strictly follow the §2 palette (`#0B132B` deep obsidian navy, `#1C2541` midnight slate, `#00B4D8` cyber teal, `#F59E0B` warm laboratory amber, `#94A3B8` soft slate).

| Asset Path | `viewBox` | Role & Typographic Policy |
| :--- | :--- | :--- |
| `docs/assets/brand/chu-logo.svg` | `0 0 64 64` | Hexagonal obsidian shield enclosing faceted cyber-teal crystal lattice and golden proof keystone. Zero text; used as Material header `theme.logo`. |
| `docs/assets/brand/favicon.svg` | `0 0 64 64` | High-contrast rounded obsidian badge with bold teal cube-hexagon and golden center keystone. Zero text; used as `theme.favicon`. |
| `docs/assets/brand/chu-seal.svg` | `0 0 200 200` | Official circular university seal with golden guilloché perimeter, five-phase nodal core, and curved inscriptions (*CYBERHEAVEN UNIVERSITY* / *OPEN CURRICULUM • VERIFIABLE ASSURANCE • MMXXVII*). Programmatic SVG typography is explicitly permitted on the official seal. |
| `docs/assets/brand/certificate-frame.svg` | `0 0 1200 850` | Landscape certificate diploma frame with subtle isometric guilloché lattice watermark, beveled gold/teal architectural corners, and institutional header. Programmatic SVG typography is explicitly permitted on the diploma frame. |

### 8.1 Certificate Frame Safe Layout Coordinates (`1200 × 850`)
Dynamic certificate generators (`tools/campus/cert_svg.py` and client-side `docs/javascripts/verify.js`) compose learner metadata strictly inside these reserved zones:
- **Institutional Header (pre-rendered):** `y = 68..201`
- **Main Recipient / Course / Achievement Zone:** `x = 110..1090`, `y = 220..565`
- **Signature / Metadata Rule (bottom-left):** horizontal rule at `x = 110..430`, `y = 688`
- **Official Seal Cradle (bottom-center):** centered `(600, 662)`, `r = 58` (place `chu-seal.svg` at `x = 542, y = 604, width = 116, height = 116`)
- **QR Verification Frame (bottom-right):** `x = 945..1075`, `y = 586..716` (`130 × 130` inner frame)
- **Open Campus Disclaimer Band (footer):** divider at `y = 744`; place mandatory disclaimer at `y = 766..788`

---

## 9. Architectural Motion Films, Audio & Closed Captions (`docs/assets/video/`)

Four streaming-optimized architectural motion films — featuring dual neural documentary narration, an original synthesized dark-academia ambient score, dynamic blueprint-to-color visual storytelling, matching WebP posters, and synchronized W3C WebVTT closed captions — power the flagship home page, Open Campus portal, HeavenForge Labs hub, and Programs overview.

> **Provenance & Honesty Notice:** All four MP4 files are **programmatic architectural motion films** rendered deterministically by `docs/assets/images/_pipeline/build_videos.py` and `docs/assets/images/_pipeline/audio_engine.py` strictly from CyberHeaven University's **33/33 verified AI institutional illustrations** (`docs/assets/images/institution/*.webp`), paired with neural voiceover (`en-GB-RyanNeural` & `en-GB-SoniaNeural` via `edge-tts`) and an original Python-synthesized stereo ambient score + architectural foley. They are **NOT** live-action footage or generative AI video.

### 9.1 Technical Specification
- **Video Stream:** `1280 × 720` (exact 16:9), `24 fps`, progressive H.264 (`libx264`, High Profile L4.0), `yuv420p`, `-movflags +faststart` (`moov` atom placed before `mdat`).
- **Audio Stream:** `48 kHz` stereo AAC-LC (`96 kbps`), broadcast sidechain-ducked (`-9.5 dB` under narration) and soft-limited (`-1.5 dBFS` peak). `hero-loop.mp4` carries a seamless cross-wrapped 14.0s ambient D-minor soundscape (played muted by default via `<video autoplay muted loop>`).
- **Dynamic Storytelling Engine:** Word-level `WordBoundary` timestamps synchronize multi-shot narrative cuts, diagonal Sobel cyan blueprint-to-color laser reveals, 3-Act architectural banners, slide-in obsidian lower-third cards, word-triggered kinetic telemetry pills (including live Five-Phase `BUILD → PROVE → BREAK → DEFEND → LITIGATE` light-up), and a live 12-band audio-reactive spectrum HUD.
- **Size Ceiling:** Strictly `<= 8.0 MB` per MP4 for fast static hosting on GitHub Pages.
- **Accessibility & Reduced Motion:** Every MP4 pairs with an exact `1280 × 720` `.webp` poster (`quality=88, method=6`) for `<video poster="...">` and `@media (prefers-reduced-motion: reduce)`, and all three narrated documentaries include synchronized `.vtt` closed captions (`<track kind="captions" srclang="en">`).

### 9.2 Motion Film Catalog

| Film, Poster & Captions (`docs/assets/video/`) | Duration | Size | Audio, Storytelling & Typographic Policy |
| :--- | :---: | :---: | :--- |
| `hero-loop.mp4` + `hero-loop-poster.webp` | `14.0s` | `2.51 MB` / `175.9 KB` | Seamless visual + D-minor ambient soundscape loop (`hero-campus` → `lab-tartarus` → `track-a-ai-crs` → `hero-campus`). **Strictly zero text and zero progress bar** so HTML hero headlines/CTAs overlay cleanly. |
| `campus-tour.mp4` + `campus-tour-poster.webp` + `campus-tour.vtt` | `93.3s` | `6.17 MB` / `175.6 KB` | 3-Act dual-narrated documentary weaving 15 verified AI covers (campus, Charter live Five-Phase sequence, B.Sc. Years 1–4, Gates I–IV, HeavenForge, Assessment/Shadow Transcript, Governance/Accreditation) with blueprint reveals and word-synced pills. |
| `heavenforge-tour.mp4` + `heavenforge-tour-poster.webp` + `heavenforge-tour.vtt` | `101.7s` | `6.18 MB` / `179.5 KB` | Dual-narrated subterranean descent opening on `portal-labs` through Zone A & Zone B across all **8/8 verified AI laboratory covers** (`lab-tartarus` through `lab-moot-court`) with C-minor ambient tension score. |
| `programs-overview.mp4` + `programs-overview-poster.webp` + `programs-overview.vtt` | `83.5s` | `6.12 MB` / `144.7 KB` | 3-Act narrated showcase covering B.Sc. ASCE, M.Sc. FCAD, all **6/6 M.Sc. Tracks (A–F)**, the 4+1 Integrated Honors Fast-Track, and the ABET EAC Physics Dual-Track with E-minor ambient score. |
