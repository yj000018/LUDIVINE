# [PARQUÉ] Ludivine — provenance atomique et gates créatifs

**Date de parking :** 2026-10-14
**Contexte d’origine :** consolidation Git-first du pilote Ludivine ; PR #2, #9 et #10 fusionnées.
**Priorité :** Moyenne — réactivation seulement sur signal explicite.
**État de reprise :** `PARKED__NO_AUTOMATIC_REACTIVATION`.

> Le socle documentaire est cohérent. Aucune réactivation automatique n’est autorisée : ni exploration du corpus, ni lecture de payload, ni reprise créative.

## 1. Acquis tactiques validés

| Domaine | État canonique |
|---|---|
| Gouvernance Git | `main@476895e8b9fbf66fc1f0bc17d8fd60186b2a5dc7` ; aucune PR ouverte. |
| E-LUD-04 | `OWNER_PROVENANCE_ATTESTED` — conservation Git EAU reliée par attestation d’autorité, sans identité binaire ou gate créatif implicite. |
| E-LUD-01 / 02 / 03 / 05 | `NOT_LOCALIZED_IN_GIT_METADATA` — aucun locator direct par ID, date exacte ou intitulé exact. |
| Récupération native | `RECOVERY_PAYLOAD_MERGED_TO_MAIN__NOT_SEMANTICALLY_PROMOTED` — 817 artefacts stockés dans `main`, non lus, non mappés et non validés créativement. |
| Protocole de provenance | [Protocole d’attestation v0.1](E-LUD-PROVENANCE-ATTESTATION-PROTOCOL-v0.1.md) publié ; une attestation est atomique et ne vaut que pour un ID. |
| Flux créatif L1 / *Le Flocon* | `CREATIVE_GATE_CLOSED` — aucune lecture, D1/D2/D3, prose ou modification de vault. |

## 2. Architecture universelle extraite

```text
Objet historique déclaré
  → locator / attestation atomique
  → reçu de provenance et Session Fact Sheet
  → statut documentaire explicite
  → autorisation créative distincte, si et seulement si nécessaire

Stockage Git ≠ provenance primaire ≠ équivalence sémantique ≠ autorisation créative
```

### Règles invariantes

1. **Preuve avant synthèse** : aucun mapping n’est déduit d’un dossier, d’un titre, d’un hash de conteneur ou d’une proximité thématique.
2. **Atomicité** : une attestation, un ID E-LUD, un reçu et une décision de statut.
3. **Conservation ≠ lecture** : le payload peut être stocké dans `main` sans être inspecté.
4. **Provenance ≠ création** : même une provenance attestée ne débloque pas automatiquement un usage créatif.
5. **Snapshots immuables** : les constats datés restent intacts ; les changements d’état passent par un nouveau reçu de réconciliation.

## 3. Fiche technique de reprise

| Élément | Référence |
|---|---|
| Reçu de promotion de stockage | [NATIVE-RECOVERY-MAIN-PROMOTION-RECEIPT-2026-10-14.md](NATIVE-RECOVERY-MAIN-PROMOTION-RECEIPT-2026-10-14.md) |
| Cockpit de gouvernance | [PMO-COCKPIT.md](PMO-COCKPIT.md) |
| Index de sources | [SOURCE-INDEX.md](SOURCE-INDEX.md) |
| Protocole d’attestation | [E-LUD-PROVENANCE-ATTESTATION-PROTOCOL-v0.1.md](E-LUD-PROVENANCE-ATTESTATION-PROTOCOL-v0.1.md) |
| Fiche de réconciliation de stockage | [Session Fact Sheet](SESSION-FACT-SHEETS/2026-10-14--NATIVE-RECOVERY--main-storage-promotion-reconciliation.md) |

## 4. Impasses et confusions à éviter

- Ne pas lire, OCRiser, comparer, exporter ou interpréter le contenu de `_recovery/` à partir de son seul stockage dans `main`.
- Ne pas assimiler le payload de récupération au vault actif, à un objet historique E-LUD ou à une version créative acceptée.
- Ne pas rouvrir *Le Flocon* par l’existence de sources ou par la réussite du nettoyage Git.
- Ne pas modifier les snapshots de qualification antérieurs : créer un reçu courant qui les référence.
- Ne pas traiter la mémoire ou les titres de session comme preuve primaire.

## 5. Déclencheurs de réactivation

| Déclencheur reçu | Flux autorisé | Limite immédiate |
|---|---|---|
| Attestation atomique pour `E-LUD-01`, `02`, `03` ou `05` | Reçu de provenance PMO pour cet ID seulement | Pas de lecture du contenu, pas de mapping d’un autre ID. |
| Autorisation créative explicite de Yannick pour L1 / EAU | Lecture ciblée des seules sources attestées ; fiche de readiness | Toujours pas de prose avant gate D1/D2/D3. |
| Décision de segmenter la session ChatGPT « Projet Ludivine » | Segmentation en épisodes sourcés | Ne pas recopier le tag de session comme état canonique. |
| Demande d’audit de métadonnées du payload | Hashes, chemins, manifests, cardinalités | Pas d’OCR, de lecture ni d’analyse sémantique. |

## 6. Roadmap de réactivation

- [ ] **Étape 1 — User :** fournir un trigger explicite parmi le tableau ci-dessus.
- [ ] **Étape 2 — Manus :** reprendre uniquement le sous-flux concerné, créer un reçu local audité puis le publier/fusionner selon l’autorisation déjà donnée pour les PR.
- [ ] **Étape 3 — User :** autoriser séparément toute nouvelle frontière matérielle : lecture de contenu, mapping sémantique ou création.

> Parking réussi : le système est prêt à reprendre sans reconstruire le contexte ni contourner les gates.
