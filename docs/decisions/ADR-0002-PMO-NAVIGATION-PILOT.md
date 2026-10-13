# ADR-0002 — Navigation PMO documentaire de Ludivine

**Statut :** `accepted`  
**Date :** 2026-10-13  
**Decision owner :** Yannick  
**Sponsor approval :** Gate 2B autorisé le 2026-10-13 ; revue Codex achevée et PR #3 fusionné le 2026-10-13 ; promotion en baseline explicitement approuvée par Yannick.  
**Scope :** navigation/documentation uniquement ; aucune réécriture du corpus créatif.

## Contexte

Le dépôt `yj000018/LUDIVINE` est le corpus projet canonique `YW-000404`. Il possède des entrypoints de gouvernance, une carte documentaire, un statut et un ledger, mais la carte documentaire constate l’absence d’une surface Operations dédiée.

En parallèle, la fact sheet transverse dans `yj000018/YOS` établit l’identité de Ludivine et ses sources, mais reste `PARTIALLY_MAPPED`. Le stream L1 — *Fin de Le Flocon* — est explicitement borné à une readiness narrative et requiert un gate d’auteur avant toute prose.

## Décision retenue

Créer dans `docs/operations/` une couche PMO minimale et source-indexée :

1. `README.md` — contrat de surface et règles.
2. `PMO-COCKPIT.md` — vue projet / macro-blocs / gates.
3. `SOURCE-INDEX.md` — sources, classe, locators et états de preuve.
4. `SESSION-FACT-SHEETS/` — index et gabarit de continuité.

Mettre à jour `docs/README.md` pour relier cette surface. La structure ne crée pas de canon créatif ; elle ne remplace ni `PROJECT.md`, ni `CURRENT.md`, ni le ledger, ni la fact sheet YOS.

## Alternatives considérées

| Alternative | Décision |
|---|---|
| Créer une seconde fact sheet Ludivine | Rejetée : duplication de `YW-000404` et risque de divergence. |
| Utiliser seulement le status/ledger existants | Rejetée : aucune navigation source → macro-bloc → session n’existe. |
| Modifier directement l’arborescence du vault | Rejetée : hors périmètre, risque sur provenance et texte créatif. |
| Ajouter un cockpit dans YOS seulement | Rejetée pour la vague 1 : le corpus souverain et les opérations projet vivent dans `LUDIVINE`; l’artefact portefeuille YOS est daté/généré et doit être qualifié séparément. |

## Conséquences

- La navigation opérationnelle devient disponible sans déplacement de payload ni micro-management.
- Les claims du cockpit doivent rester sourcés ou marqués `À_CONFIRMER`.
- Le seul stream créatif actif documenté reste L1 ; aucun contenu ne peut être produit sans gate auteur.
- Une future intégration à `YOS/00_META/ACTIVE-PORTFOLIO.*` nécessite un gate distinct sur son mécanisme de génération.

## Evidence

- [Fact sheet Ludivine YW-000404](https://github.com/yj000018/YOS/blob/main/ontology/projects/YW-000404-LUDIVINE/PROJECT-FACT-SHEET-v0.1.md)
- [LUDIVINE / PROJECT](../../PROJECT.md)
- [LUDIVINE / documentation map](../README.md)
- [L1 readiness brief](https://github.com/yj000018/YOS/blob/main/08_LOGS/portfolio-control-program-20260901/wave-1/outputs/02-ludivine-l1-flocon-readiness-brief.md)

## Validation

- Liens relatifs valides.
- Aucun secret, verbatim privé ou texte créatif copié.
- Diff limité à `docs/operations/`, `docs/README.md` et cet ADR.
- Pas de déplacement, renommage, suppression ou modification du corpus.

## Rollback

Revert du seul commit/PR documentaire. Aucun reset ni réécriture de l’historique ; le corpus sous-jacent demeure inchangé.
