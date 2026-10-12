# Extraction : trace retrouvée, mécanisme restant à établir

Complément aux [sources natives](NATIVE-VALIDATION-2026-10-12.md).
Les preuves sont dans [EXTRACTION-TRACE-2026-10-12.json](EXTRACTION-TRACE-2026-10-12.json).
Les œuvres, les sources, les premières extractions et tous les rapports
précédents restent inchangés.

SHA-256 du reçu JSON :
`3fae7e1f151aafa2438c0a128b568ef90320b09103f52657e3388e534a7b1aa6`.
L'index d'origine reste au SHA-256
`02b190e5656c3991f2659f8d97bd0c2544153d58131a9e4784767f1970618010`.

## Ce que l'historique permet de prouver

Le premier commit, `b0986e4d4063477e4028d387d17296b438646993`, est une racine
Git sans parent, datée `2026-07-29T00:45:23+02:00`. Il contient déjà l'index,
la structure générée et les deux Markdown partagés par les paires de UUID.
L'index et les deux fichiers partagés sont restés identiques par leurs octets
depuis ce commit jusqu'au HEAD de référence `5b35bcc…` et à cette branche.
Les collisions précèdent donc les corrections de validation.

Les six commits historiques de `main` avant ces corrections ont été inspectés
par leurs arbres. Aucun script d'extraction ni archive d'export n'y a été
trouvé. Les reçus Apple ajoutés en août et le manifeste ajouté en octobre
ne documentent pas la conversion Scrivener de ce vault. La branche meta
historique ne contient pas de script d'extraction supplémentaire ; aucun tag
distant n'a été retourné. Un contrôle du magasin d'objets du clone original
avec `git fsck --no-reflogs --unreachable --no-progress` n'a signalé aucun
objet inaccessible susceptible de fournir une version Git oubliée. Ce
contrôle n'écrit pas `lost-found` et ne consulte pas les reflogs.

Le [README historique](../README.md) attribue l'extraction à Manus AI et
annonce un fichier par nœud. Le [rapport de projet](../_RAPPORT_COMPLET_2026.md)
décrit un parsing du Binder, des conversions RTF → Markdown, une gestion
Unicode, des traitements de collisions et des changements sémantiques.
Il annonce 1 379 Markdown, tandis que `_index.json` décrit 1 417 nœuds.
Ces nombres peuvent relever d'étapes différentes ; leur relation n'est pas
établie par un reçu. Le rapport est un document de projet déjà versionné,
pas un journal protégé ni une preuve opérationnelle d'exécution. Il ne fournit
pas de code, version de convertisseur, commande, empreintes d'entrée ou
registre de dérivation par UUID.

## Chaque UUID : représentation et source récupérable

La recherche porte sur tous les Markdown du HEAD historique vérifié. Les
rapports ajoutés par cette branche ne sont pas utilisés comme représentants
des œuvres. `_index.json` et `_structure.json` conservent les quatre UUID ;
deux UUID seulement apparaissent dans un frontmatter Markdown distinct.

| UUID | Représentation Markdown explicitement liée | Sources natives récupérables |
|---|---|---|
| `A900AC21-07DF-4F9F-9504-57DB47BBB8CF` — Trous noirs | Aucune identifiée par UUID ; son chemin résout vers le fichier de `1538…` | 2026 : RTF de 8 997 octets et synopsis TXT de 3 octets ; copies 2019 identiques pour ces deux fichiers |
| `1538A926-0FAB-4CE5-8064-51FEC0A8315D` — TROUS NOIRS | `…/TROUS NOIRS.md`, 282 octets, frontmatter `1538…` | 2026 : synopsis TXT de 170 octets ; 2019 : RTF distinct conservé |
| `E2206612-CC70-4A43-8A66-8BF03E479D14` — PITCH | Aucune identifiée par UUID ; son chemin résout vers le fichier de `8B36…` | 2026 : RTF de 416 octets et synopsis TXT de 128 octets ; 2019 : une autre empreinte du RTF, conservée séparément |
| `8B36FCBB-B464-4014-BE87-E98EC04F6E10` — Pitch | `…/Pitch.md`, 307 octets, frontmatter `8B36…` | 2026 : synopsis TXT de 208 octets ; 2019 : RTF distinct conservé |

Les six fichiers source 2026 ont été lus et empreintés lors du contrôle
précédent. Les cinq fichiers source correspondants de 2019 ont été relus
en lecture seule et leurs empreintes reconfirmées dans ce contrôle. Les
chemins complets, identifiants Google Drive et SHA-256 sont dans le JSON.
**Les quatre nœuds ont donc une source récupérable ; ils n'ont pas quatre
Markdown distincts explicitement liés dans l'historique Git vérifié.**

Une recherche de synopsis apporte deux éléments complémentaires :

- Les 170 octets du synopsis de `1538…` apparaissent exactement dans son
  Markdown. Cela documente cette copie, pas l'ensemble des révisions du nœud.
- Le synopsis de `8B36…` apparaît dans son Markdown après une normalisation
  des seuls espaces et retours à la ligne. Le premier test d'octets bruts
  était négatif : il s'agit ici d'un autre niveau de comparaison, explicitement
  distingué de l'identité des octets.

Le synopsis de trois octets de `A900…` est trop peu distinctif pour attribuer
un contenu. Le synopsis de `E220…` n'a pas de correspondance exacte ou par
espaces normalisés dans les Markdown recherchés. Ce résultat négatif ne
démontre pas une omission sémantique ou une perte : aucun RTF n'a été converti
et une représentation reformulée peut ne pas conserver la chaîne recherchée.

## Mécanisme : faits et hypothèse bornée

Pour chaque paire, les noms de sortie de l'index diffèrent uniquement par
la casse, et `samefile()` confirme un seul fichier physique sur ce Mac. Le
UUID porté par le fichier survivant est celui du nœud **plus tardif dans
l'ordre de l'index**, lequel correspond à l'ordre du Binder 2026.

Ce motif est compatible avec un écrasement du premier chemin par le second
sur un volume insensible à la casse. Il peut être survenu pendant l'écriture
de l'export, la création/extraction d'une archive, ou l'import sur le Mac
avant le premier commit. **Le stade exact et le convertisseur ne sont pas
établis.** Une archive créée sur un système sensible à la casse aurait pu
contenir les deux sorties avant leur import. Sans l'archive ou le code et
son reçu, on ne choisit pas entre ces mécanismes et on ne déclare pas une
perte de données.

## Recherche ciblée et limite d'accès

Les recherches supplémentaires ont porté sur les noms d'artefacts
d'extraction dans les emplacements LUDIVINE documentés, les enfants directs
de Downloads/Desktop dont le nom contient `ludi`, les métadonnées Google
Drive et Dropbox, et la Bibliothèque ChatGPT par nom LUDIVINE/Scrivener.
L'arbre déjà référencé du dépôt d'intake Apple a été filtré par noms de
scripts/archives liés à Ludivine ou Scrivener. Aucun artefact d'extraction
opérationnel correspondant n'a été identifié. Les manuscrits récents et
les backups natifs retournés comme faux positifs n'ont pas été lus comme
reçus d'extraction ni modifiés.

La recherche locale n'est pas un balayage du disque personnel ; les
journaux de session protégés sont exclus. Les résultats vides des espaces
connectés ne prouvent ni une absence globale, ni une indexation exhaustive.
Le blocage est **l'absence d'un artefact de conversion identifié dans ce
périmètre**, pas l'accès au Mac ou une absence des quatre sources natives.

## Question minimale à Yannick

**Peux-tu indiquer le lien ou le fichier de l'export initial LUDIVINE
Scrivener → Obsidian : archive originale, ou à défaut script/reçu d'extraction ?**

L'archive est particulièrement utile : elle peut déterminer si deux Markdown
distincts existaient avant l'import sur le Mac. Un script ou reçu permettrait
de vérifier le moteur RTF, sa version, l'ordre d'écriture, le traitement des
synopses, des titres et de la casse. Il n'est pas nécessaire de fournir des
journaux de session pour répondre à cette demande.

## Procédure non destructive proposée — non exécutée

1. Conserver le snapshot, le Binder et les médias à leurs emplacements actuels.
   Vérifier leurs empreintes avant toute nouvelle investigation. Préparer
   uniquement des copies de travail privées, avec les UUID comme noms stables
   et un registre reliant chaque copie à son origine, sa date et son SHA-256.
2. Si une archive originale est fournie, lire d'abord son répertoire central
   sans l'extraire sur le vault. Inspecter les deux variantes de chaque paire
   et leurs UUID. Lire seulement les entrées utiles ; ne pas ouvrir les
   journaux protégés ni lancer de scripts inclus dans l'archive.
3. Si les quatre sorties Markdown y existent, conserver leurs octets dans
   l'espace d'audit, sous des noms distincts par UUID, et comparer chacune au
   snapshot existant. Ne remplacer aucun fichier partagé et ne choisir aucun
   contenu « gagnant ». Un rapprochement de provenance n'est pas une fusion.
4. Si un script est retrouvé, l'inspecter sans l'exécuter : empreinte du code,
   version du moteur RTF, sélection des nœuds, transformations éditoriales,
   construction des chemins, Unicode, casse, doublons et politique d'écriture.
   Relier ces règles aux entrées et sorties connues avant de proposer tout essai.
5. Pour la fidélité des RTF, établir un contrôle de texte, formatage et
   annotations sur des copies en lecture seule, avec un verdict par UUID.
   Toute sortie d'essai doit aller dans un nouvel espace d'audit et conserver
   ses empreintes de dérivation ; aucune conversion ne doit réécrire ou
   masquer les originaux ou les extractions existantes.
6. Présenter les quatre correspondances, les contenus éventuellement reformulés
   et les versions 2019/2026 séparément. Une correction des œuvres ou de leurs
   chemins serait un travail ultérieur à cadrer avec Yannick ; elle ne fait
   pas partie de cette preuve et ne résout pas les 432 origines hors index.

Les 1 952 fichiers du manifeste restent conformes. Les 92 comparaisons
indépendantes d'octets et les 1 417 correspondances de UUID restent des
preuves bornées. Ce complément ne certifie ni toutes les conversions,
ni l'exhaustivité du capital créatif à partir du seul Binder.
