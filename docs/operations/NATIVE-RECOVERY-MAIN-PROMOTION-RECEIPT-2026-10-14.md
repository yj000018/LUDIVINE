# Reçu de promotion de stockage — récupération native vers `main`

**Statut courant :** `RECOVERY_PAYLOAD_MERGED_TO_MAIN__NOT_SEMANTICALLY_PROMOTED`
**Date :** 2026-10-14
**Déclencheur d’autorité :** autorisation explicite de Yannick de fusionner intégralement la PR #2 vers `main`.
**Portée :** métadonnées Git, inventaire de diff, commit de merge et existence d’objets ; aucun payload n’a été lu, copié, OCRisé, comparé ou interprété pour ce reçu.

> **Distinction canonique :** la PR #2 promeut la **conservation Git dans `main`**. Elle ne promeut ni une équivalence sémantique, ni un statut créatif, ni un mapping `E-LUD-*`, ni une certification de fidélité des contenus récupérés.

## 1. Événement de promotion

| Élément | Valeur vérifiée |
|---|---|
| Pull request | [#2 — Corriger la validation de migration sans modifier les originaux](https://github.com/yj000018/LUDIVINE/pull/2) |
| Méthode | Squash merge autorisé explicitement |
| Commit de merge `main` | `1eaa24e4fcf7005574e077b513101e1800077d00` |
| Branche conservée | `fix/migration-validation-2026-10-12@be5f3a6f8a84d05993eb915c72f9438c7e9818c5` |
| Intégrité Git | `git fsck --connectivity-only origin/main` exécuté après fetch ; objets joignables. |

## 2. Périmètre promu — noms et métadonnées seulement

| Mesure | Valeur |
|---|---:|
| Fichiers du diff de merge | 817 |
| Ajouts déclarés par GitHub | 148 892 |
| Suppressions déclarées par GitHub | 9 |
| Chemins sous `_recovery/` | 767 |
| Chemins hors `_recovery/` | 50 |
| Mode Git | 816 ajouts, 1 modification |
| Archive native | `_recovery/native-source-2026-10-13.zip` — 60 611 248 octets |

Les objets de contrôle suivants existent désormais sous `main` :

```text
_recovery/native-source-2026-10-13.zip
_recovery/native-references/MANIFEST.json
_recovery/native-embedded/MANIFEST.json
_recovery/collisions/MANIFEST.json
```

## 3. Effets de statut

| Dimension | Avant la PR #2 | Après la PR #2 |
|---|---|---|
| Emplacement Git de la récupération | Branche de conservation hors de `main` | Payload conservé dans `main` |
| Conservation matérielle | `RECOVERY_REFERENCE_LOCATED__NOT_PROMOTED` | `RECOVERY_PAYLOAD_MERGED_TO_MAIN` |
| Lecture / OCR / copie du contenu | Interdits | **Toujours interdits** sans gate distinct |
| Mapping vers `E-LUD-01…05` | Non établi | **Toujours non établi** |
| Équivalence avec le vault actif | Non établie | **Toujours non établie** |
| Certification de fidélité riche / capital créatif | `false` dans le manifeste historique | **Aucune certification nouvelle** |
| Gate créatif L1 / MB-02 | Fermé | **Reste fermé** |

## 4. Faits préservés et limites

- Les assertions `rich_fidelity_certified=false` et `creative_capital_completeness_certified=false`, enregistrées dans le manifeste historique, restent des limites actives ; la fusion ne les annule pas.
- Les cardinalités `219 inputs`, `192 views`, `677 artifacts` décrites par le manifest d’origine restent des **métadonnées historiques déclarées**, non une certification ajoutée par ce reçu.
- La fusion ne constitue pas une attestation de provenance pour un quelconque objet `E-LUD-*`.
- La promotion de stockage est distincte de toute autorisation de consulter les fichiers maintenant stockés dans `main`.

## 5. Suites autorisées

1. Préserver et auditer les métadonnées / chemins / hashes de la récupération désormais sous `main`.
2. Appliquer le [protocole d’attestation E-LUD](E-LUD-PROVENANCE-ATTESTATION-PROTOCOL-v0.1.md) pour établir un lien objet par objet, seulement si Yannick l’atteste.
3. Exiger une autorisation humaine séparée avant toute lecture ciblée, comparaison, OCR, analyse de fidélité ou usage créatif.

> Ce reçu remplace uniquement l’affirmation opérationnelle « récupération hors de `main` / non promue ». Il ne remplace aucune autre limite de preuve ou de création.
