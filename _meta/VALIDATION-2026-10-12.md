# Validation bornée — 12 octobre 2026

## Résultat et préservation

**1 952 / 1 952 fichiers du snapshot conformes**, aux chemins enregistrés,
par taille et SHA-256 : 39 157 248 octets, 1 850 Markdown, 1 810 empreintes
Markdown distinctes. Les 40 occurrences supplémentaires ne sont pas supprimées.
Le manifeste historique, les œuvres, les sources importées, les chemins et
les configurations Obsidian restent identiques. Seul l'ancien `_meta/README.md`
est corrigé ; les autres changements de cette branche sont des ajouts dans
`_meta/`. Aucune fusion, réorganisation, conversion ou activation n'est décidée.

**82 / 82 fichiers Apple importés** correspondent également, par taille et
SHA-256, aux octets des blobs du dépôt privé source au commit
`f83a170c4f69617ac31de14050c8e2c3fb93b35e`. Les objets ont été récupérés via
l'API GitHub authentifiée depuis l'arbre complet non tronqué de ce commit,
et leur identifiant Git SHA-1 a été recalculé avant comparaison SHA-256.
Ce contrôle prouve la fidélité à cette **sélection provisoire** ; il ne prouve
pas l'exhaustivité de l'export Apple original et ne promeut aucun candidat au canon.
Les données source récupérées restent locales ; seules les correspondances
et empreintes sont ajoutées au dépôt privé déjà autorisé.

**1 870 entrées n'ont pas de comparaison indépendante avec une source originale.**
Ce chiffre comprend 1 857 fichiers du vault historique mixte, 7 fichiers de
documentation, 4 configurations Obsidian et 2 reçus Apple générés. Il ne s'agit
pas de 1 870 œuvres perdues ou de 1 870 sources démontrées inaccessibles.
Leurs octets sont vérifiés contre le snapshot ; leurs sources restent non
comparées. Les statuts détaillés figurent dans
[`SOURCE-STATUS-2026-10-12.json`](SOURCE-STATUS-2026-10-12.json).

## Corrections des trois P1

Source : [revue de PR #1](https://github.com/yj000018/LUDIVINE/pull/1#pullrequestreview-5484167791),
commit revu `3f1d6bbea5768d94957d710f486c7a9b81857e7e`.
La PR a été fusionnée dans `2961885bbd01de92f62e072cc8010e3167f23d87`.
Le HEAD distant avant correction reste
`5b35bcc6c5c02689a8c801ccd8fd8c30c4af1827` : depuis la fusion, seuls
`.gitignore` et `.obsidian/community-plugins.json` ont changé. Les trois P1
étaient donc encore applicables.

- Commande absente : [`verify.py`](verify.py) est ajouté et exécuté sur les
  données présentes. Il contrôle chaque occurrence et distingue snapshot et
  source ; aucun fichier ne peut satisfaire deux occurrences de doublon.
- Origine globale erronée : [`PROVENANCE.json`](PROVENANCE.json) remplace
  explicitement l'attribution Scrivener par un snapshot mixte. Le reçu historique
  reste intact, conformément à l'obligation de préserver manifestes et reçus.
  L'outil inclut la provenance corrigée dans le rapport du manifeste par défaut.
- Structure sans décision : [`README.md`](README.md) marque `raw-scrivener/`
  et `notes/` comme proposition non approuvée. Une décision de Yannick dans
  un ADR/registre reste nécessaire avant toute migration ; aucun arbitrage
  structurel n'est pris par cette correction.

## Sources restant à établir

Le README historique rapporte une extraction de 1 417 notes ; `_index.json`
contient 1 417 entrées avec des UUID. Ce décompte constitue un indice, pas une
preuve de conservation intégrale du Binder, des pièces jointes, des révisions
ou de la conversion RTF → Markdown.

Le dossier local du projet original est présent et contient notamment des
fichiers InDesign, PSD, PDF, images et un alias macOS `_SCRIVENER`. Ces sources
extérieures ne font pas partie de la preuve des 1 952 fichiers. Aucun nouveau
corpus brut n'a été copié ou publié. Le package Scrivener natif n'a pas été
localisé/rendu disponible à la vérification par les inspections bornées de
cette session : certaines recherches de chemins se sont bloquées et ont été
arrêtées. **Ce constat ne signifie pas que le package n'existe plus.**

Il manque, pour valider cette partie du capital : l'accès au bon package
`.scriv` et à son Binder, le reçu complet de l'extraction et la correspondance
UUID → source → note exportée, puis l'inventaire et les empreintes des médias
et autres originaux extérieurs. Leur récupération et leur réconciliation
restent nécessaires avant toute déclaration d'exhaustivité. La sélection
Apple vérifiée doit également être confrontée à l'export complet si cette
exhaustivité est recherchée.

## Vérifications reproductibles

Python 3.14.5 sur le Mac. **21 tests réussis**, uniquement dans des fixtures
temporaires : altération de même taille, disparition, remplacement par dossier,
doublon perdu, déplacements strict/optionnel, objets `.git` exclus, symlinks,
traversée de chemins, manifeste incohérent/altéré, entrée inaccessible et
sources absentes ou différentes. Les œuvres réelles ne servent pas de fixtures.

```bash
python3 -B -m unittest discover -s _meta -p 'test_verify.py' -v
python3 -B _meta/verify.py
python3 -B _meta/verify.py --require-sources
python3 -B _meta/verify.py --source-map _meta/APPLE-SOURCE-MAP.json \
  --source-root /tmp/ludivine-apple-source-20261012 --json
```

Résultats observés : contrôle strict **0** (1 952 conformes, sources non
comparées) ; `--require-sources` **3** ; avec la sélection Apple séparée
**0** (82 sources conformes, 1 870 non comparées), et avec cette sélection
plus `--require-sources` **3**. Le clone local original a aussi été contrôlé
en lecture seule avec `--root` : 1 952 conformes. Aucun résultat ne certifie
l'ensemble du capital créatif. La racine `/tmp` citée est locale à la session ;
ailleurs, fournir sa propre sélection du commit source avec la carte de chemins.

## Empreintes et références de preuve

| Objet | SHA-256 |
|---|---|
| Manifeste historique, intact | `47b63485361ca2840c97679285e4e76317632a32232ed08ee3f8a5478f015832` |
| Erratum de provenance | `b0fd644de5b05fdac772786e00c95400eddb26887e77330d01d012600babca23` |
| Carte source Apple | `5b014290304d2f5ae02bdb6cd43130f8682ae98601d835740b7d7754545a6374` |
| Empreintes des octets source Apple | `72e0028a92c180cd7f63f0a218104285a7f1972b199b305632297e1de480d821` |
| Rapport par fichier daté | `5499849e6b83af460469bbd0232994f0abc1b47a760e954497214ef4eafce40d` |

Le rapport daté est une preuve d'observation. Relancer le vérificateur pour
valider un checkout ultérieur ; l'existence d'un rapport ne valide pas ses
octets actuels. Les empreintes de source par chemin sont dans
[`APPLE-SOURCE-EVIDENCE.json`](APPLE-SOURCE-EVIDENCE.json).

L'espace de correction est un clone indépendant du clone propre sur `main`,
sur la branche `fix/migration-validation-2026-10-12`. Aucun chantier local
correspondant n'a été trouvé dans les worktrees, branches, PR existantes ou
tâches visibles. Aucun journal de session protégé n'a été lu. Le dépôt ne
contient pas de `.agents/skills` ; les skills locaux inspectés sont Pinokio/gepeto,
hors du périmètre de cette validation. Les instructions `AGENTS.md`, `PROJECT`,
la carte documentaire et `CURRENT` ont été consultées avant correction.
