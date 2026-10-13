# PMO Cockpit — Ludivine

**Statut du document :** baseline opérationnelle sourcée, promue après revue Codex achevée et fusion du PR #3 le 13 octobre 2026.  
**Identité :** `YW-000404` — Ludivine ; dépôt canonique : `yj000018/LUDIVINE` ; branche primaire : `main`.  
**Périmètre :** pilotage portefeuille → projet → macro-bloc → session/source. Aucune gestion de micro-tâches.

## 1. Finalité

Rendre le projet Ludivine navigable et gouvernable sans confondre :

- l’œuvre narrative et le corpus Scrivener→Obsidian ;
- les sources primaires, les représentations de corpus et les audits IA ;
- les décisions établies, les working states datés et les hypothèses ;
- le stream créatif L1 et les systèmes adjacents tels qu’ASE.

## 2. État de contrôle

| Dimension | État | Source | Limite |
|---|---|---|---|
| Identité / périmètre | Établi | [Fact sheet YW-000404](https://github.com/yj000018/YOS/blob/main/ontology/projects/YW-000404-LUDIVINE/PROJECT-FACT-SHEET-v0.1.md) | La fact sheet est `PARTIALLY_MAPPED`. |
| Corpus projet | Actif, représentation Scrivener→Obsidian | [README](../../README.md) ; [architecture](../architecture/OVERVIEW.md) | Le chiffre 1 417 est historique ; le décompte actuel est `À_CONFIRMER`. |
| Stream créatif sélectionné | L1 — *Fin de Le Flocon*, `BLOQUÉ_LOCALISATION_PRIMAIRE` | [Brief L1](https://github.com/yj000018/YOS/blob/main/08_LOGS/portfolio-control-program-20260901/wave-1/outputs/02-ludivine-l1-flocon-readiness-brief.md) ; [Reçu L1](L1-SOURCE-LOCALIZATION-RECEIPT-2026-10-13.md) ; [Source index](SOURCE-INDEX.md) | Candidats actifs localisés ; aucune inspection, prose ni modification avant correspondance démontrée à une source primaire E-LUD. |
| État éditorial détaillé | `À_CONFIRMER` post-juin 2026 | [Fact sheet YW-000404](https://github.com/yj000018/YOS/blob/main/ontology/projects/YW-000404-LUDIVINE/PROJECT-FACT-SHEET-v0.1.md) | Aucun pourcentage ou ordre final n’est reconduit sans delta sourcé. |
| Surface PMO | Baseline Ludivine promue par le [PR #3](https://github.com/yj000018/LUDIVINE/pull/3) | [Operations README](README.md) ; [ADR-0002](../decisions/ADR-0002-PMO-NAVIGATION-PILOT.md) | Ne promeut ni contenu créatif ni source dérivée en canon. |

## 3. Macro-blocs

| ID | Macro-bloc | État de contrôle | Faits sourcés | Prochain gate |
|---|---|---|---|---|
| `MB-01` | Cycle littéraire : EAU, TERRE, AIR, FEU, ÉTHER/LUMIÈRE | Actif ; maturité détaillée à confirmer | Cycle à cinq livres ; snapshots de juin 2026 datés | Source-indexer les deltas post-juin. |
| `MB-02` | L1 — *Fin de Le Flocon* | `PARTIAL_LOCALIZATION` des candidats actifs ; `BLOQUÉ_LOCALISATION_PRIMAIRE` | Brief L1 établi ; [reçu commit/path/hash](L1-SOURCE-LOCALIZATION-RECEIPT-2026-10-13.md) | Établir la chaîne de provenance primaire vers E-LUD-04, puis readiness et gate D1/D2/D3. |
| `MB-03` | Corpus, Scrivener et intégrité Obsidian | Actif ; volume actuel à confirmer | Extraction historique de 1 417 notes ; binder et provenance à préserver | Manifeste/tree/hash sans déduire de statut sémantique. |
| `MB-04` | Univers visuel et assets | `À_CONFIRMER` | Assets présents dans le corpus ; relation aux livres non indexée | Inventaire ciblé lié aux œuvres, sans déplacement. |
| `MB-05` | Web, publication, audience | `À_CONFIRMER` | Manifestations historiques distinguées de l’œuvre | Décision séparée avant toute publication ou contact. |
| `MB-06` | ASE / Agentic Story Engine | Candidat adjacent | Soutient potentiellement Ludivine ; non inclus par défaut | Mapper son lineage avant toute promotion de sous-projet. |

## 4. Décisions et pending items

| ID | Sujet | État | Source / gate |
|---|---|---|---|
| `D-LUD-01` | Gate L1 : finalisation de *Fin de Le Flocon* | En attente de décision d’auteur | [Brief L1](https://github.com/yj000018/YOS/blob/main/08_LOGS/portfolio-control-program-20260901/wave-1/outputs/02-ludivine-l1-flocon-readiness-brief.md) — D1/D2/D3 |
| `D-LUD-02` | Actualiser l’état par livre et l’ordre éditorial | Ouvert | Fact sheet : les données post-juin ne sont pas mappées |
| `D-LUD-03` | Réconcilier le volume de corpus | Ouvert | 1 417 historique ; 1 842 affiché à confirmer |
| `D-LUD-04` | Qualifier la surface portefeuille YOS | Ouvert | `ACTIVE-PORTFOLIO.*` est daté et apparemment généré |
| `D-LUD-05` | Définir le statut d’ASE | Ouvert | Système candidat adjacent, non contenu par défaut |

## 5. Dépendances et risques

| Type | Élément | Traitement |
|---|---|---|
| Dépendance source | Documents E-LUD-01…05 | Localiser les objets, locators, hashes et règles de rétention. |
| Dépendance source | Session ChatGPT « Projet Ludivine » (546 messages) | Segmenter en épisodes ; ne pas recopier son tag global dans le canon. |
| Dépendance de gouvernance | `docs/decisions/` | Toute promotion de synthèse, statut ou structure passe par décision explicite. |
| Risque | Confusion corpus / état réel | L’arborescence n’est jamais une preuve d’avancement ou d’acceptation créative. |
| Risque | Surcharge cognitive | Une micro-mission ne traite qu’un macro-bloc et rend un reçu sourcé. |

## 6. Navigation

- **Montant :** [YOS Active Portfolio](https://github.com/yj000018/YOS/blob/main/00_META/ACTIVE-PORTFOLIO.md) → [Fact sheet YW-000404](https://github.com/yj000018/YOS/blob/main/ontology/projects/YW-000404-LUDIVINE/PROJECT-FACT-SHEET-v0.1.md).
- **Projet :** [PROJECT](../../PROJECT.md) → [CURRENT](../status/CURRENT.md) → [Decision ledger](../decisions/DECISION-LEDGER.md).
- **Sources :** [SOURCE-INDEX](SOURCE-INDEX.md) → [Session fact sheets](SESSION-FACT-SHEETS/README.md).
- **Corpus :** [structure observée](../architecture/OVERVIEW.md) → élément ciblé dans le vault.

## 7. Prochaine étape autorisée

La prochaine micro-mission PMO est de **localiser la source primaire L1** : le [reçu de candidats actifs](L1-SOURCE-LOCALIZATION-RECEIPT-2026-10-13.md) existe ; établir maintenant la chaîne de provenance vers E-LUD-04 (objet d’origine, locator stable, hash/commit ou reçu équivalent, rétention, correspondance justifiée). Cette mission ne lit ni n’interprète la prose créative. Tant que cette correspondance primaire n’est pas consignée, aucune fiche de readiness L1 n’est autorisée.

Après validation de cette localisation, une **fiche de readiness L1** de deux pages maximum peut être créée par lecture ciblée des seules sources ainsi localisées. Sa sortie doit consigner explicitement l’une des trois conclusions du gate auteur D1/D2/D3 : `charter de rédaction possible` (D1), `clarification d’auteur requise` (D2), ou `parking explicite du stream L1` (D3).

Aucune prose, modification de note, publication, contact ou élargissement vers le stream publication n’est autorisé par ce cockpit.
