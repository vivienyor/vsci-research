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

### 🔮 Core Theoretical Framework
Operating outside the consensus frameworks of legacy think tanks, our research focuses on tectonic structural shifts in the global system, specifically examining the deep, non-negotiable nexus between **critical technologies**, **finite physical resources**, and **sovereign geopolitical alliances**.

#### Key Original Concepts
* **Techno-Realism** — An analytical approach evaluating technological power through the precise lens of classical political realism.
* **Cyber-Baroque** — A conceptual framework exploring the complex, fragmented, labyrinthine, and ornamental nature of modern digital power structures and governance via engineered asymmetry.
* **Technological Westphalia** — The ongoing, irreversible fragmentation of the global digital space into sovereign, state-controlled technological zones and server monopolies.
* **VSCI Methodology & Index** — A proprietary quantitative framework designed to measure and analyze a state's real level of technological insulation and infrastructure autarky.

---

## 🔬 The VSCI Laboratory Stance

The VSCI Laboratory operates as an independent, insulated research node in the era of **Cybernetic Baroque**. We completely reject the naive dogmas of digital romanticism and flat globalization. The contemporary world network is no longer a borderless global village; it is actively defragmenting into competitive cyber-feudal fortresses and regional algorithmic perimeters.

### 🛡️ The Intellectual Perimeter

<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 1rem; margin: 1.5rem 0;">

  <div style="border: 1px solid var(--lightgray); padding: 1.1rem; border-radius: 8px; background: var(--light);">
    <h4 style="margin-top: 0; color: var(--secondary);">📦 Autarky over Integration</h4>
    <p style="font-size: 0.9em; margin-bottom: 0; line-height: 1.45;">We document the structural decline of interconnected global networks and the emergence of independent, insulated technological circuits.</p>
  </div>

  <div style="border: 1px solid var(--lightgray); padding: 1.1rem; border-radius: 8px; background: var(--light);">
    <h4 style="margin-top: 0; color: var(--secondary);">🔐 Verified Code over Trust</h4>
    <p style="font-size: 0.9em; margin-bottom: 0; line-height: 1.45;">In our matrix, a digital perimeter is either absolute, or it is a legal fiction that can be remotely deactivated with a single host command.</p>
  </div>

  <div style="border: 1px solid var(--lightgray); padding: 1.1rem; border-radius: 8px; background: var(--light);">
    <h4 style="margin-top: 0; color: var(--secondary);">🧠 Insulated Cognitive Layer</h4>
    <p style="font-size: 0.9em; margin-bottom: 0; line-height: 1.45;">Silicon and software are obsolete without a dedicated human ecosystem. Independence requires the strict cultivation of local human capital.</p>
  </div>

</div>

---

# Version Crosswalk: Working Paper v4.0  vs Core v3.0

VSCI Laboratory maintains two complementary specifications under the shared VSCI umbrella. **Core v3.0** (*Vivien’s Sovereignty Complexity Index*) models digital, cryptographic, and cognitive perimeter autonomy across five fractal scales using a linear weighted sum over $(V, S, C, I)$. **Working Paper v4.0** (*Vivien’s Sovereign Capability Index*) models macro-state resilience across three stress regimes using bounded nonlinear aggregation, threshold damping ($\tau = 0.35$), and technology–institution synergy ($\gamma = 0.15$) over $(S_T, S_M, S_N, S_I)$.

> [!note] Scope Note
> Because the transition from `v3.0` to `v4.0` reorganizes sub-indicators (`many-to-many`) rather than renaming vectors one-for-one, scores from the two releases should not be subtracted directly.

## Mathematical Specifications

### Core v3.0 (Linear Four-Vector Model & Pairwise Friction)

For normalized actor vectors $V, S, C, I \in [0, 1]$, the composite Sovereign Capability Score is:

$$S_{\mathrm{VSCI}} = 0.15\,(1 - V) + 0.30\,S + 0.25\,C + 0.30\,I$$

Structural friction between two interacting actors $A$ and $B$ with contour compatibility $C_{AB} \in [0, 1]$ and critical threshold $\Theta_{\mathrm{crit}} = 0.25$ is evaluated separately as:

$$\Delta \mathrm{VSCI}_{AB} = \left| S_{\mathrm{VSCI}(A)} - S_{\mathrm{VSCI}(B)} \right| \cdot (1 - C_{AB}) \leq \Theta_{\mathrm{crit}}$$

### Working Paper v4.0 (Bounded Nonlinear Regime Model)

For normalized circuit scores $S_T, S_M, S_N, S_I \in (0, 1]$ with $S_{\min} = \min(S_T, S_M, S_N, S_I)$, vulnerability threshold $\tau = 0.35$, and synergy parameter $\gamma = 0.15$:

$$\mathrm{VSCI}_{4.0} = \exp\!\left(-\beta \left(\frac{\max(0, \tau - S_{\min})}{\tau}\right)^2\right) \cdot \sqrt{\prod_{k \in \{T, M, N, I\}} S_k^{\alpha_k}} \cdot \frac{1 + \gamma \sqrt{S_T S_I}}{1 + \gamma}$$

Regime parameter sets $(\alpha_T, \alpha_M, \alpha_N, \alpha_I;\, \beta)$:

- **Globalization:** $(0.28, 0.22, 0.26, 0.24;\, \beta = 0.20)$
- **Fragmentation (baseline):** $(0.32, 0.24, 0.16, 0.28;\, \beta = 0.80)$
- **Acute Crisis:** $(0.30, 0.28, 0.12, 0.30;\, \beta = 1.20)$

## Vector-to-Circuit Mapping

| v3.0 Vector | Primary v4.0 Target | Secondary Overlap | Mapping Rule |
| :--- | :--- | :--- | :--- |
| $S$ — Stack ($0.30$) | $S_T$ — Technology | $S_N$ — Networks | Software, AI, and compute move to $S_T$; cloud routing shifts to $S_N$ |
| $I$ — Infrastructure ($0.30$) | $S_M$ — Resources | $S_T$, $S_N$ | Energy and raw inputs move to $S_M$; fabs to $S_T$; cables and satellites to $S_N$ |
| $C$ — Cyber Potential ($0.25$) | $S_I$ — Institutions | $S_T$ — Technology | Crypto standards, Root CAs, and legal mandates move to $S_I$; cyber tools to $S_T$ |
| $V$ — Volatility ($0.15$, as $1 - V$) | Distributed penalty | $S_M$, $S_I$ | Shock fragility becomes the $S_{\min}$ penalty below $\tau = 0.35$ plus macro weights |

## Structural Differences to Note When Reading Profiles

- **No direct score subtraction:** `v3.0` evaluates $S_{\mathrm{VSCI}} = 0.15(1 - V) + 0.30S + 0.25C + 0.30I$ on a single static profile, whereas `v4.0` outputs regime-conditional scores for Globalization ($\beta = 0.20$), Fragmentation ($\beta = 0.80$), and Acute Crisis ($\beta = 1.20$).
- **Compensatory vs. bottleneck logic:** high performance in one vector offsets weakness in another under `v3.0`; under `v4.0`, any single circuit falling below $\tau = 0.35$ triggers exponential damping.
- **Preserved relational layer:** the pairwise friction rule $\Delta \mathrm{VSCI}_{AB} = |S_{\mathrm{VSCI}(A)} - S_{\mathrm{VSCI}(B)}| \cdot (1 - C_{AB}) \leq 0.25$ from `v3.0` remains a standalone compatibility check and is not absorbed into the single-actor `v4.0` formula.
- **Citation hygiene:** cite `DOI: 10.5281/zenodo.24992318` (with Glossary `10.5281/zenodo.21836891`) when referencing $(V, S, C, I)$ vectors or tier labels, and cite Working Paper `v4.0` (baseline `10.5281/zenodo.24552085`) when referencing regime scores $(S_T, S_M, S_N, S_I)$.


---


> *"When a sovereign space lacks an independent digital perimeter, its independence is merely a temporary permission granted by a remote server."* — **Vivien Yor**

---

### 📚 Research Repositories & Digital Contours

Academic works, policy briefs, and raw datasets are officially deposited and synchronized across international verified open-access nodes:

* **🌐 Central Node Hub:** [Google Sites Perimeter](https://sites.google.com/view/vivienyor/) — The core hub for the VSCI Laboratory, hosting full research projects and absolute methodology.
* **🌱 Digital Garden & Analytics:** [VSCI-Garden Repository](https://vivienyor.github.io/VSCI-garden/) — Extended analytical notes, conceptual maps, and working research drafts.
* **✍️ Operational Registry:** [Blogger Analytical Repository](https://vivienyor.blogspot.com/) — Operational updates, situational macroeconomic commentary, and field notes on current shifts.
* **📊 Open Data Vault:** [Zenodo Community Archive](https://zenodo.org/communities/vivien-yor-analytics) — Academic repository for officially deposited papers, verified mathematical models, and preprints at CERN Data Centre. Additional records are deposited across OSF and Mendeley and retrievable via DOI or author-name search.
* **👤 Verification Record:** [ORCID iD: 0009-0009-7030-8151](https://orcid.org/0009-0009-7030-8151) — Verified international researcher identifier and academic publication synchronization log.
* **Wikidata:** [Q142183755](https://www.wikidata.org/wiki/Q142183755)
