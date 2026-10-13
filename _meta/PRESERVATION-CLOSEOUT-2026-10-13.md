# Clôture technique de la préservation — 13 octobre 2026

Entrée de reprise : [RESUME.md](RESUME.md).
Reçu mesuré : [CLOSEOUT-2026-10-13.json](CLOSEOUT-2026-10-13.json).

## Préservé, récupéré et prouvé

**Snapshot Git : 1 952 fichiers conformes** à leurs tailles et SHA-256 aux
chemins enregistrés. Les œuvres, configurations Obsidian, manifeste historique
et rapports précédents restent inchangés. Ce résultat couvre ce snapshot,
pas l'exhaustivité de toutes les sources créatives.

**Sources indépendantes du snapshot : 92 comparaisons réussies**, revalidées
pendant cette reprise : 82 fichiers de la sélection Apple au commit privé
`f83a170c4f69617ac31de14050c8e2c3fb93b35e` et dix médias du paquet natif 2026
lisible sur le Mac. Aucun fichier différent n'a été constaté dans ces
comparaisons. Cela ne valide pas sémantiquement la transcription audio.

**Conservation du paquet source courant : 1 088 fichiers / 94 001 058 octets.**
Une [archive nouvelle](../_recovery/native-source-2026-10-13.zip) de 60 611 248
octets conserve le Binder connu, `Files/Data`, les styles et le cache de
recherche. Chaque entrée a été comparée aux octets source ; l'inventaire
et l'empreinte de l'archive sont dans [le reçu](NATIVE-ARCHIVE-2026-10-13.json).
Les paramètres d'application, QuickLook, les autres projets et une acquisition
historique globale sont exclus. Cette archive est une capture de conservation
créée maintenant, **pas l'archive de l'extraction historique retrouvée**.

**Collisions résolues dans la couche additive : quatre UUID, huit variantes
lisibles 2019/2026.** Les 11 copies de fichiers source et leurs 11 projections
lisibles sont contrôlées contre les originaux et leur dérivation. Chaque UUID
a son adresse propre, indépendante de la casse du titre. Les deux Markdown
partagés d'origine restent à leurs chemins et avec leurs octets initiaux.
Les variantes sont accessibles dans [INDEX.md](../_recovery/collisions/INDEX.md),
avec [manifeste](../_recovery/collisions/MANIFEST.json). Aucun contenu « gagnant »
n'est choisi et aucun original n'est écrasé.

## Comparaison de texte indépendante

Le Binder courant conserve l'empreinte
`1690c4bed51dfd4f49305063ed93c2cc3a921994b106bd3799644667171b5a70`.
Les 1 417 UUID de l'index correspondent à 1 415 chemins existants ; les
collisions de ces chemins sont maintenant adressées séparément dans la
couche récupérée. Les deux conteneurs principaux et les dossiers sans corps
ne deviennent pas des « textes perdus » par absence de fichier de données.

Sur les 1 417 nœuds indexés, **899 ont des composants textuels disponibles**
et 518 sont des nœuds sans composant textuel observé. Les 1 066 composants
RTF/TXT ont été lus ; les RTF ont été rendus en UTF-8 par macOS `textutil`
via stdin/stdout, sans écriture sur les sources ni lancement de Scrivener.
La recherche dans les Markdown retire leur frontmatter, applique seulement
Unicode NFC et une normalisation des espaces, puis cherche le texte source :

| Résultat des composants | Nombre |
|---|---:|
| Présent sous forme de sous-chaîne normalisée | 855 |
| Non retrouvé sous cette forme | 169 |
| Vide | 21 |
| Trop court pour une attribution fiable | 21 |

Les 169 comparaisons négatives concernent 166 nœuds : 122 synopses, 39 corps
RTF et huit notes annexes. **Ce n'est pas une déclaration de perte ou une
preuve de mauvaise réécriture** : une mise en forme, une révision ou une
reformulation peut changer la chaîne. La source et sa lecture sont néanmoins
conservées pour que l'accès au contenu ne dépende pas de cette explication.

Une comparaison indépendante au cache natif Scrivener trouve **1 011 accords
normalisés, 46 différences et neuf champs absents du cache**. Les 46
différences sont conservées avec les deux projections ; aucune n'est effacée
pour produire artificiellement un accord. La fidélité riche du RTF et le
choix éditorial restent distincts de la conservation des octets.

L'union des écarts de texte et de cache comprend 194 UUID. Les deux concernés
par les collisions sont déjà conservés dans cette couche ; les **192 autres
références** ont leur [lecture propre](../_recovery/native-references/INDEX.md),
219 composants source copiés exactement, leurs textes lisibles et, au besoin,
le texte du cache. Les 677 artefacts de cette couche sont vérifiés dans
[son manifeste](../_recovery/native-references/MANIFEST.json).

## Résidu exact et portée

| Catégorie / source | Résidu | Conséquence réelle |
|---|---:|---|
| Extraction historique | Un script/reçu/archive initial non identifié | Son mécanisme historique reste inconnu ; ne bloque plus l'accès aux sources récupérées |
| Rendu RTF vs cache Scrivener courant | 46 UUID | Les deux textes et les sources brutes sont conservés ; pas de certification des attributs riches ni de choix de canon |
| Markdown hors index, sans doublon normalisé exact identifié | 385 fichiers | Octets et accès Git conservés ; origine externe/auteur historique non certifiés |
| Markdown hors index avec égalité normalisée de corps | 40 candidats | Relation de contenu documentée, pas preuve d'auteur ; aucun doublon supprimé |
| JSON et canevas hors index | Trois JSON et trois canevas | Artefacts conservés ; ne pas les présenter comme des conversions de nœuds Scrivener |
| Transcription de `New Audio Note.mov` | Un Markdown | Audio préservé par ses octets ; fidélité de la transcription à vérifier séparément |
| Nœud PDF `3EAB7605-76F6-4DF7-9937-40E6F628A055` | Dossier de données vide | État constaté dans la source, déjà `has_content=false` dans l'index ; aucune disparition de PDF affirmée |
| Autres projets natifs et médias externes | Hors périmètre, pas de total global établi | Restent à leur place ; aucune suppression/décommission, aucune acquisition historique globale |

Le [reçu de comparaison](CURRENT-TEXT-COMPARISON-2026-10-13.json) identifie les
UUID et composants concernés. La [cartographie hors index](OUTSIDE-INDEX-LINEAGE-2026-10-13.json)
identifie les 431 artefacts concernés ; la transcription est comptée séparément.
Les sept documents de projet, quatre configurations Obsidian et deux reçus
Apple demeurent des catégories documentaires, pas des œuvres native-source
indépendamment certifiées.

Le résultat opérationnel est utilisable : les quatre variantes et les
références natives sont adressables, lisibles et contrôlables, sans dépendre
du script perdu. **Aucune permission, pièce ou décision n'est actuellement
indispensable à cet accès.** Le choix d'une version à réintégrer dans les
œuvres et toute fusion restent des décisions de Yannick. Les résidus ci-dessus
restent explicites ; aucune certification ou proportion globale du capital
ne se substitue à eux.

## Tests et reprise

**45 tests réussis**, couvrant notamment disparition/altération, perte d'une
occurrence de doublon, chemins/symlinks dangereux, Unicode, séparation des
UUID/versions, refus d'écrasement, dérivations altérées, source modifiée et
archive ZIP corrompue ou incomplète. Les tests utilisent des fixtures ; aucun
original créatif ne sert de fichier à détruire ou altérer.

```bash
python3 -B _meta/verify.py
python3 -B _meta/recover_collisions.py verify --check-originals
python3 -B _meta/recover_native_references.py verify --check-originals
python3 -B _meta/preserve_native_archive.py verify --source-root \
  '/Users/yannickjolliet/Documents/2. CREATION-PROJECTS/1. LUDIVINE/01. BOOKS/2. EAU/1-LUDIVINE SCR TEST 2026.2.scriv'
python3 -B -m unittest discover -s _meta -p 'test_*.py' -v
```

L'archive et les références se vérifient aussi sans les originaux pour le
contrôle d'intégrité propre aux artefacts. Le contrôle de dérivation RTF
nécessite macOS. La PR reste en brouillon ; aucun déploiement, fusion,
décommissionnement ou modification d'accès persistant n'est réalisé.
