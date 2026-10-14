---
title: "PMO Autonomy Runbook — Ludivine"
tags: [type/meta, project/ludivine, element/universel, status/active, theme/creation, lang/fr, maturity/3]
type: meta
element: UNIVERSEL
status: active
maturity: 3
related: ["PMO-COCKPIT", "SOURCE-INDEX", "PARKED-LUDIVINE-PROVENANCE-AND-CREATIVE-GATES-2026-10-14"]
updated: 2026-10-15
---

# PMO Autonomy Runbook — Ludivine

> **Mode :** `FULL_AUTONOMY_WITH_HARD_GATES`  
> **Objet :** faire avancer durablement le système PMO, la provenance et l’intégrité documentaire sans exécuter d’acte créatif implicite.  
> **État de départ contrôlé :** `LUDIVINE/main@8d8c791136a6adb71f6e274fe140fd387eb6653b` ; le dernier état PMO est parqué, sans réactivation automatique.

## 1. Contrat d’autonomie

L’autonomie couvre les actions **réversibles, non créatives, metadata-only et traçables**. Elle comprend :

- lecture de la documentation de gouvernance et des métadonnées Git ;
- contrôles de cohérence, de liens, de frontmatter et de dérive documentaire ;
- qualification des écarts sans les masquer ;
- création de reçus, fact sheets, index et PR documentaires bornés ;
- fusion de corrections purement documentaires après contrôles automatiques de périmètre, si aucun gate rouge n’est touché ;
- mise à jour des pointeurs inter-tâches avec commit, PR ou reçu cité.

L’autonomie **n’inclut jamais** l’ouverture de prose, la lecture de payload, l’OCR, la comparaison de contenu, le mapping sémantique, la réécriture de note, une décision D1/D2/D3, une publication ou une action externe.

## 2. Invariants non négociables

| Invariant | Règle de contrôle | Réponse autonome si écart |
|---|---|---|
| Provenance | Aucun objet ne change de niveau de preuve par inférence. | Créer un reçu d’écart ; conserver le statut précédent. |
| Création | Aucune conservation ou attestation ne vaut autorisation créative. | Stopper le lane créatif ; demander uniquement l’autorisation distincte. |
| Contenu | Aucun payload/prose/asset n’est lu, copié, OCRisé ou comparé. | Stopper et qualifier l’action comme hors périmètre. |
| Git | Toute mutation est branchée, diffable, contrôlée et réversible. | Ouvrir une PR ou abandonner le staging. |
| Documentation | Un claim actif a un locator précis ou porte `À_CONFIRMER`. | Corriger le claim, pas la source. |
| Navigation | Les liens relatifs et relations Obsidian restent résolubles. | Corriger uniquement les pointeurs cassés. |
| Sécurité | Aucun secret, cookie, token ou export privé brut dans Git. | Rejeter le matériau et produire un reçu sans secret. |

## 3. Feux opérationnels

| Zone | Exemples | Autonomie | Validation |
|---|---|---:|---|
| 🟢 Verte — exécution directe | lien cassé, frontmatter, index, received status, hash/commit/path, reçu de contrôle, note de continuité | Oui | Diff limité + liens + YAML + portée |
| 🟠 Orange — préparation seulement | attestation E-LUD fournie, décision de segmenter ChatGPT, audit de métadonnées demandé | Oui, jusqu’au reçu et à la PR | Validation de complétude ; aucun contenu lu |
| 🔴 Rouge — gate humain explicite | prose/payload, OCR, comparaison, mapping sémantique, readiness L1, D1/D2/D3, écriture de vault, publication | Non | Autorisation précise avant tout traitement |

## 4. Boucle d’exécution autonome

### Étape A — Préflight systématique

1. Lire `PROJECT.md`, `AGENTS.md`, `docs/README.md`, `docs/status/CURRENT.md`, le cockpit et le reçu/attestation concerné.
2. Identifier le commit `main` actuel et la dernière décision applicable.
3. Définir le périmètre en une phrase ; classer l’intervention 🟢 / 🟠 / 🔴.
4. Si le périmètre touche un interdit, arrêter avant lecture de contenu.

### Étape B — Traitement 🟢 ou 🟠

1. Travailler dans une branche dédiée au delta exact.
2. Écrire un seul reçu atomique : objet, état avant/après, preuves, limites, contrôles et prochaine action.
3. Mettre à jour seulement les index nécessaires : `SOURCE-INDEX`, `SESSION-FACT-SHEETS` et/ou cockpit, sans réécrire les snapshots datés.
4. Vérifier : YAML, liens relatifs/Obsidian, absence de secret, absence de payload, `git diff --check`, portée de fichiers.
5. Ouvrir une PR. Même pour un delta strictement 🟢, conserver le gate de validation et de fusion exigé par la politique de publication applicable ; le présent runbook ne peut pas créer cette autorité.

### Étape C — Sortie

1. Écrire un reçu de publication : PR, commit de merge, contrôles et limites.
2. Réconcilier `CURRENT` et le cockpit uniquement si l’état de contrôle réel a changé.
3. Proposer le delta inter-tâches avec son locator Git ; publier vers un projet externe seulement si son locator et son autorisation sont établis séparément.
4. Revenir à `PARKED__NO_AUTOMATIC_REACTIVATION` si aucun nouveau trigger n’est en cours.

## 5. Triggers admissibles et réactions bornées

| Trigger reçu | Réaction autonome autorisée | Frontière durable |
|---|---|---|
| Attestation atomique pour `E-LUD-01`, `02`, `03` ou `05` | Vérifier atomicité, locator, type de relation, rétention, attestant, date et limite ; publier reçu + fiche + index + PR. | Ne pas ouvrir, lire ou comparer l’objet. |
| Autorisation créative explicitement limitée à L1/EAU | Préparer le préflight de lecture et rappeler le périmètre approuvé. | Aucune lecture avant l’autorisation effectivement reçue ; readiness max. deux pages. |
| Décision de segmenter la session ChatGPT historique | Créer un plan de segmentation de provenance sans accéder au verbatim. Toute mesure d’épisode, dérivation de locator ou table issue du contenu requiert une autorisation de lecture distincte. | Ne pas recopier ni canoniser le verbatim entier. |
| Demande d’audit strict de métadonnées | Auditer noms, chemins, tailles, dates, hashes, trees, commits et manifests. | Pas d’OCR, pas de contenu, pas de déduction sémantique. |
| Dérive de documentation détectée | Produire un reçu de dérive, corriger les pointeurs strictement nécessaires et faire une PR 🟢. | Ne pas modifier le corpus ni les conclusions factuelles. |

## 6. Backlog autonome ordonné

### Vague 1 — maintenant : fondations et observabilité

- [x] Réconcilier le PMO avec les promotions #2, #6, #10, #11 et #12, sans modifier leurs limites.
- [x] Établir ce runbook et le contrôle de préflight associé.
- [ ] Créer un reçu de cohérence pour l’état `main@8d8c791`, comprenant le périmètre de la PR #12 et l’absence de changement de gate créatif.
- [ ] Vérifier les liens et frontmatters de la couche `docs/operations/` ; corriger exclusivement les erreurs mécaniques prouvées.

### Vague 2 — à l’arrivée d’un trigger 🟠

- [ ] Admettre et transformer une attestation E-LUD atomique en preuve documentaire.
- [ ] Préparer une segmentation de la session ChatGPT sans lecture/migration du corpus brut.
- [ ] Réaliser un audit de métadonnées ciblé sur un macro-bloc unique.

### Vague 3 — seulement après gate 🔴

- [ ] Lecture L1/EAU strictement autorisée.
- [ ] Fiche de readiness L1, deux pages maximum.
- [ ] Décision d’auteur D1/D2/D3.

## 7. Cadence et économie de contrôle

- **Pas de polling et pas de réactivation planifiée.** Le parking est un état explicite, non une file de tâches latente.
- Les contrôles sont déclenchés par une mutation Git, un trigger autorisé ou une demande de pilotage.
- Un contrôle ne réexécute que le delta depuis le dernier reçu ; aucune relecture massive du corpus.
- Toute anomalie qui ne peut pas être qualifiée par métadonnées est classée `HUMAN_GATE`, jamais contournée.

## 8. Critères de succès du long-run

Le dispositif est considéré robuste lorsque :

1. chaque mutation PMO est reliée à un commit, une PR et un reçu ;
2. aucun état créatif n’est produit sans autorisation distincte ;
3. les nouvelles attestations E-LUD restent atomiques et leur limite est visible ;
4. aucun check mécanique ne nécessite de relire le corpus ;
5. le prochain opérateur peut reprendre depuis le cockpit, l’index et le dernier reçu sans reconstruire l’historique.

## 9. Références

- [Cockpit PMO](PMO-COCKPIT.md)
- [Index de sources](SOURCE-INDEX.md)
- [Parking des gates](PARKED-LUDIVINE-PROVENANCE-AND-CREATIVE-GATES-2026-10-14.md)
- [Protocole d’attestation E-LUD](E-LUD-PROVENANCE-ATTESTATION-PROTOCOL-v0.1.md)
- [État courant](../status/CURRENT.md)
- [Contrat dépôt](../../AGENTS.md)
