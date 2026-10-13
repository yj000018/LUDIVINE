# LUDIVINE — reprise de la préservation

**État : restauration additive et contrôles de préservation livrés dans la
branche de PR #2, qui reste en brouillon.** Aucune œuvre existante n'est
remplacée ; aucune source n'est supprimée ou décommissionnée. La clôture
porte sur ce chantier technique, pas sur l'achèvement des livres ni sur une
certification exhaustive du capital créatif.

Suite de vérification des résidus : [bilan complémentaire](RESIDUAL-VALIDATION-2026-10-13.md).
Il précise les 46 divergences, corrige le rapprochement des 385 Markdown
et la lecture de la note audio. Les reçus précédents restent conservés.

## Lire et reprendre

| Besoin | Entrée |
|---|---|
| Quatre UUID des collisions, versions 2019 et 2026 distinctes | [Variantes récupérées](../_recovery/collisions/INDEX.md) |
| Références natives complémentaires, sans modifier les textes de travail | [192 références](../_recovery/native-references/INDEX.md) |
| Copie de conservation du paquet natif courant | [Archive source](../_recovery/native-source-2026-10-13.zip) et [inventaire](NATIVE-ARCHIVE-2026-10-13.json) |
| Résultats, périmètre, résidu par catégorie/source | [Clôture du 13 octobre](PRESERVATION-CLOSEOUT-2026-10-13.md) et [reçu JSON](CLOSEOUT-2026-10-13.json) |
| Détails des comparaisons des textes | [Comparaison actuelle](CURRENT-TEXT-COMPARISON-2026-10-13.json) |
| Historique de l'extraction, cause des collisions non attribuée | [Trace historique](EXTRACTION-TRACE-2026-10-12.md) |
| Identité, autorité et canon de projet | [PROJECT](../PROJECT.md) et [décisions](../docs/decisions/DECISION-LEDGER.md) |

Les références récupérées contiennent les octets bruts et leurs textes
lisibles dérivés. Lorsque le cache Scrivener et le rendu natif diffèrent,
les deux projections sont conservées. Elles ne constituent pas un choix de
version éditoriale ni une fusion du canon. Les fichiers existants restent
la couche de travail jusqu'à une décision de Yannick sur une éventuelle
réintégration de texte récupéré.

## Contrôler un checkout

Python 3.9+ ; la vérification des octets du snapshot et de l'archive n'exige
aucun accès aux originaux. Le rendu RTF et sa reproduction utilisent macOS
`textutil`, via stdin/stdout, sans ouvrir un projet dans Scrivener.

```bash
python3 -B _meta/verify.py
python3 -B _meta/recover_collisions.py verify
python3 -B _meta/recover_native_references.py verify
python3 -B _meta/preserve_native_archive.py verify
python3 -B -m unittest discover -s _meta -p 'test_*.py' -v
```

Pour comparer à nouveau les originaux disponibles sur le Mac, ajouter
`--check-originals` aux deux commandes de récupération et `--source-root`
à la vérification de l'archive. Les chemins enregistrés sont ceux des
sources contrôlées ; un déplacement autorisé futur doit conserver une
cartographie, pas faire passer une source inaccessible pour une source altérée.

La comparaison des 1 417 nœuds est également reproductible, avec un nouveau
rapport temporaire, sans réécrire le reçu historique ni les notes de travail :

```bash
python3 -B _meta/compare_native_text.py --source-root '/chemin/du/projet.scriv' \
  --output /tmp/ludivine-nouvelle-comparaison.json
```

Le chemin de sortie doit être neuf et extérieur aux sources et au dépôt.
La reproduction réalisée pendant cette clôture retrouve exactement les mêmes
résultats par composant, sans échec de rendu.

Les outils de récupération refusent d'écraser un fichier existant dont
les octets diffèrent. Ne supprimer aucune référence pour contourner cet échec :
conserver la version et produire une nouvelle capture datée si la source évolue.

## Décisions et limites

La preuve de l'ancien pipeline d'extraction reste non retrouvée et n'a pas
empêché cette récupération indépendante. Aucune décision supplémentaire n'est
indispensable à l'accès aux variantes récupérées. **La promotion d'une variante
dans les œuvres et la fusion de la PR nécessitent une instruction de Yannick.**
Les sources extérieures et les autres projets natifs demeurent en place ;
aucun pourcentage de préservation globale n'est déduit du seul snapshot.
