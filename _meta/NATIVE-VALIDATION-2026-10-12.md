# Sources natives retrouvées — complément du 12 octobre 2026

Ce complément actualise les limites d'accès du [premier contrôle](VALIDATION-2026-10-12.md),
dont les octets restent conservés. Il n'ouvre aucune migration, aucun nettoyage,
aucune conversion, aucune promotion au canon et aucune modification d'œuvre.

## Ce qui est maintenant établi

Les **1 952 fichiers du snapshot restent conformes**. Les sources indépendantes
comparées par taille et SHA-256 passent de 82 à **92 fichiers** : les 82 imports
Apple précédents et les **10 médias bruts** de `assets/`. Leurs octets sont
identiques aux sources natives 2026 récupérées dans Google Drive. La transcription
Markdown est une dérivation à valider séparément, pas un média copié octet pour octet.

Le [package `1-LUDIVINE SCR TEST 2026.2.scriv`](https://drive.google.com/drive/folders/1uApLyowRmsY6r7i_NxnJrDTYZnXlRBvZ)
est accessible dans l'espace Google Drive privé déjà autorisé. Son
[Binder `.scrivx`](https://drive.google.com/file/d/1p3-pFp6NU6dUMVoW4vsw7iFHLJOMUr5x/view)
fait 1 197 484 octets, porte la date interne du **1er juin 2026, 22:51:47 +0200**,
et contient **2 nœuds de type conteneur principal, 107 dossiers, 1 297 textes,
11 nœuds média et une corbeille contenant 4 textes** : 1 422 nœuds au total.

Les **1 417 UUID distincts de `_index.json` existent tous dans ce Binder**.
Leur ordre de parcours, profondeur et nombre d'enfants sont identiques à
l'index. Le même identifiant de projet est présent dans la version Dropbox
plus ancienne. Cette correspondance établit une filiation technique ; elle
ne choisit pas une version canonique à la place de Yannick et ne certifie pas
la fidélité des textes convertis.

La pagination du dossier natif `Files/Data` a été entièrement parcourue :
1 419 dossiers de données, dont **1 415 correspondant à des UUID de l'index**
et quatre aux nœuds texte de la corbeille. Les deux conteneurs principaux
indexés n'ont pas de dossier de données ; ce constat n'est pas une disparition.
Les corps de tous les textes n'ont pas été lus ni comparés individuellement.

## Deux ambiguïtés de chemins empêchent une certification complète

L'index contient deux paires de UUID distincts dont les chemins ne diffèrent
que par la casse. Sur ce Mac, `samefile()` confirme que chaque paire résout
vers **un seul fichier physique**. Le manifeste ne contient qu'un chemin
pour chacune des paires. Les **1 417 nœuds indexés correspondent donc à 1 415
chemins distincts du snapshot**, dont 1 413 sans cette ambiguïté.

| Chemin partagé | UUID des deux sources |
|---|---|
| `…/LES TROUS NOIRS DE RIVIERES/Trous noirs.md` / `TROUS NOIRS.md` | `A900AC21-07DF-4F9F-9504-57DB47BBB8CF`, `1538A926-0FAB-4CE5-8064-51FEC0A8315D` |
| `…/MARKETING/PITCH/PITCH/PITCH.md` / `Pitch.md` | `E2206612-CC70-4A43-8A66-8BF03E479D14`, `8B36FCBB-B464-4014-BE87-E98EC04F6E10` |

Les quatre dossiers source sont accessibles. Ils contiennent **deux RTF et
quatre synopses TXT**, dont les octets et empreintes ont été lus séparément.
Aucun RTF n'a été converti, aucun Markdown n'a été réécrit. Un test strict
de présence des octets TXT retrouve exactement un des quatre synopses dans
le Markdown partagé ; les trois résultats négatifs n'établissent pas une
omission sémantique, car la mise en forme ou la normalisation peuvent différer.

Il faut maintenant établir, pour chacune des deux paires, quel contenu et
quelle provenance chaque Markdown représente. **Aucune perte n'est déduite**
de cette ambiguïté : les sources natives sont retrouvées. Aucun UUID n'est
choisi, fusionné ou supprimé. Les preuves détaillées et les six empreintes
sont dans [INDEX-PATH-COLLISIONS-2026-10-12.json](INDEX-PATH-COLLISIONS-2026-10-12.json).

## Répartition exacte des contrôles restants

Le [rapport par fichier actualisé](SOURCE-STATUS-NATIVE-2026-10-12.json)
sépare conformité au snapshot, comparaison d'octets et filiation des nœuds :

| Catégorie du snapshot | Fichiers | Preuve / limite |
|---|---:|---|
| Sources indépendantes identiques par leurs octets | 92 | 82 imports Apple et 10 médias natifs |
| Filiation de nœud sans ambiguïté de chemin | 1 413 | UUID, ordre, profondeur et enfants rapprochés ; conversion ou wrapper non validé |
| Chemins partagés par deux UUID distincts | 2 | Quatre nœuds source conservés et documentés séparément ; correspondance du contenu à résoudre |
| Hors index, origine non rapprochée | 432 | Liste exacte dans le rapport ; ne pas leur attribuer automatiquement une origine Scrivener |
| Documentation de projet | 7 | Pas de comparaison à une source originale indépendante |
| Configurations Obsidian | 4 | Octets préservés, aucun changement ; pas de comparaison à une autre source |
| Reçus de routage Apple générés | 2 | Provenance documentée, pas des exports bruts Apple |

Soit **1 860 entrées sans comparaison indépendante d'octets**, dont les notes
qui ont changé de format. Ce nombre ne signifie ni 1 860 sources introuvables,
ni 1 860 œuvres perdues. **L'exhaustivité du capital reste non certifiée.**

L'index et le Binder ont 195 différences de titre : 170 titres générés pour
des nœuds sans titre et **25 différences de titres non vides** à valider.
Les titres natifs ne sont pas réécrits ; leurs empreintes et celles des titres
de l'index sont conservées par UUID dans le rapprochement.

Le Binder 2026 contient cinq nœuds hors index : la corbeille et ses quatre
textes. Les dossiers des quatre textes sont présents ; deux listent des synopses
et deux ne listent aucun fichier. Ils restent documentés, sans suppression ni
conclusion de perte. Un nœud PDF indexé (`3EAB7605-76F6-4DF7-9937-40E6F628A055`)
a aussi un dossier de données listé vide ; l'index historique indique déjà
`has_content=false`. Aucun PDF disparu n'est affirmé.

## Anciennes sources et accès local

Le package `/My Apps data/SCRIVENER/LUDIVINE SCRIVENER.scriv` est retrouvé dans
Dropbox et lisible localement sous
`/Users/yannickjolliet/Dropbox/My Apps data/SCRIVENER/`. Son Binder est daté du
22 octobre 2019, contient 2 110 nœuds et correspond à 1 338 UUID de l'index.
Les **79 écarts de UUID sont tous résolus dans le Binder 2026**. Les 772 nœuds
de cette ancienne version hors index ne sont ni supprimés ni déclarés obsolètes.

Ses **1 671 fichiers réguliers / 76 656 425 octets**, y compris les fichiers
de snapshots présents dans ce package, ont été inventoriés et empreintés en
lecture seule. Taille et date de modification sont restées stables avant/après
chaque lecture. Les octets du Binder local correspondent aussi à l'empreinte
de contenu Dropbox de sa révision `595832f98072b00143ab5`. Cette preuve est
bornée à ce package ancien ; elle n'inventorie pas tous les médias extérieurs
du projet ni l'ensemble du package natif 2026.

Un autre Binder, `Scrivener (old?)/LUDIVINE SCRIVENER test Backup.scrivx`, est
lisible dans Dropbox : 1 483 nœuds au format ancien avec identifiants numériques
`ID`, sans UUID. Une intersection de UUID ne s'applique pas à ce format ; il
ne faut pas en déduire une perte. Les autres packages repérés dans Google
Drive restent des candidats de version, listés par leurs métadonnées, sans
arbitrage fondé sur les mots « FULL », « TEST », « copy » ou « last ».

L'alias local `01. BOOKS/_SCRIVENER` ne se résout pas avec une résolution sans
interface ni montage. Deux vues `CloudStorage` sont des placeholders dataless
dont la lecture a expiré. Un accès local au chemin du package 2026 sous
`01. BOOKS/2. EAU/` s'est aussi bloqué ; **le Binder et ses médias sont accessibles
par Google Drive**, donc aucune absence de source n'en est déduite. L'image
locale `Snowflake.png` n'a pas pu être lue dans le délai borné ; les octets du
média correspondant ont été contrôlés dans le package natif 2026.

## Prochaine information minimale utile de Yannick

Il n'est plus nécessaire de demander où est le package natif. Pour valider
l'extraction, l'élément utile est **le script ou le reçu d'extraction qui a
produit `_index.json` et les Markdown à partir du Binder 2026**, s'il existe,
avec sa règle de gestion des noms, de la casse, des titres, des synopses et
des conversions RTF. Les deux paires de UUID ci-dessus rendent cette demande
précise. Aucune preuve de disparition n'appelle une restauration destructive.

Les 432 fichiers hors index et les médias/œuvres extérieurs nécessitent encore
une cartographie de provenance et de conservation. Leur périmètre ne peut pas
être déduit d'un nom de dossier ou de la conformité du snapshot actuel.

## Reproduction et empreintes

Les données brutes récupérées restent dans des caches locaux de lecture sous
`/tmp`. Seuls les rapports, cartes et empreintes sont ajoutés à la branche privée.
Le vérificateur ne télécharge rien et ne modifie pas les œuvres :

```bash
python3 -B _meta/verify.py --source-map _meta/COMBINED-SOURCE-MAP-2026-10-12.json \
  --source-root /tmp --json
python3 -B _meta/verify.py --source-map _meta/COMBINED-SOURCE-MAP-2026-10-12.json \
  --source-root /tmp --require-sources
python3 -B _meta/verify.py --source-map _meta/NATIVE-MEDIA-SOURCE-MAP.json \
  --source-root /chemin/vers/le-package-natif/Files/Data --json
```

La carte combinée décrit deux dossiers de cache nommés
`ludivine-apple-source-20261012` et `ludivine-native2026-media`. Sur un autre
Mac, fournir ces données séparément dans cette disposition ou adapter la carte
locale sans toucher au manifeste historique. Le contrôle combiné observé
retourne **0** : 1 952 conformes, 92 sources identiques, 1 860 non comparées.
Avec `--require-sources`, il retourne **3**, comme attendu. Les 21 tests du
vérificateur restent applicables ; ce complément ajoute des preuves, pas une
nouvelle conversion.

| Objet | SHA-256 |
|---|---|
| Binder 2026 correspondant à l'index | `1690c4bed51dfd4f49305063ed93c2cc3a921994b106bd3799644667171b5a70` |
| Binder Dropbox 2019 | `c26f0d8caad347b7626cfc3df3fcfb60dfb5b7bec9fb2b07d6b5966e109bf3f6` |
| Binder backup ancien à ID numériques | `24c137563094290baba19c8e5c8c6a69018a45e3cefeba1e4b76c9eae8641ef3` |
| [Inventaire du package Dropbox](DROPBOX-NATIVE-INVENTORY-2026-10-12.json) | `85b10186478cad42439ffcb7c43024c7a26b949a6d7c0b39fdaae669daf7caaf` |
| [Rapprochement du Binder](NATIVE-BINDER-RECONCILIATION-2026-10-12.json) | `462308d25122ee75ce50659c3c7091dd8f9dba15914a854a43bf028e59d8e463` |
| [Preuves des médias](NATIVE-MEDIA-SOURCE-EVIDENCE.json) | `ab1ec9587917462586329b03bb60ceb596743837ae02701ac4e8b113c5eedb66` |
| [Collisions de chemins](INDEX-PATH-COLLISIONS-2026-10-12.json) | `1a4727a0950f32f18f0e6ee1ccd1d1c33e2d7c4dfa8edfee98fc5d71d699c5ac` |
| [Rapport de source actualisé](SOURCE-STATUS-NATIVE-2026-10-12.json) | `3c58b946734ca5a73f1763163e77477a83add4bfb696c0ca03f935ffece1e11d` |

Le manifeste historique et les premiers rapports restent intacts. Aucun
original n'a été déplacé, supprimé, réécrit ou ouvert dans Scrivener. Aucun
journal de session protégé n'a été consulté. La branche et la PR brouillon
existantes reçoivent seulement les preuves complémentaires et leur navigation.
