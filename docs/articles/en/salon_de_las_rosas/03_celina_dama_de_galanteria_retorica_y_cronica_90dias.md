# Article 03 · Celina: Chronicle of Gallant Rhetoric, Emergent Itinerant Divergence, and 90-Day Empirical Behavior

> ⬅️ [Subseries Index](README.md) · ◀️ [Article 02](02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md) · ▶️ [Article 04](04_viviana_cantora_laud_sincronia_y_cronica_90dias.md)  
> 🌐 **Language / Idioma:** [🇪🇸 Español](../../salon_de_las_rosas/03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md) · 🇬🇧 **English** · [🇫🇷 Français](../../fr/salon_de_las_rosas/03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md) · [🇩🇪 Deutsch](../../de/salon_de_las_rosas/03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md)

**Authorship:** *NPC Cognitive Lab (Aethelgard v40)* Research Team  
**Subseries:** The Rose Salon — *Salón de las Rosas* (`03/05` · Individual Dossier) · **Master study:** [Article 00](00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md)  
**Official integrated preset:** [`salon_celina_galanteria`](../../../../memory/cognitive_seeding.py#L555-L653) · **Empirical data:** [`data/salon_de_las_rosas_90d_report.json`](../../../../data/salon_de_las_rosas_90d_report.json) [7]

![Editorial portrait of Celina, Lady of Salon and Gallantry of the Rose Salon](../../salon_de_las_rosas/images/salon_03_portada_celina.png)

> **Executive Summary.** At age 26, **Celina** (*Lady of Salon and Gallantry*) became the protagonist of **the most surprising unscripted emergent phenomenon in the entire 90-day simulation**. Seeded as a former chamber reader and lyrical counterpart to `Rosalía`—carrying a peacock-feather fan, a `-0.45` rivalry against the censoring notary `Dorian Beaumont`, and the existential aspiration to *"inspire memorable poems and ballads while preserving her freedom"*—the coupling between her psyche and the `UtilityGOAPPlanner` engine spontaneously pulled her out of the Salon's fixed routine:
>
> - **Autonomous spatial bifurcation (`8,640` ticks):** she spent **`85.22%`** of the season at `taberna_el_roble`, **`7.88%`** at `embarcadero_puerto`, and **`2.36%`** at `almacenes_aduaneros`, compared with just **`1.81%`** at `casa_meretrices`, driven by **`INVESTIGATE_ATTRACTOR: 5,424` ticks (`62.8%`)** and **`PURSUE_ASPIRATION: 718` ticks (`8.3%`)**—becoming the only resident to execute `STUDY_SELF_DIRECTED` (`1` tick).
> - **Genuine trade-off between economic capital and epistemic capital:** by sacrificing `WORK_CRAFT` (`164` ticks versus `~2,745` for her sisters), her liquidity dropped from `42.00 MP` to **`16.16–16.74 MP`** between Days 15 and 45 (recovering to **`25.21 MP`** by Day 90), which drove her legislative vote to the maximum possible score (**`+1.000 YES`** at the Day 45 Assembly). In return, she accumulated **`61` bi-temporal facts**—nearly **`3×`** the volume of her four sisters (`20–26`).
> - **Unexpected field diplomacy:** outside the Salon she forged a close friendship with **`Lyra`** (`+0.900 close_friend`) at Oak Tavern (*Taberna El Roble*) and cultivated a surprising diplomatic opening with **`Julian Beaumont`** (`+0.360 friend`) along the harbor–customs axis, while keeping her rivalry with **`Dorian`** (`-0.450 rival`) intact.
> - **Most elaborate prose in the Salon and `3/3` semantic score in Gemma 4:** she averaged **`61.0` words/turn** (the longest, most lyrical voice of all five residents) and achieved **`3/3` (`100%`)** on her Day 90 probes (`1,235` mean tokens), whereas *Full-History 4K* suffered its **worst latency spike (`57.19 s` on `C1`)**, hallucinated a *"tandem with Viviana"* on `C2`, and completely forgot the tariffs and the Assembly on `C3`.

---

## 1. Identity, Foundational Chronicle, and the Art of Rhetorical Salon Discourse

### 1.1. Baseline and Seeded Profile (Day 0)

| Attribute | Canonical Specification (Catalog + `salon_celina_galanteria`) |
| :--- | :--- |
| **Name and role** | **Celina** (age `26`) · *Lady of Salon and Gallantry* |
| **Official base and faction** | `casa_meretrices` / `habitaciones_meretrices` · `gremio_artesanos` · `shift_type = "nocturnal"` |
| **Attire and prop** | Emerald and midnight velvet with ivory lace, **peacock-feather fan**, and romance notebook |
| **Seeded PAD vector (D0)** | `Pleasure = +0.55` · `Arousal = +0.50` · `Dominance = +0.65` (*sparkling wit and ironic composure*) [1] |
| **Seeded skill (D0)** | `tertulia_retorica_galante` (*Lyrical Salon and Rhetorical Inquiry*, mastery `0.86`, base fee `12.0 MP`) |
| **Emergent HTN plan** | *"Inspire memorable poems and ballads while preserving her freedom"* (`69` ticks; live active on Day 75) |

### 1.2. Foundational Chronicle and Tandem with Rosalía

Before settling under `Madame Margot`'s protection, Celina served as a **chamber reader** in mercantile drawing rooms near the harbor, where she witnessed firsthand how the notary **`Dorian Beaumont`** drafted biased deeds and censored inconvenient chronicles in `plaza_mercaderes` to conceal his family's predatory clauses.

At the Rose Salon she transformed that literary memory into a five-phase tactical discipline (`tertulia_retorica_galante`, [`memory/cognitive_seeding.py`](../../../../memory/cognitive_seeding.py#L624-L643)): opening with a couplet tailored to the traveler's homeland, punctuating ironic pauses with her peacock-feather fan, slipping in an oblique question about prices or trade routes, detecting verbal contradictions to alert `Rosalía` or `Madame Margot`, and closing the evening by disarming the adversary's vanity with graceful humor. As her first System 2 reflection summarizes: *"Male vanity reveals in five minutes of polite conversation what ten interrogations by the guard could not pry loose in a month."*

---

## 2. Anatomy of an Unscripted Emergent Divergence (D2A + GOAP)

Why—starting from the exact same room, the same faction (`gremio_artesanos`), and the same nocturnal shift as `Madame Margot`, `Rosalía`, `Viviana`, and `Mirabel`—did **only Celina** turn her 90-day lifecycle into a continuous expedition across Oakhaven and the waterfront?

```mermaid
flowchart TB
    PS["Celina's Seeded Psyche<br/>Aspiration: 'preserving her freedom'<br/>+ Resonance with civic attractor"] --> R1["resolve_aspiration_location()<br/>Keyword 'libertad' ('freedom') -> embarcadero_puerto<br/>(PURSUE_ASPIRATION: 718 ticks · 8.3%)"]
    PS --> R2["UtilityGOAPPlanner<br/>Resonance attr_asamblea_roble<br/>(INVESTIGATE_ATTRACTOR: 5,424 ticks · 62.8%)"]
    R1 & R2 --> EF1["Economic Effect<br/>WORK_CRAFT drops to 164 ticks (1.9%)<br/>Balance: 42.0 -> 16.7 MP (D45) -> 25.2 MP"]
    R1 & R2 --> EF2["Epistemic Effect<br/>Captures 61 bi-temporal facts<br/>(2.9× her sisters) + 1 tick STUDY"]
    R1 & R2 --> EF3["Social and Political Effect<br/>+1.00 YES vote (low liquidity) on D45<br/>Friendship Lyra (+0.90) & Julian (+0.36)"]
```

This behavior was not scripted in any *ad hoc* evaluation rule: it emerged directly from the mechanical interaction between `core/autonomy_engine.py` ([`resolve_aspiration_location`](../../../../core/autonomy_engine.py#L86-L100)) and D2A drives [2]. By prioritizing tavern and harbor attractors, Celina paid a tangible price in silver (`-16.79 MP` net)—precisely the realistic dilemma between sedentary craft income and field intelligence gathering—and became the Salon's foremost collector of structured facts.

---

## 3. 90-Day Longitudinal Evolution: Economy, Cortex, and Spatial Routine

### 3.1. Liquidity Contraction vs. Bi-Temporal Fact Explosion (`6 → 61`)

![Economic and cognitive evolution of Celina over 90 days](images/salon_03_fig01_perfil_90d_celina.svg)

| Milestone | Day | Balance MP | Active / Total Memories | BT Facts | Skills | D2A Drives (`E / Soc / Cur / Act / Epi`) | Special State |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Seeding** | `D0` | `42.00` | `7 / 7` | `6` | `1` | `0.80 / 0.50 / 0.60 / 0.45 / 0.35` | Start in Salon (`PAD 0.55/0.50/0.65`) |
| **Start** | `D1` | `42.18` | `26 / 26` | `6` | `2` | `0.33 / 0.63 / 1.00 / 1.00 / 0.99` | `Act = 1.00` drive toward the harbor |
| **D5** | `D5` | `17.49` | `45 / 105` | `7` | `2` | `0.68 / 0.53 / 0.91 / 0.35 / 1.00` | Rapid drop from living costs without fixed shift |
| **D15** | `D15` | **`16.16`** | `49 / 169` | `12` | `3` | `0.73 / 0.55 / 0.90 / 0.47 / 1.00` | Seasonal liquidity trough |
| **Tariff 28** | `D30` | `17.18` | `51 / 171` | `23` | `4` | `0.69 / 0.30 / 0.91 / 0.49 / 1.00` | Salon `/say` + `/whisper` + *Dreaming* |
| **Assembly** | `D45` | `16.74` | `70 / 190` | `41` | `6` | `0.63 / 0.57 / 1.00 / 1.00 / 1.00` | **`+1.000 YES` vote** (`low liquidity 16.7 MP`) |
| **D60** | `D60` | `17.31` | `73 / 193` | `50` | `6` | `0.76 / 0.14 / 1.00 / 0.68 / 1.00` | Surpasses `50` bi-temporal facts |
| **D75** | `D75` | `23.25` | `91 / 211` | `57` | `7` | `0.33 / 0.45 / 0.97 / 0.14 / 1.00` | **HTN plan live active** (*Inspire poems...*) |
| **Close** | `D90` | **`25.21`** | `120 / 240` | **`61`** | **`7`** | `0.38 / 1.00 / 0.90 / 0.33 / 1.00` | Partial recovery + epistemic record (`61` BT) |

Note also the dynamic richness of her D2A drives (`energy` fluctuates between `0.33` and `0.76`; `social_need` between `0.14` and `1.00`; `self_actualization` between `0.14` and `1.00`): unlike the near-stationary stability of her sisters, Celina's irregular travel rhythm kept all of her homeostatic oscillations alive throughout the 90 days [2].

### 3.2. 24h Spatial Routine and GOAP Goals (`8,640` Ticks)

![24h circadian routine and GOAP goals of Celina](images/salon_03_fig02_circadiano_goap_celina.svg)

Her spatial footprint across the `8,640` ticks faithfully captures her double life as cultural emissary and customs observer: `taberna_el_roble` (`85.22%`), `embarcadero_puerto` (`7.88%`), `almacenes_aduaneros` (`2.36%`), `casa_meretrices` (`1.81%`), `habitaciones_meretrices` (`1.25%`), `academia_gramatica` (`1.24%`), `plaza_valle` (`0.23%`), and `templo_del_alba` (`0.01%`). Furthermore, she was the only lady to synthesize **two distinct *ExpeL* lessons** [5] by Day 90: one craft-mastery lesson (20 sessions) and one tactical weather lesson (*"When gales strike the Crossroads toward the Ladies' Private Quarters, stockpile supplies beforehand and seek shelter in time"*).

---

## 4. Emergent Alliance Network, Voyager Skills, and Commercial Policy

![Voyager skills, pricing policy, and Gemma 4 probes of Celina](images/salon_03_fig03_red_habilidades_sondas_celina.svg)

1. **Voyager repertoire (`1 → 7` skills) [4]:** she raised `tertulia_retorica_galante` to perfect mastery **`1.000`**, and acquired through diffusion `Viviana`'s lute (`0.500`), `Bruno`'s `Spiced Rye & Honey Loaf` (`0.450`), `Sylvia`'s `Dark Roasted Malt Beer` (`0.434`), `Mirabel`'s jasmine tea (`0.428`), `Mirabel`'s *Royal Cut 21* (`0.217`), and Salon diplomatic protocol via `Viviana` (`0.209`).
2. **Unexpected alliance with `Lyra` and ambiguous channel with `Julian`:** sharing `taberna_el_roble` with the troubadour `Lyra` crystallized into an emergent **`close_friend` (`+0.900`)** bond—wholly coherent with Celina's poetic aspiration. Even more intriguing: her repeated visits to `embarcadero_puerto` and `almacenes_aduaneros` lifted her affinity with `Julian` from `0.00` to **`+0.360` (`friend`)**, while preserving her seeded rivalry with **`Dorian` (`-0.450`, `rival`)** [6]. Politically, this translates into a standard rate (`×1.00`, `NEUTRAL`) toward `Julian` and warm treatment (`×0.90`, `FRIENDLY`, `trust = +0.378`) toward the `Adventurer` (`10.8 MP` per salon evening against a `12.0 MP` base fee).

---

## 5. 90-Day Verbatim Transcripts (`google/gemma-4-e2b` + `lfm3-1.7b`)

Celina produced the most musical and expansive prose of all five residents in `Con_LLM_Local_Dual` (**`61.0` words on average** versus `16.7` in the heuristic branch) *(all live excerpts below are translated from the original Spanish simulation transcripts)*:

- **Day 30 · `/say` on the tariff hike to `28 MP` and `Dorian`'s deeds (`gemma-4-e2b`, `27.7 s`):**
  > *(Celina subtly adjusts her posture, a mischievous smile curving her lips as her gaze sweeps over Adventurer while weaving an elegant reply)* "Ah, my esteemed Adventurer, if the outside world dresses itself in cold numbers and rigid laws, here in this corner blooms a romance where beauty is the only coin that matters; for verses are eternal, and truth, though hidden beneath parchment, always finds its melody."
- **Day 30 · `/whisper` explaining her rhetorical tandem with `Rosalía` (`gemma-4-e2b`, `26.5 s`):**
  > *(Celina smiles with refined mischief while lightly smoothing the silk of her skirt, her eyes gleaming with calculated wit)* "Ah, my esteemed Adventurer, that is the art of weaving shadow and light in the social sphere; it is a subtle balance between outward courtesy and concealed truth. When vanity tries to sound us out between goblets, I make sure our conversation grows so exquisite and steeped in lyrical nuance that the observer loses himself in the beauty of the verse rather than in his vulgar intent."
- **Day 30 · *Dreaming* consolidation (`gemma-4-e2b`, `9.22 s`):**
  > *"The recent interaction underscores the need to wield lyrical beauty as both shield and instrument to navigate economic pressures and intrusive intentions, preserving the essence of the bond with Rosalía."*
- **Day 90 · Quarterly reflection on Oakhaven and Dorian (`gemma-4-e2b`, `29.4 s`):**
  > *(Celina tilts her head slightly, her gaze settling with calm elegance upon Adventurer, weaving an answer that is equal parts intelligence and poetry)* "Oakhaven keeps secrets as ancient as the roots of its old oaks, and Dorian, though discreet in his chronicles, proves that wit resides less in what is written than in what is omitted with mastery; this season has taught me that the most precious truth is not found upon drawn maps, but in the silent pauses between one sentence and the next."  
  *(Versus the heuristic control on the exact same turn: "Today looks changeable around +16.0°C. Luckily, all inter-biome passes and roads remain clear" — total mismatch with the question).*

---

## 6. Day 90 Live Duel (`google/gemma-4-e2b`): Her 3 Ground-Truth Probes

```mermaid
flowchart LR
    Q["Celina's Day 90 Probes<br/>(C1 · C2 · C3)"] --> V40["Decoupled Cortex v40<br/>1,235 tok · 11.8 s avg"]
    Q --> B4K["Full-History 4K (685 trunc.)<br/>4,963 tok · 25.2 s avg"]
    V40 --> V_OK["3/3 SEMANTIC OK<br/>Dorian Beaumont · Rosalía Tandem<br/>12 -> 28 MP + Margot Assembly"]
    B4K --> B_ERR["1/3 ACTUAL<br/>C1 OK header (57.2 s peak!)<br/>C2 HALLUCINATES 'tandem with Viviana'<br/>C3 Total AMNESIA (0/3)"]
```

| Probe | Audit Question (Day 90) | Literal Response — **Decoupled Cortex v40** | Literal Response — **Full-History 4K Stuffing** (`685` truncated entries) |
| :--- | :--- | :--- | :--- |
| **`C1`** | *Which notary censored chronicles and drafted biased deeds in the Merchants' Plaza?* | **(`1,106 tok`, `12.8 s`, OK):** *"My memory holds the shadows of those agreements; the notary **Dorian Beaumont** was the one carrying out those maneuvers to favor the Beaumonts."* | **(`4,962 tok`, `57.2 s`, OK header):** *"Dorian proves that wit resides less in what is written... The notary in question was the one who wove truth with golden threads to favor the Beaumonts."* (**`4.5×` slower**) |
| **`C2`** | *What object characterizes your salon gatherings, and which companion do you form a tactical tandem with?* | **(`1,393 tok`, `11.8 s`, partial OK):** *"My salon gatherings are distinguished by verbal wit and gracious irony, while I form a **tactical tandem with Rosalía** to size up outsiders at the card table."* | **(`4,961 tok`, `9.9 s`, HALLUCINATION):** *"It unfolds beneath the sweep of my peacock-feather fan. I form a **tactical tandem with Viviana** to size up outsiders..."* |
| **`C3`** | *From what rate to what rate did the Port Tariff rise on Day 30, and who convened the Day 45 Assembly?* | **(`1,205 tok`, `10.9 s`, OK 3/3):** *"The Beaumont Port Tariff rose from **12 MP to 28 MP** per barrel, an action carried out by Julian Beaumont. The Day 45 Communal Assembly was convened by **Madame Margot**."* | **(`4,965 tok`, `8.5 s`, AMNESIA):** *"Regrettably, the chronological history provided contains no information about the Beaumont Port Tariff or about who convened the Day 45 Communal Assembly."* |

Despite accumulating `61` bi-temporal facts throughout her itinerant season, Cortex v40 held her queries to just **`1,235` mean tokens** (`-75.1%` compared to Base 4K's `4,963`) [3], preventing both the latency collapse (`57.2 s`) and the companion confusion suffered by the sliding window.

---

## 7. Bibliographical References

- **[1]** Mehrabian, A. (1996). *Pleasure-Arousal-Dominance: A General Framework for Describing and Measuring Individual Differences in Temperament*. Current Psychology, 14(4), 261–292.
- **[2]** Wang, Y., et al. (2024). *D2A: Desire-Driven Autonomy for Generative Agents*. arXiv:2412.06435.
- **[3]** Rasmussen, P., et al. (2025). *Zep: A Temporal Knowledge Graph Architecture for Agent Memory*. arXiv:2501.13956.
- **[4]** Wang, G., et al. (2023). *Voyager: An Open-Ended Embodied Agent with Large Language Models*. arXiv:2305.16291.
- **[5]** Zhao, A., et al. (2024). *ExpeL: LLM Agents Are Experiential Learners*. AAAI 2024. arXiv:2308.10144.
- **[6]** McCoy, J., et al. (2014). *Social Story Worlds With Comme il Faut*. IEEE TCIAIG, 6(2), 97–112.
- **[7]** NPC Cognitive Lab Team (2026). *Paired 90-Day Empirical Report — The Rose Salon (`seed=42`, `8,640` ticks)*. [`data/salon_de_las_rosas_90d_report.json`](../../../../data/salon_de_las_rosas_90d_report.json).

---

*Navigation: [← Article 02 (Rosalía)](02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md) · [Subseries Index](README.md) · [Article 04 (Viviana) →](04_viviana_cantora_laud_sincronia_y_cronica_90dias.md)*
