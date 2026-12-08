# ADR-0003 — Canon de l'œuvre géré avec le Writer Studio

**Statut :** `proposed` (devient `accepted` à la fusion de la pull request par Yannick)
**Date :** 2026-12-08
**Decision owner :** Yannick
**Scope :** création d'un dossier `canon/` ; aucune réécriture du corpus créatif, aucune ouverture du gate créatif L1/EAU.

## Contexte

La carte documentaire constate qu'aucun canon de projet accepté n'existe et qu'une synthèse proposée exige une décision d'acceptation explicite. Yannick conçoit l'œuvre de manière top-down avec le [Writer Studio](https://github.com/yj000018/writer-studio) (spec v3) et a décidé, le 2026-12-08, que les nœuds de l'œuvre vivent dans ce dépôt et les comptes rendus de test dans `writer-studio` (« les 2 serait le mieux », 03:16 ; stockage Markdown + frontmatter dans Git accepté, « Q3 ok », 03:20).

## Décision

1. Créer `canon/`, un fichier Markdown par nœud, frontmatter compatible avec `_YAML_SCHEMA.md` plus des champs `ws_*` du studio.
2. Est canon un nœud `ws_status: validated` dont la source cite les mots de Yannick ; un nœud `proposed` ne l'est pas.
3. Premiers nœuds : L0 Vision (L0-01 à L0-03 validés le 2026-12-08 à 03:24 ; L0-04 et L0-05 validés à 03:30).

## Conséquences

- La carte documentaire pointe désormais vers `canon/`.
- Le gate créatif L1/EAU reste fermé : le canon L0 ne lit ni ne modifie la prose du vault.
- Toute évolution structurelle du canon passe par une nouvelle ADR.
