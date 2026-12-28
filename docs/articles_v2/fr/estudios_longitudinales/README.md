# ⏳ Sous-série d'Études de Cas Longitudinales — Aethelgard v2 (`90 Jours` → `300 Ans`)

> ⬅️ [Retour à l'index de la Série v2](../README.md) · 🏠 [Retour au README principal](../../../../README.fr.md) · 🌹 [Comparer avec l'Étude de Cas v1 (Le Salon des Roses, 90 jours)](../../../articles/fr/salon_de_las_rosas/README.md)  
> 🌐 **Langue / Idioma :** [🇪🇸 Español](../../estudios_longitudinales/README.md) · [🇬🇧 English](../../en/estudios_longitudinales/README.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](../../de/estudios_longitudinales/README.md)

Cette sous-série évalue empiriquement **un même monde de référence — Aethelgard (`aethelgard_oakhaven_1200`, 20 biomes, 162 salles, 205 PNJ initiaux) — sur cinq horizons temporels croissants** (`90 jours`, `1 an`, `25 ans`, `125 ans` et `300 ans`), permettant :

1. **Une comparaison directe face à la Série v1** sur l'horizon commun de **90 jours** (même topologie, même population initiale, en mesurant l'apport du graphe causal, des perceptions divergentes, de la science autonome et de l'Historien du Monde §16 au-dessus du cortex cognitif v1).
2. **Une validation longitudinale multi-échelles** sur des horizons inatteignables pour la v1 (`1 an` → `1 génération` → `5 générations` → `3 siècles`), en mesurant les **8 dimensions formelles PFC §18.1**, la cohérence biographique (`0` contradiction), l'intégrité causale (`0` arête brisée), la fidélité de l'Historien (`grounding_score = 1.0`) et la divergence entre mondes jumeaux.

## Tableau des Livraisons (`6/6` ✅ Complète)

| # | Horizon | Échelle Principale | Axe d'Étude et Vérification Empirique | Statut |
|---:|---|---|---|---|
| **CS-00** | **`T = 0`** | Référence de base | [**Protocole reproductible, graines fixes, anatomie initiale d'Aethelgard v2 (`205` PNJ, `20` biomes) et correspondance V1 vs. V2**](00_protocolo_experimental_y_anatomia_base_t0.md) | ✅ Publié |
| **CS-01** | **`90 Jours`** | `tick` / `day` | [**Comparaison directe avec V1 (`90j` / `8 832` ticks) : chaîne causale §18.2 (*climat → marché → loi → rumeur*), boucle cognitive Dual LLM, 6 styles et SQLite J75**](01_horizonte_90_dias_comparativa_v2_vs_v1.md) | ✅ Publié |
| **CS-02** | **`1 An`** | `week` / `month` / `year` | [**Cycle annuel complet (`M0..M12` en `18,27 ms`) : invariance temporelle exacte (`53×week == 13×month == 1×year`), saisonnalité climatique et premiers jalons démographiques**](02_horizonte_1_ano_ciclo_estacional_e_invariancia.md) | ✅ Publié |
| **CS-03** | **`25 Ans`** | `month` / `year` | [**1 génération complète (`1200→1225`, `815,7 ms`) : `47` legs en 7 couches sans cloner `SkillLibrary`, `6` techs (`v1→v2`), dialogue G2 (`TTR 0,9024`) et biographies vérifiées**](03_horizonte_25_anos_primera_generacion_y_herencia.md) | ✅ Publié |
| **CS-04** | **`125 Ans`** | `year` / `decade` | [**5 générations complètes (`1200→1325`, `9,94 ms/an`) : courbe en V (`205→126→218`), Dynastie Thorne (`8` niveaux), `4/6` monuments à auteur oublié, redécouverte organique et `48` chapitres (`0` contradiction)**](04_horizonte_125_anos_cinco_generaciones_dinastias_y_olvido.md) | ✅ Publié |
| **CS-05** | **`300 Ans`** | `decade` / `century` | [**3 siècles + Mondes Jumeaux (`seed 2026` vs. `7777`) : convergence `260` vs. `96,6 %` de divergence tech, archive froide (`1 900`, `13,91 MB` RAM, SQLite `7,16 MB`), décalage multi-sociétés `1 300 ans`, `12,18 ms/an` et synthèse `CS-00→CS-05`**](05_horizonte_300_anos_tres_siglos_y_mundos_gemelos.md) | ✅ Publié |

## Règles de Rigueur Expérimentale et de Reproductibilité

* **Script reproductible officiel :** [`experiments/v2_aethelgard_longitudinal.py`](../../../../experiments/v2_aethelgard_longitudinal.py) (`python -m experiments.v2_aethelgard_longitudinal --seed 2026 --twin-seed 7777`).
* **Jeu de données empirique vérifié (`all_invariants_ok = true`, `v2.1.0` avec 26 sondes LLM dual en direct, `184,7 s`) :** [`data/v2_aethelgard_longitudinal_report.json`](../../../../data/v2_aethelgard_longitudinal_report.json).
* **Zéro donnée synthétique :** chaque tableau, chiffre, graphique SVG et dossier `[evt_...]` des 6 articles provient d'exécutions reproductibles menées dans le simulateur réel à graine fixe (`--seed`) et exportées dans des fichiers JSON auditables.
* **Vérification en espagnol d'abord et édition complète en 4 langues :** chaque livraison a d'abord été publiée et validée en [🇪🇸 Español](../../estudios_longitudinales/README.md) avec ses figures et couvertures SVG, puis intégralement traduite et localisée en [🇬🇧 English](../../en/estudios_longitudinales/README.md), en 🇫🇷 **Français** et en [🇩🇪 Deutsch](../../de/estudios_longitudinales/README.md) (`43` SVG localisés par langue · `172` au total).
