# Source Index — Ludivine PMO Pilot


**Statut :** premier index de navigation ; ni canon, ni dépôt de verbatims.  
**Principe :** une claim de cockpit doit pointer vers un locator précis ou rester `À_CONFIRMER`.


| ID | Famille / source | Classe | Locator vérifié | Usage permis | État / prochaine action |
|---|---|---|---|---|---|
| `SRC-PMO-01` | Fact sheet transverse Ludivine | Synthèse d’identité sourcée | [YOS / YW-000404](https://github.com/yj000018/YOS/blob/main/ontology/projects/YW-000404-LUDIVINE/PROJECT-FACT-SHEET-v0.1.md) | Identité, périmètre, macro-blocs, lacunes | `current_with_open_deltas`; recompiler après index source. |
| `SRC-PMO-02` | Gouvernance du dépôt LUDIVINE | Canon dépôt | [PROJECT](../../PROJECT.md), [AGENTS](../../AGENTS.md), [CURRENT](../status/CURRENT.md) | Autorité, contraintes, règles de validation | Relire avant toute mutation. |
| `SRC-PMO-03` | Corpus Scrivener→Obsidian | Représentation active | [README](../../README.md), [architecture](../architecture/OVERVIEW.md) | Localiser des notes pour lecture ciblée | Manifester les fichiers/versions ; ne pas inférer de statut créatif. |
| `SRC-PMO-04` | Brief L1 — *Fin de Le Flocon* | Décision opérationnelle bornée | [YOS / brief L1](https://github.com/yj000018/YOS/blob/main/08_LOGS/portfolio-control-program-20260901/wave-1/outputs/02-ludivine-l1-flocon-readiness-brief.md) | Cadrer la mission L1 et son gate auteur | Rechercher un éventuel superseding artifact avant charter de prose. |
| `SRC-PMO-05` | Status slice portefeuille | Snapshot historique | [YOS / slice LUDIVINE @ dcdbd20](https://github.com/yj000018/YOS/blob/dcdbd20ae6130932ed4fd586aac814556d1feae9/08_LOGS/portfolio-control-program-20260901/wave-1/02-ludivine-status-slice.md) | Expliquer le point de départ et les interdits initiaux | Ne pas l’employer seul comme état courant. |
| `SRC-PMO-06` | E-LUD-01 à E-LUD-05 | Primaires historiques référencés | Locators à établir depuis la fact sheet ; E-LUD-04 attesté séparément par `SRC-PMO-13` | Origine, mission, manuscrits, cycle | `MIXTE` : E-LUD-04 = `OWNER_PROVENANCE_ATTESTED` ; E-LUD-01/02/03/05 = `MANQUANT_LOCALISATION`, à traiter objet par objet selon `SRC-PMO-16`. |
| `SRC-PMO-07` | ChatGPT « Projet Ludivine », 546 messages | Verbatim préservé, à segmenter | `session_id: 69875158-8d3c-8395-9fc1-e5b4e0c61b46` (référence dans la fact sheet) | Indexer des épisodes, décisions et locators | Ne pas recopier les tags whole-session ; segmentation préalable. |
| `SRC-PMO-08` | Audit IA `_AUDIT_COMPLET.md` | Advisory / candidate | [Audit du corpus](../../_AUDIT_COMPLET.md) | Hypothèses, questions et alternatives | Ne devient pas canon sans décision séparée. |
| `SRC-PMO-09` | Portfolio actif YOS | Portefeuille daté / machine source | [YOS / ACTIVE-PORTFOLIO](https://github.com/yj000018/YOS/blob/main/00_META/ACTIVE-PORTFOLIO.md) | Navigation portefeuille et frontières | Qualifier le générateur et le cycle d’actualisation avant modification. |
| `SRC-PMO-10` | Compte de notes « 1 842, pending Mac import » | À confirmer | Observation interface GitHub au 13 octobre 2026 | Aucune décision | Réconcilier par tree/manifeste avec le chiffre historique 1 417. |
| `SRC-PMO-11` | Candidats L1 localisés, corpus actif | Représentation active candidate | [Reçu de localisation L1](L1-SOURCE-LOCALIZATION-RECEIPT-2026-10-13.md) @ `a0d0726` | Localisation et intégrité pré-gate ; aucune lecture narrative | `PARTIAL_LOCALIZATION` : reçu commit/path/SHA-256 établi ; ne correspond pas encore à E-LUD-01…05. |
| `SRC-PMO-12` | Contrôle de localisation E-LUD-04 | Reçu d'absence bornée | [Reçu E-LUD-04](E-LUD-04-LOCALIZATION-CHECK-2026-10-13.md) @ `7c72038196a507e6fe79e05f73706658aabc3432` | Contrôler les index métadonnées, préserver l'absence | `NOT_LOCALIZED_IN_CURRENT_METADATA` : E-LUD-04 reste `MANQUANT_LOCALISATION` ; aucune inférence depuis les candidats actifs. |
| `SRC-PMO-13` | Attestation de provenance E-LUD-04 | Attestation de provenance par le détenteur d’autorité | [Attestation E-LUD-04](E-LUD-04-PROVENANCE-ATTESTATION-2026-10-13.md) @ `166f595` / tree EAU `90ccc78c` | Établir la chaîne de conservation attestée ; aucun usage créatif | `OWNER_PROVENANCE_ATTESTED` : l’arbre Git EAU est l’export/conservation autorisée d’E-LUD-04 ; aucune identité binaire ni autorisation créative n’est déduite. |
| `SRC-PMO-14` | Jeu de récupération de sources natives | Récupération stockée dans `main`, non promue sémantiquement | [Reçu de promotion de stockage](NATIVE-RECOVERY-MAIN-PROMOTION-RECEIPT-2026-10-14.md) @ `main 1eaa24e` ; [snapshot pré-merge](SESSION-FACT-SHEETS/2026-10-13--NATIVE-RECOVERY--metadata-qualification.md) @ `fe36797` | Préserver et auditer chemins/métadonnées sans lecture de contenu | `RECOVERY_PAYLOAD_MERGED_TO_MAIN__NOT_SEMANTICALLY_PROMOTED` : 817 fichiers promus matériellement ; aucun mapping E-LUD, équivalence de vault ou fidélité créative n’est attesté. |
| `SRC-PMO-15` | Inventaire de métadonnées E-LUD-01/02/03/05 | Reçu d’absence bornée | [Inventaire primaire](E-LUD-PRIMARY-METADATA-INVENTORY-2026-10-14.md) @ `main 38dc150` / 12 refs inspectées | Contrôler l’absence de locator direct et préserver les conteneurs non promus | `NOT_LOCALIZED_IN_GIT_METADATA` : 0 signal par ID, date exacte ou intitulé exact ; aucun mapping n’est induit. |
| `SRC-PMO-16` | Protocole d’attestation E-LUD-01/02/03/05 | Gouvernance de preuve préparée | [Protocole v0.1](E-LUD-PROVENANCE-ATTESTATION-PROTOCOL-v0.1.md) | Recueillir des attestations atomiques sans contenu source | `PREPARED__NO_ATTESTATION_ACCEPTED` : aucun statut primaire ne change avant admission d’une attestation humaine. |
| `SRC-PMO-17` | Politique et reçu de promotion de l’autonomie PMO | Gouvernance de contrôle active | [Runbook](PMO-AUTONOMY-RUNBOOK-v0.1.md) @ [`main db99960`](https://github.com/yj000018/LUDIVINE/commit/db99960707b6bdb8180e90c2c4370547d125a9ca) ; [reçu de promotion](PMO-AUTONOMY-MAIN-PROMOTION-RECEIPT-2026-10-15.md) @ [`LUDIVINE c590a35`](https://github.com/yj000018/LUDIVINE/commit/c590a359f701f29613c752617b12a94b15ae7330) | Déclencher et borner les actions PMO 🟢 / 🟠, sans lecture de contenu | `ACTIVE__FULL_AUTONOMY_WITH_HARD_GATES` : parking, création, L1/EAU et publication restent soumis à leurs gates distincts. |

## Classes de preuve


| Classe | Sens |
|---|---|
| `Canon dépôt` | Contrat de rôle, structure et autorité du dépôt. |
| `Synthèse d’identité sourcée` | Consolidation explicite ; peut contenir des deltas ouverts. |
| `Représentation active` | Corpus disponible ; ne prouve pas, à elle seule, l’état actuel ou l’acceptation. |
| `Décision opérationnelle bornée` | Décision limitée à une mission/gate précis. |
| `Snapshot historique` | État daté, conservé pour traçabilité mais non automatiquement actuel. |
| `Primaires historiques référencés` | Sources fortes, mais non utilisables tant que le locator/hash manque. |
| `Advisory / candidate` | Analyse utile sans promotion automatique. |
| `À confirmer` | Information observée mais non réconciliée. |
| `Attestation de provenance par le détenteur d’autorité` | Déclaration explicite du détenteur d’autorité établissant une chaîne de conservation ; distincte d’une vérification indépendante ou forensique. |
| `Gouvernance de preuve préparée` | Protocole de collecte et d’admission ; n’est ni une source primaire ni une attestation effective. |


## Règles d’enrichissement


1. Ajouter une source seulement avec un locator stable, une classe et un usage permis.
2. Ne jamais importer un export privé ou un verbatim brut dans cet index.
3. En cas de contradiction, conserver les deux sources, dater chacune, puis créer un pending item plutôt que résoudre par inférence.
4. Une source ne devient pas canon par sa présence dans cet index.
