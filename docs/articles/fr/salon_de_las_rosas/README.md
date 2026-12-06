# Sous-série Avancée · Le Salon des Roses (90 Jours avec *Cognitive Seeding*)

> ⬅️ [Index général des articles](../README.md) · 🌐 **Langue / Language:** [🇪🇸 Español](../../salon_de_las_rosas/README.md) · [🇬🇧 English](../../en/salon_de_las_rosas/README.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](../../de/salon_de_las_rosas/README.md)

> **Étude de cas empirique longitudinale** centrée sur une salle complète d'**Aethelgard (`casa_meretrices` — Maison des Courtisanes / Salon des Roses)** et ses **5 résidentes principales**, injectées au Jour 0 avec des profils de *Cognitive Seeding* en 8 couches et observées au cours d'une simulation appariée complète de **90 jours (`8 640` ticks, `205` PNJ, `seed=42`)** comparant le **Moteur Heuristique de Contrôle** au **Routeur Dual LLM Local (`google/gemma-4-e2b` primaire + `lfm3-1.7b` rapide)**.

![Couverture éditoriale de la sous-série Le Salon des Roses](../../salon_de_las_rosas/images/salon_00_portada_salon_de_las_rosas.png)

## 1. Index des 6 Articles de la Sous-série

| # | Fichier | Protagoniste / Portée | Compétence Semée (J0 → J90) | Solde MP (J0 → J90) | Sondes Gemma 4 J90 (v40 vs. 4K) | Figures |
| :---: | :--- | :--- | :--- | :---: | :---: | :---: |
| **00** | [00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md](00_salon_de_las_rosas_ecosistema_arquitectura_y_estudio_90dias.md) | **Étude Maîtresse de la Salle (`casa_meretrices`)** · Écosystème, protocole apparié, Assemblée J45, pollinisation Voyager et audit de 4 anomalies réelles | 5 semées → 38 instances actives | 257,0 → 2 360,4 MP | **15/15 (100 %)** sém. vs. **4/15 (26,7 %)** | 1 PNG + 6 SVG + 3 Mermaid |
| **01** | [01_madame_margot_regente_diplomacia_y_cronica_90dias.md](01_madame_margot_regente_diplomacia_y_cronica_90dias.md) | **Madame Margot** (49, Régente du Salon) · Diplomatie, asile inviolable, instigatrice de l'Assemblée J45 (`11 OUI / 2 NON / 1 ABST`) et S2 J75 | `protocolo_diplomatico_salon` (`0,92 → 0,96`, 9 arts) | 85,0 → 582,09 MP | **3/3** sém. vs. **1/3** | 1 PNG + 3 SVG + 2 Mermaid |
| **02** | [02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md](02_rosalia_dama_de_naipes_tratado_azar_y_cronica_90dias.md) | **Rosalía** (29, Dame des Cartes et des Toasts) · Chronique canonique, Jeu de 40 cartes, Cour Royale (21), billets à ordre de 150 MP et limite éthique face à Julian | `partida_naipes_alta_mesa` (`0,88 → 1,00`, 9 arts) | 60,0 → 586,85 MP | **3/3** sém. vs. **1/3** | 1 PNG + 3 SVG + 2 Mermaid |
| **03** | [03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md](03_celina_dama_de_galanteria_retorica_y_cronica_90dias.md) | **Celina** (26, Dame de Causerie et de Galanterie) · Divergence émergente non scriptée : émissaire itinérante (`85,2 %` El Roble, `61` faits BT, `Lyra +0,90`) | `tertulia_retorica_galante` (`0,86 → 1,00`, 7 arts) | 42,0 → 25,21 MP | **3/3** sém. vs. **1/3** | 1 PNG + 3 SVG + 2 Mermaid |
| **04** | [04_viviana_cantora_laud_sincronia_y_cronica_90dias.md](04_viviana_cantora_laud_sincronia_y_cronica_90dias.md) | **Viviana** (24, Chanteuse et Dame du Luth) · Bouclier acoustique en mode mineur, *Complainte de la Balance Tordue*, diffusion réelle J75 et effondrement en boucle de Base 4K | `balada_laud_sincronia_acustica` (`0,87 → 1,00`, 7 arts) | 38,0 → 577,93 MP | **3/3** sém. vs. **0/3** | 1 PNG + 3 SVG + 2 Mermaid |
| **05** | [05_mirabel_danza_confidencias_y_cronica_90dias.md](05_mirabel_danza_confidencias_y_cronica_90dias.md) | **Mirabel** (22, Dame de Danse et de Confidences) · Thé au jasmin et à la mélisse, plus grande mémoire active (`338/458`), plus haut solde (`588,36 MP`) et plus forte cohésion (`309` int.) | `ritual_te_jazmin_confidencias` (`0,84 → 1,00`, 6 arts) | 32,0 → 588,36 MP | **3/3** sém. vs. **2/3** *(1 core + 0 écho)* → **1/3** sém. | 1 PNG + 3 SVG + 2 Mermaid |

## 2. Reproductibilité Directe

L'ensemble des données, graphiques et transcriptions de cette sous-série proviennent directement du code et du rapport empirique persisté dans le dépôt (sans écraser les exécutions précédentes de la série principale) :

- **Préréglages intégrés de manière permanente dans le simulateur :** [`memory/cognitive_seeding.py`](../../../../memory/cognitive_seeding.py#L342-L862) et [`apply_salon_de_las_rosas_seeding()`](../../../../memory/cognitive_seeding.py#L1151-L1212).
- **Suite de tests automatisés (`pytest`) :** [`tests/test_salon_de_las_rosas_seeding.py`](../../../../tests/test_salon_de_las_rosas_seeding.py).
- **Script expérimental apparié sur 90 jours :** [`experiments/salon_de_las_rosas_90d_eval.py`](../../../../experiments/salon_de_las_rosas_90d_eval.py).
- **Rapport JSON complet sur 90 jours (`8 640` ticks × 2 branches + 30 inférences Gemma 4) :** [`data/salon_de_las_rosas_90d_report.json`](../../../../data/salon_de_las_rosas_90d_report.json).

```bash
# 1. Vérifier le Cognitive Seeding des 5 résidentes et sa persistance SQLite WAL
python -m pytest tests/test_salon_de_las_rosas_seeding.py -v

# 2. Reproduire la simulation appariée sur 90 jours (nécessite LM Studio sur localhost:1234 pour la branche Dual)
python -m experiments.salon_de_las_rosas_90d_eval
```

---

*Retour à l'[index général des articles](../README.md) · Série principale : [01](../01_introduccion_arquitectura_cognitiva_desacoplada.md) · [02](../02_cortex_6modal_bitemporal_core_memory_rrf.md) · [03](../03_fast_decision_gating_sistema12_enrutador_dual_llm.md) · [04](../04_autonomia_d2a_goap_htn_expel_dreaming_coglod.md) · [05](../05_sociedad_emergente_economia_gobernanza_parentesco_secretos_justicia.md) · [06](../06_evaluacion_experimental_91dias_20benchmarks_perfilado_reproducibilidad.md).*
