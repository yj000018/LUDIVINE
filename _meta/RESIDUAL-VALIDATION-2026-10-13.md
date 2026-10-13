# Vérifications résiduelles — preuves bornées et variantes conservées

Cette suite complète la [clôture précédente](PRESERVATION-CLOSEOUT-2026-10-13.md).
Les anciens reçus et toutes les œuvres restent inchangés. Les résultats
ci-dessous précisent leur interprétation ; ils ne certifient ni une
exhaustivité globale, ni l'auteur d'une transformation, ni un choix de canon.
Le chantier de navigation PR #3 est distinct et n'entre pas dans ces preuves.

## 46 différences entre rendu RTF et cache natif

Les plages exactes des différences et les empreintes des sources sont dans
[PROJECTION-RESIDUAL](PROJECTION-RESIDUAL-2026-10-13.json). Les comparaisons
ne suppriment aucun caractère des sources ni des projections conservées.

| Différence constatée | UUID | Preuve bornée |
|---|---:|---|
| Marqueurs `#` d'objets incorporés | 28 | Nombre de marqueurs égal au nombre de pièces extraites des groupes RTF |
| Puces ou libellés de listes | 15 | Inserts limités aux caractères observés, avec groupes `listtext` dans le RTF |
| Balises techniques de titres Scrivener, avec libellés de listes éventuels | 2 | Les mots restants concordent après retrait des seules balises documentées |
| Caractère de contrôle backspace | 1 | Une suppression de ce seul caractère, sans autre écart |

**Aucune différence lexicale inexpliquée n'est démontrée dans ces 46 paires.**
Ce constat ne certifie pas la mise en page riche : une image ou un PDF peut
porter du contenu que le texte brut ne montre pas. Les deux projections et
leurs sources RTF restent conservées.

Pour rendre ces pièces accessibles, **49 copies ont été extraites sans
réencodage**, directement des plages hexadécimales : 27 PNG, 17 JPEG et cinq
PDF. [INDEX](../_recovery/native-embedded/INDEX.md) conserve une adresse par
UUID ; [MANIFEST](../_recovery/native-embedded/MANIFEST.json) enregistre les
offsets source, tailles et SHA-256. La recomposition de chaque plage retrouve
exactement les octets du fichier copié. Les 49 fichiers s'ouvrent avec les
lecteurs natifs AppKit/PDFKit ; les cinq PDF ont chacun une page et leurs
rendus ont été inspectés. [Reçu de lecture](EMBEDDED-MEDIA-READABILITY-2026-10-13.json).
Les prises de vue et leur contraste restent ceux des sources ; aucune
amélioration graphique, OCR ni transcription manuscrite n'est certifiée.

## Les 385 Markdown auparavant non rapprochés

Le parseur précédent cherchait la fermeture du frontmatter au premier
`---` rencontré, même à l'intérieur d'une valeur YAML. Des chemins tels que
`--- LUDIVINE ---/EAU` faussaient donc le corps comparé. Le parseur exige
maintenant un délimiteur sur sa propre ligne ; des tests couvrent les liens
YAML, les fins de ligne CRLF et un frontmatter incomplet. Ce correctif ne
change aucun des 1 066 résultats de comparaison native déjà enregistrés.

Les [385 preuves par fichier](OUTSIDE-INDEX-RESIDUAL-2026-10-13.json) distinguent :

| Catégorie de rapprochement | Fichiers | Interprétation |
|---|---:|---|
| Corps entièrement égal après NFC et espaces | 100 | Relation exacte de contenu supplémentaire ; auteur/pipeline non déduits |
| Seul le premier titre diffère | 38 | Différence de présentation bornée |
| Premier titre et libellés de wikiliens seulement | 16 | Mots hors liens conservés ; destination des liens non certifiée équivalente |
| Section supplémentaire de navigation « Credo associé » | 6 | Variante enrichie ; ajout conservé sans attribution automatique |
| Variante après comparaison de casse et d'accents | 27 | Candidat de relation, pouvant porter un choix éditorial ; pas un accord lexical certifié |
| Variantes de travail ou attribution encore non résolue | 164 | Analysées séparément ci-dessous ; les fichiers existent et sont conservés |
| Chapitres déclarés `placeholder` | 24 | Statut lu dans le fichier ; pas de source créative manquante inférée ni de structure approuvée |
| Documentation de projet | 10 | Accès et octets Git conservés ; déclaration d'origine non assimilée à une preuve d'auteur |

Les 40 candidats antérieurs restent eux aussi égaux avec le parseur corrigé :
**140 égalités complètes au total parmi les 425 Markdown hors index**.
L'[erratum séparé](OUTSIDE-INDEX-PARSER-ERRATUM-2026-10-13.json) complète le
champ de recontrôle laissé vide dans le premier reçu de cette suite. Les
anciens reçus ne sont ni effacés ni réécrits. Les six JSON/canevas restent
comptés séparément. Une égalité avec une note indexée relie son UUID et ses
empreintes natives disponibles, sans prouver l'auteur de l'enrichissement.

### Variantes de travail : différence, pas disparition de la source

Les [164 comparaisons](WORKING-VARIANT-DELTA-2026-10-13.json) et leur
[index de lecture](../_recovery/working-variants/INDEX.md) proposent un candidat
au titre identique lorsque c'est possible. **Le titre seul ne prouve pas
l'identité**, et le candidat au meilleur score ne devient pas une attribution.
Après retrait explicite du titre, des libellés de liens et de la navigation
Credo, les deltas de mots sont :

- 29 paires avec la même séquence de mots ; ponctuation et présentation restent distinctes ;
- 79 variantes avec des ajouts seulement, selon ce candidat ;
- 36 variantes avec substitutions ou révisions, selon ce candidat ;
- 20 fichiers sans candidat de même nom dans l'index courant.

Des mots absents d'une variante ne signifient pas la perte du fichier source :
les deux Markdown restent à leurs adresses, et les octets natifs connus sont
dans la capture conservée. Aucun candidat n'est promu, fusionné ou choisi.

Pour les 20 derniers fichiers, une recherche **des titres uniquement** dans
le Binder 2019 déjà connu trouve 19 absences de candidat et un titre générique
ambigu (« Divers »). [Périmètre et liste exacte](OUTSIDE-INDEX-TARGETED-OLDER-TITLES-2026-10-13.json).
Aucun recrawl de dossiers, de clouds ou de sources historiques externes n'a
été effectué. Une absence de titre correspondant ne prouve pas une perte.

Un [contrôle complémentaire](OUTSIDE-INDEX-APPLE-CROSSCHECK-2026-10-13.json)
réutilise les 50 textes Apple déjà acquis au commit privé
`f83a170c4f69617ac31de14050c8e2c3fb93b35e`. Leurs octets restent identiques aux
copies sélectionnées ; [les empreintes des entrées](APPLE-CROSSCHECK-INPUTS-2026-10-13.json)
fixent ce périmètre. Aucun corps complet de travail ne retrouve sa séquence
exacte de mots dans ces textes ; 77 corps trop courts restent non évaluables
avec le seuil retenu. Ce résultat n'exclut ni une parenté partielle ni une
autre source Apple : aucun nouveau fichier ou accès cloud n'a été demandé.

## Note audio

Les deux décodeurs locaux FFmpeg et AVFoundation produisent uniquement des
échantillons nuls dans le conteneur contrôlé. La note existante ne constitue
donc pas une transcription de parole vérifiée. Son affirmation d'un son
indistinct et sa date de mai 2024 ne sont pas soutenues par les contrôles ; les
métadonnées du conteneur indiquent août 2016. Les sources et la note restent
intactes. [Erratum et limites](AUDIO-RESIDUAL-ERRATUM-2026-10-13.md) ·
[Mesures et empreintes](AUDIO-RESIDUAL-2026-10-13.json).

## Ce qui manque réellement pour aller plus loin

- Pour attribuer les enrichissements, ajouts et révisions : un **reçu de génération identifié ou la source antérieure du fichier concerné**, avec une correspondance de chemin/UUID et d'empreinte. Les listes exactes évitent une demande d'archives historiques globale. La seule ressemblance de titre ou de prose ne suffit pas.
- Pour valider/promouvoir une variante dans le canon : **la décision éditoriale de Yannick sur cette paire précise**. Elle n'est nécessaire ni à sa conservation ni à son accès.
- Si une parole était attendue dans la note audio : **une version audible de cette même note**, avec sa provenance. Aucun texte parlé n'est reconstructible à partir du silence constaté.

L'ancien pipeline non retrouvé n'a empêché ni les comparaisons ni les
extractions ci-dessus. Aucune perte réelle d'octets n'est démontrée dans ce
périmètre ; une absence de preuve d'origine reste une absence d'attribution,
pas une certification globale de conservation.

## Contrôles reproductibles

```bash
python3 -B -m unittest discover -s _meta -p 'test_*.py' -q
python3 -B _meta/verify.py
python3 -B _meta/inspect_residuals.py
python3 -B _meta/verify_residual_evidence.py
```

57 tests couvrent notamment les délimiteurs YAML dans les valeurs, les groupes
RTF/PDF imbriqués, les données non hexadécimales, un changement réel de mots,
l'audio faible mais non nul, les valeurs non finies et l'altération des fichiers
de preuve. Les tests d'échec utilisent des fixtures temporaires.

Lecture native supplémentaire sur macOS, avec un dossier temporaire neuf :

```bash
swift -module-cache-path /tmp/ludivine-module-cache \
  _meta/inspect_native_media.swift "$PWD" /tmp/ludivine-nouvelles-previews
swift -module-cache-path /tmp/ludivine-module-cache \
  _meta/inspect_audio_native.swift 'assets/New Audio Note.mov'
```

La PR #2 reste en brouillon ; main, la PR #3 et les configurations Obsidian
restent inchangés par ce chantier. Aucune fusion ni déploiement.
