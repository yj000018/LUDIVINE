# Session Fact Sheets — Ludivine


Ce dossier relie une session ou une mission bornée à ses sources, décisions et suites. Il n’archive ni prose créative, ni export brut, ni conversation entière.


## Statut des fiches


Une fiche de localisation L1 est admise. Elle établit des locators et empreintes seulement ; elle ne lève ni le gate de source primaire ni le gate auteur.


| Entrée | Statut | Condition / frontière |
|---|---|---|
| [Fiche L1 — localisation des sources](2026-10-13--L1--source-localization.md) | `ADMISE — PARTIAL_LOCALIZATION` | Révision, chemins et SHA-256 consignés ; aucune prose ni décision d’auteur. |
| [Fiche E-LUD-04 — contrôle de métadonnées](2026-10-13--E-LUD-04--metadata-localization-check.md) | `ADMISE — NOT_LOCALIZED_IN_CURRENT_METADATA` | Index de chemins et de structure contrôlés ; aucune prose, aucune assimilation aux sources primaires historiques. |
| [Fiche E-LUD-04 — attestation de provenance](2026-10-13--E-LUD-04--owner-provenance-attestation.md) | `ADMISE — OWNER_PROVENANCE_ATTESTED` | Chaîne de conservation attestée par Yannick ; distincte d’une identité binaire ou vérification indépendante ; aucun gate créatif ouvert. |
| [Fiche récupération native — qualification de métadonnées](2026-10-13--NATIVE-RECOVERY--metadata-qualification.md) | `SNAPSHOT — PRE_MAIN_PROMOTION` | État au 2026-10-13, avant la fusion de stockage ; aucune lecture de contenu, aucun mapping E-LUD, aucun gate créatif ouvert. |
| [Fiche récupération native — réconciliation de promotion de stockage](2026-10-14--NATIVE-RECOVERY--main-storage-promotion-reconciliation.md) | `ADMISE — RECOVERY_PAYLOAD_MERGED_TO_MAIN__NOT_SEMANTICALLY_PROMOTED` | 817 artefacts stockés dans `main` par décision explicite ; aucune lecture de contenu, aucun mapping E-LUD, aucune promotion sémantique ou créative. |
| [Fiche E-LUD-01/02/03/05 — inventaire de métadonnées](2026-10-14--E-LUD-PRIMARY--metadata-inventory.md) | `ADMISE — NOT_LOCALIZED_IN_GIT_METADATA` | Aucun locator par ID, date ou intitulé exact ; conteneurs observés non promus ; aucune lecture de contenu. |
| [Fiche E-LUD-01/02/03/05 — protocole d’attestation](2026-10-14--E-LUD-PRIMARY--provenance-attestation-protocol.md) | `PRÉPARÉE — NO_ATTESTATION_ACCEPTED` | Formulaire atomique et tests d’admission ; aucun objet n’est localisé par le protocole seul. |
| Session ChatGPT « Projet Ludivine » (546 messages) | `À_SEGMENTER` | Découpage en épisodes avec locators, sans reprise des tags globaux. |
| Micro-mission L1 — readiness *Fin de Le Flocon* | `PROVENANCE_ATTESTED__CREATIVE_GATE_CLOSED` | E-LUD-04 est relié à la conservation Git EAU par attestation d’autorité ; une autorisation créative distincte reste requise avant toute lecture ciblée ou décision d’auteur. |


## Règles de nommage


```text
YYYY-MM-DD--<source-ou-mission>--<slug>.md
```


Exemple : `2026-10-13--L1--fin-de-le-flocon-readiness.md`.


## Admission


Une fiche est créée seulement si elle contient :


1. une finalité bornée ;
2. des sources ou locators exacts ;
3. les faits distincts des hypothèses ;
4. les décisions et pending items ;
5. une prochaine action ou un gate humain.


Utiliser [_TEMPLATE.md](_TEMPLATE.md). Une fiche ne confère aucune autorité canonique à une session.
