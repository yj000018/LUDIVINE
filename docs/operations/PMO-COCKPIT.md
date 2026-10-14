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
| Stream créatif sélectionné | L1 — *Fin de Le Flocon*, `PROVENANCE_ATTESTED__CREATIVE_GATE_CLOSED` | [Attestation E-LUD-04](E-LUD-04-PROVENANCE-ATTESTATION-2026-10-13.md) ; [Reçu L1](L1-SOURCE-LOCALIZATION-RECEIPT-2026-10-13.md) ; [Source index](SOURCE-INDEX.md) | Chaîne de conservation attestée par Yannick ; aucune inspection, prose, modification ou décision d’auteur sans autorisation créative distincte. |
| État éditorial détaillé | `À_CONFIRMER` post-juin 2026 | [Fact sheet YW-000404](https://github.com/yj000018/YOS/blob/main/ontology/projects/YW-000404-LUDIVINE/PROJECT-FACT-SHEET-v0.1.md) | Aucun pourcentage ou ordre final n’est reconduit sans delta sourcé. |
| Surface PMO | Baseline Ludivine promue par le [PR #3](https://github.com/yj000018/LUDIVINE/pull/3), complétée par une autonomie bornée promue par le [PR #13](https://github.com/yj000018/LUDIVINE/pull/13) | [Operations README](README.md) ; [runbook](PMO-AUTONOMY-RUNBOOK-v0.1.md) ; [reçu de promotion](PMO-AUTONOMY-MAIN-PROMOTION-RECEIPT-2026-10-15.md) | Ne promeut ni contenu créatif ni source dérivée en canon ; n’autorise aucune réactivation automatique. |

## 3. Macro-blocs

| ID | Macro-bloc | État de contrôle | Faits sourcés | Prochain gate |
|---|---|---|---|---|
| `MB-01` | Cycle littéraire : EAU, TERRE, AIR, FEU, ÉTHER/LUMIÈRE | Actif ; maturité détaillée à confirmer | Cycle à cinq livres ; snapshots de juin 2026 datés | Source-indexer les deltas post-juin. |
| `MB-02` | L1 — *Fin de Le Flocon* | `OWNER_PROVENANCE_ATTESTED` ; `CREATIVE_GATE_CLOSED` | [Attestation E-LUD-04](E-LUD-04-PROVENANCE-ATTESTATION-2026-10-13.md) ; [reçu commit/path/hash](L1-SOURCE-LOCALIZATION-RECEIPT-2026-10-13.md) | Autorisation créative distincte avant toute lecture ciblée, readiness ou gate D1/D2/D3. |
| `MB-03` | Corpus, Scrivener et intégrité Obsidian | Actif ; payload de récupération stocké dans `main`, non promu sémantiquement | Extraction historique de 1 417 notes ; [reçu de merge](NATIVE-RECOVERY-MAIN-PROMOTION-RECEIPT-2026-10-14.md) `main@1eaa24e` ; binder et provenance à préserver | Manifeste/tree/hash sans déduire de statut sémantique, mapping E-LUD ou fidélité créative. |
| `MB-04` | Univers visuel et assets | `À_CONFIRMER` | Assets présents dans le corpus ; relation aux livres non indexée | Inventaire ciblé lié aux œuvres, sans déplacement. |
| `MB-05` | Web, publication, audience | `À_CONFIRMER` | Manifestations historiques distinguées de l’œuvre | Décision séparée avant toute publication ou contact. |
| `MB-06` | ASE / Agentic Story Engine | Candidat adjacent | Soutient potentiellement Ludivine ; non inclus par défaut | Mapper son lineage avant toute promotion de sous-projet. |

## 4. Décisions et pending items

| ID | Sujet | État | Source / gate |
|---|---|---|---|
| `D-LUD-01` | Gate L1 : finalisation de *Fin de Le Flocon* | En attente d’autorisation créative puis de décision d’auteur | [Attestation E-LUD-04](E-LUD-04-PROVENANCE-ATTESTATION-2026-10-13.md) ; D1/D2/D3 non ouverts |
| `D-LUD-02` | Actualiser l’état par livre et l’ordre éditorial | Ouvert | Fact sheet : les données post-juin ne sont pas mappées |
| `D-LUD-03` | Réconcilier le volume de corpus | Ouvert | 1 417 historique ; 1 842 affiché à confirmer |
| `D-LUD-04` | Qualifier la surface portefeuille YOS | Ouvert | `ACTIVE-PORTFOLIO.*` est daté et apparemment généré |
| `D-LUD-05` | Définir le statut d’ASE | Ouvert | Système candidat adjacent, non contenu par défaut |

## 5. Dépendances et risques

| Type | Élément | Traitement |
|---|---|---|
| Dépendance source | Documents E-LUD-01…05 | E-LUD-04 : chaîne de conservation attestée ; [inventaire Git négatif](E-LUD-PRIMARY-METADATA-INVENTORY-2026-10-14.md) pour E-LUD-01/02/03/05 ; appliquer le [protocole atomique](E-LUD-PROVENANCE-ATTESTATION-PROTOCOL-v0.1.md) pour obtenir objets, locators, hashes, rétention ou attestation explicite. |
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

La chaîne de conservation de `E-LUD-04` est désormais [attestée par le détenteur d’autorité](E-LUD-04-PROVENANCE-ATTESTATION-2026-10-13.md). La prochaine étape L1 n’est **pas automatique** : elle requiert une autorisation créative explicite et distincte avant toute lecture ciblée du corpus EAU.

Après cette autorisation seulement, une **fiche de readiness L1** de deux pages maximum peut être créée par lecture ciblée des seules sources attestées. Sa sortie doit consigner explicitement l’une des trois conclusions du gate auteur D1/D2/D3 : `charter de rédaction possible` (D1), `clarification d’auteur requise` (D2), ou `parking explicite du stream L1` (D3).

En l’absence de cette autorisation, aucune prose, modification de note, publication, contact ou élargissement vers le stream publication n’est autorisé par ce cockpit.

## 8. Parking opérationnel

**État :** `PARKED__NO_AUTOMATIC_REACTIVATION`. Le socle Git / provenance est cohérent à `main@476895e8`; aucun flux ne reprend automatiquement.

- **Fiche de reprise :** [Parking Ludivine — provenance atomique et gates créatifs](PARKED-LUDIVINE-PROVENANCE-AND-CREATIVE-GATES-2026-10-14.md).
- **Réactivation admissible :** attestation atomique d’un `E-LUD-*`, autorisation créative explicite L1/EAU, décision de segmentation ChatGPT ou audit strict de métadonnées.
- **Interdits maintenus :** lecture de payload, OCR, mapping sémantique, prose, D1/D2/D3 et mutation de vault sans gate distinct.
