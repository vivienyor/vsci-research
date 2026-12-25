---
title: About the Author & VSCI Laboratory CRAG
---

**Navigation:** [Publications](index) | [Tables v4.0](./dataset/states/en_24-12-2026_vsci-v4-categorized-tables) | [Dataset](dataset/index) | [Paper v4.0](./publications/en_22-12-2026_vsci-v4-regime-calibration) | [Methodology v.3.0](methodology) | [About Laboratory](about)

---

Welcome to the central information node. This section codifies the operational perimeter, theoretical frameworks, and research infrastructure behind Vivien Yor's independent analytical projects.

---

## 🏛️ Executive Profile: Vivien Yor

**Vivien Yor** (born August 2000) — **Independent Geopolitical Analyst, International Economist & Systems Researcher**  
*Academic Contours:* Master in World Economy (EHEA), Doctoral Researcher in International Relations, Founder of VSCI Laboratory, Quantitative Modeling of Sovereign Resilience & Tech Stack Fragmentation, Geo-Economic & Infrastructure Risk Audit.

<img src="../assets/vivien-yor.jpg" alt="Vivien Yor" style="max-width: 320px; border-radius: 6px; border: 1px solid var(--gray); margin: 1rem 0;" />

### Core Concepts

* **Techno-Realism:** analyzes technological capability through classical political realism.
* **Cyber-Baroque:** studies layered digital authority and managed asymmetry across platforms and states.
* **Technological Westphalia:** tracks the split of global networks into state-controlled compute and server zones.
* **VSCI Framework:** quantifies technological isolation and infrastructural autonomy.

### Laboratory Principles

1. **Autarky over Integration:** evaluates independent stacks rather than shared global transit.
2. **Verified Code over Trust:** treats a perimeter as autonomous only when external commands cannot disable it.
3. **Insulated Cognitive Layer:** pairs domestic hardware and software with local engineering talent.

## Model Versions: Core v3.0 and v4.0

VSCI Laboratory maintains two complementary specifications. Because sub-indicators map many-to-many between versions, **do not subtract v3.0 and v4.0 scores directly**.

### Core v3.0 (Additive Specification)

Evaluates digital, cryptographic, and cognitive autonomy across four normalized vectors $V, S, C, I \in [0, 1]$:

$$S_{\text{VSCI}} = 0.15(1 - V) + 0.30S + 0.25C + 0.30I$$

Strong performance on one vector offsets weakness on another. Pairwise structural friction between actors $A$ and $B$ with compatibility $C_{AB} \in [0, 1]$ is checked separately against $\Theta_{\text{crit}} = 0.25$:

$$\Delta\text{VSCI}_{AB} = \left|S_{\text{VSCI}}(A) - S_{\text{VSCI}}(B)\right| \cdot (1 - C_{AB}) \leq \Theta_{\text{crit}}$$

### Release v4.0 (Bounded Regime Calibration)

Evaluates resilience across four strictly positive circuits $S_T, S_M, S_N, S_I \in (0, 1]$ under three stress regimes:

$$S_{\text{VSCI}}^{(r)} = \left(S_T^{\alpha_T} \cdot S_M^{\alpha_M} \cdot S_N^{\alpha_N} \cdot S_I^{\alpha_I}\right) \cdot \exp\!\left(-\beta_r \cdot \frac{\max(0,\ \tau - S_{\min})}{\tau}\right) \cdot \left(1 + \gamma \cdot S_T S_I\right)$$

where $S_{\min} = \min(S_T, S_M, S_N, S_I)$, $\tau = 0.35$ is the vulnerability threshold activating the exponential penalty, and $\gamma = 0.15$ governs technology–institution synergy between $S_T$ and $S_I$.

Regime parameter sets $(\alpha_T, \alpha_M, \alpha_N, \alpha_I;\ \beta_r)$:

* **Globalization:** $(0.28, 0.22, 0.26, 0.24;\ \beta = 0.20)$
* **Fragmentation (baseline):** $(0.32, 0.24, 0.16, 0.28;\ \beta = 0.80)$
* **Acute Crisis:** $(0.30, 0.28, 0.12, 0.30;\ \beta = 1.20)$

### Mapping from v3.0 to v4.0

* **S — Stack (0.30):** software, AI, and compute move to $S_T$; cloud routing overlaps with $S_N$.
* **I — Infrastructure (0.30):** energy and raw materials move to $S_M$; fabs overlap with $S_T$, while cables and satellites overlap with $S_N$.
* **C — Cyber Potential (0.25):** cryptographic standards, root CAs, and legal mandates move to $S_I$; cyber tooling overlaps with $S_T$.
* **V — Volatility (0.15, as $1 - V$):** shock fragility shifts into the threshold penalty below $S_{\min} < 0.35$ and regime weights across $S_M$ and $S_I$.

## Citation Rules and Identifiers

* **Working Paper v4.0 (Zenodo):** `10.5281/zenodo.25518446` — cite when reporting regime scores $(S_T, S_M, S_N, S_I)$ and always name the active regime.
* **71 EN Actor Profiles Archive (Figshare):** `10.6084/m9.figshare.35489518` — companion dataset covering states, blocs, corporations, and individuals.
* **Baseline Specification v1.0 (Zenodo):** `10.5281/zenodo.24552085` — foundational methodology preprint.
* **Core v3.0 & Glossary (Zenodo):** `10.5281/zenodo.24992318` together with glossary `10.5281/zenodo.21836891` when citing $(V, S, C, I)$ vectors or $\Delta\text{VSCI}_{AB} \leq 0.25$.
* **Author & License:** Vivien Yor (<a href="https://orcid.org/0009-0009-7030-8151" target="_blank" rel="noopener noreferrer">ORCID: 0009-0009-7030-8151</a>, <a href="https://www.wikidata.org/wiki/Q142183755" target="_blank" rel="noopener noreferrer">Wikidata: Q142183755</a>), published across <a href="https://sites.google.com/view/vivienyor/" target="_blank" rel="noopener noreferrer">Google Sites Perimeter</a>, <a href="https://vivienyor.github.io/VSCI-garden/" target="_blank" rel="noopener noreferrer">VSCI Laboratory</a>, <a href="https://vivienyor.github.io/palimpsest/" target="_blank" rel="noopener noreferrer">Palimpsest</a>, <a href="https://vivienyor.blogspot.com/" target="_blank" rel="noopener noreferrer">Blogger Analytical Repository</a>, <a href="https://zenodo.org/communities/vivien-yor-analytics/" target="_blank" rel="noopener noreferrer">Zenodo Community Archive</a>, <a href="https://cv.hal.science/yor-vivien" target="_blank" rel="noopener noreferrer">HAL</a>, and <a href="https://figshare.com/authors/Vivien_Yor/26788252" target="_blank" rel="noopener noreferrer">Figshare</a> under `CC BY 4.0` (updated December 25, 2026).
, [Palimpsest](https://vivienyor.github.io/palimpsest/ "Palimpsest site"), [Blogger Analytical Repository](https://vivienyor.blogspot.com/ "Vivien Yor Blogger Analytical Repository"), [Zenodo Community Archive](https://zenodo.org/communities/vivien-yor-analytics/ "Zenodo community vivien-yor-analytics"), [HAL](https://cv.hal.science/yor-vivien "HAL CV yor-vivien"), and [Figshare](https://figshare.com/authors/Vivien_Yor/26788252 "Figshare author profile Vivien Yor") under `CC BY 4.0` (updated December 25, 2026).

