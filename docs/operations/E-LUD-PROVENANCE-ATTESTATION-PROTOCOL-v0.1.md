# Protocole minimal d’attestation de provenance — E-LUD-01 / 02 / 03 / 05

**Statut :** `PREPARED__NO_ATTESTATION_ACCEPTED`
**Version :** `v0.1`
**Date :** 2026-10-14
**Finalité :** recueillir une preuve de provenance **objet par objet** sans ouvrir, copier, comparer ni interpréter un contenu source ou créatif.

> Ce protocole est une surface de gouvernance. Il ne constitue pas une attestation, ne localise aucun objet par lui-même et n’autorise aucun gate créatif.

## 1. Objets couverts

| ID | Objet historique à relier | État au départ | Attestation requise |
|---|---|---|---|
| `E-LUD-01` | Document de naissance — 2012-03-11 | `MANQUANT_LOCALISATION` | Formulaire individuel E-LUD-01 |
| `E-LUD-02` | Premier récit de mission — 2012-06-21 | `MANQUANT_LOCALISATION` | Formulaire individuel E-LUD-02 |
| `E-LUD-03` | Formulaire *Crystal d’Étoile* — 2014-08-06 | `MANQUANT_LOCALISATION` | Formulaire individuel E-LUD-03 |
| `E-LUD-05` | Vue d’ensemble / ledger 2026 du cycle à cinq livres et labels d’interface ultérieurs | `MANQUANT_LOCALISATION` | Formulaire individuel E-LUD-05 |

**Règle d’atomicité :** une attestation ne couvre qu’un ID E-LUD. Une réponse globale du type « tout le vault correspond » est refusée comme preuve de provenance primaire.

## 2. Données admissibles — aucune prose requise

| Champ requis | Format / exemple de structure | Rôle |
|---|---|---|
| ID E-LUD | `E-LUD-0X` | Cible atomique. |
| Objet affirmé | Titre et/ou date déjà connus ; aucune citation de contenu | Identité déclarée. |
| Type de relation | `objet original` / `export autorisé` / `conservation autorisée` / `représentation dérivée` | Nature exacte du lien attesté. |
| Locator stable | URI, chemin, commit/path, identifiant d’archive, reçu de stockage ou ID de document — sans contenu | Localisation reproductible. |
| Métadonnée de contrôle | hash, taille, date de fichier, identifiant d’archive ou reçu équivalent — si disponible | Renforce le lien, sans inspection du contenu. |
| Règle de rétention | lieu de conservation, contrôle d’accès ou politique applicable | Continuité de conservation. |
| Attestant et date | détenteur d’autorité + date | Responsabilité explicite. |
| Limite connue | ce que l’attestation ne prouve pas | Empêche la surinterprétation. |

## 3. Formulaire minimal à compléter

Copier **une fois par objet**, sans joindre ni coller de contenu :

```text
ID E-LUD : E-LUD-0X

J’atteste que [locator stable] est :
[ ] l’objet original
[ ] un export autorisé
[ ] la conservation autorisée de l’objet historique
[ ] une représentation dérivée (ne suffit pas à elle seule)

de l’objet : [titre/date d’identité déjà connue].

Métadonnée disponible (optionnelle mais recommandée) : [hash / taille / date / reçu d’archive / aucune].
Rétention / contrôle : [où et sous quelle autorité l’objet est conservé].

Limite : cette attestation [ne prétend pas / prétend seulement] à une identité binaire ou textuelle avec [préciser si applicable].

Attestant : [nom / rôle].
Date : [YYYY-MM-DD].
```

## 4. Échelle de preuve et effets permis

| Niveau | Entrées reçues | État documentaire permis | Ce que cela ne permet toujours pas |
|---|---|---|---|
| `P0` | Aucun locator ni attestation | `MANQUANT_LOCALISATION` | Toute assimilation à un conteneur existant. |
| `P1` | Attestation du détenteur d’autorité + locator stable | `OWNER_PROVENANCE_ATTESTED` | Identité binaire/textuelle indépendante ; lecture de contenu ; gate créatif. |
| `P2` | `P1` + hash, reçu d’archive ou métadonnée vérifiable | `OWNER_PROVENANCE_ATTESTED_WITH_METADATA` | Comparaison sémantique, reconstitution ou décision créative. |
| `P3` | Preuve indépendante / hash primaire correspondant, si disponible | `PRIMARY_OBJECT_LOCATED` | Toute autorisation créative non formulée séparément. |

> Le protocole n’autorise pas de déduire un niveau supérieur. L’absence d’un hash est une limite, pas une invitation à lire le contenu.

## 5. Tests d’admission

Une attestation est admise uniquement si tous les contrôles suivants passent :

1. **Atomicité :** un seul ID E-LUD.
2. **Identité :** titre/date cohérents avec la fact sheet, sans réécriture de l’identité source.
3. **Locator :** stable et non ambigu ; aucun lien vers une simple thématique ou un dossier générique.
4. **Relation :** nature explicitement choisie ; un export ou une représentation ne devient jamais « original » par défaut.
5. **Limite :** la force de preuve restante est écrite noir sur blanc.
6. **Frontière créative :** le reçu déclare explicitement « aucune lecture, prose, D1/D2/D3 ou modification du vault autorisée ».
7. **Pas de payload :** aucune prose, image, PDF, RTF, cache, archive ou verbatim n’est ajouté à Git pour prouver l’attestation.

En cas d’échec d’un contrôle, le statut reste `MANQUANT_LOCALISATION` et l’attestation est retournée pour précision ; aucun candidat n’est promu par inférence.

## 6. Sortie documentaire après une attestation admise

Pour chaque formulaire admis :

```text
attestation humaine
  → reçu opérationnel E-LUD-0X
  → Session Fact Sheet E-LUD-0X
  → mise à jour ciblée de SOURCE-INDEX et PMO-COCKPIT
  → PR dédiée, auditée, puis gate de fusion séparé
```

- Un reçu ne modifie que le statut de l’ID concerné.
- Une attestation ne rend pas les autres E-LUD localisés.
- Toute publication suit le protocole existant : lot local audité → validation explicite → branche / PR → validation explicite de fusion.

## 7. Limites permanentes

- Le présent protocole ne rouvre pas `MB-02 / L1` ni le gate créatif.
- Il ne remplace pas l’autorisation créative explicite requise avant toute lecture ciblée, D1/D2/D3, prose ou modification de vault.
- Il ne transforme pas une représentation active, une archive de récupération, une note 2026 ou un dossier thématique en primaire historique.

## 8. Références

| Référence | Usage |
|---|---|
| [Source index](SOURCE-INDEX.md) | Statuts et locators de preuve. |
| [Inventaire E-LUD restant](E-LUD-PRIMARY-METADATA-INVENTORY-2026-10-14.md) | Résultat négatif reproduit pour E-LUD-01/02/03/05. |
| [Attestation E-LUD-04](E-LUD-04-PROVENANCE-ATTESTATION-2026-10-13.md) | Précédent : attestation de conservation autorisée, avec limites explicites. |
| [PMO cockpit](PMO-COCKPIT.md) | Gates de gouvernance et frontières créatives. |
