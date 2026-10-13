# `_meta` — référence d'intégrité de LUDIVINE

**Reprise actuelle : [RESUME.md](RESUME.md)** — restauration additive des
variantes, sources conservées et contrôles de clôture du 13 octobre 2026.
Les rapports précédents ci-dessous restent des observations historiques.

## Ce que contient ce dossier

[`LUDIVINE-MANIFEST.json`](LUDIVINE-MANIFEST.json) — reçu historique du snapshot
mixte de **1 952 fichiers / 39 157 248 octets**, capturé le 11 octobre 2026 à
17:03:41 UTC. Il couvre ses chemins enregistrés, pas tous les fichiers actuels
ni l'ensemble du capital créatif. Ses octets et ses empreintes sont conservés.

[`PROVENANCE.json`](PROVENANCE.json) — erratum qui **remplace l'attribution globale
`origin: export brut Scrivener`** du reçu historique, sans réécrire celui-ci.
Le SHA-256 du reçu est
`47b63485361ca2840c97679285e4e76317632a32232ed08ee3f8a5478f015832`.
La provenance active est celle de l'erratum : corpus historique mixte,
imports Apple provisoires, documentation, rapports générés et configuration
Obsidian. Les 1 417 notes mentionnées dans l'ancien README sont une déclaration
d'extraction datée, pas une preuve d'exhaustivité ni l'origine des 1 952 fichiers.

[`APPLE-SOURCE-MAP.json`](APPLE-SOURCE-MAP.json) relie 82 fichiers importés
à la sélection du dépôt privé source, au commit enregistré dans les reçus.
[`APPLE-SOURCE-EVIDENCE.json`](APPLE-SOURCE-EVIDENCE.json) conserve leurs tailles,
SHA-256 et identifiants de blobs Git constatés le 12 octobre. Aucun export brut
nouvellement acquis n'est publié ici. Ces empreintes ne prouvent pas
l'exhaustivité de l'export Apple d'origine.

[`VALIDATION-2026-10-12.md`](VALIDATION-2026-10-12.md) expose les résultats,
les limites de source et les références de la revue corrigée.

**Complément ultérieur :** [`NATIVE-VALIDATION-2026-10-12.md`](NATIVE-VALIDATION-2026-10-12.md)
localise le Binder natif 2026 correspondant à tous les UUID de l'index et porte
les comparaisons indépendantes d'octets à 92 fichiers. Il documente aussi deux
collisions de chemins de l'index : 1 417 nœuds correspondent à 1 415 chemins
distincts du snapshot. La fidélité des conversions et de ces correspondances
reste à valider ; le premier rapport daté est conservé comme observation historique.

La [trace de recherche de l'extraction](EXTRACTION-TRACE-2026-10-12.md) établit
que les collisions sont déjà présentes dans le premier commit, documente les
sources récupérables des quatre UUID et distingue le mécanisme supposé de ce
qui reste à prouver. Elle contient la question minimale sur l'archive/script
d'origine et une procédure d'audit non destructive, proposée sans l'exécuter.

## À quoi ça sert

Préserver chaque fichier enregistré, ses octets, son chemin et sa provenance.
Les sources et les œuvres restent intactes ; aucun nettoyage de doublons n'est
autorisé par ce contrôle. Chaque occurrence d'une empreinte compte séparément.

Le contrôle strict compare taille et SHA-256 à chaque chemin enregistré. Une
perte ou une altération fait échouer le contrôle. Les nouveaux fichiers hors
snapshot ne sont pas couverts. La conformité au snapshot ne valide ni une
conversion RTF → Markdown, ni la complétude du Binder, ni la conservation de
sources restées ailleurs. Les identifiants de `_index.json` sont des indices
historiques à réconcilier avec le Binder et les reçus de conversion.

## Proposition de structure — non décidée

Le dessin ci-dessous est une **proposition non approuvée et non mise en œuvre**.
Il ne constitue aucune instruction de déplacement. La provenance étant mixte,
`raw-scrivener/` ne convient pas automatiquement à tous les fichiers.
La [décision Wave A](../docs/decisions/DECISION-LEDGER.md) maintient les chemins
existants. Toute migration structurelle exige une décision de Yannick dans
un ADR/registre, avec cartographie de provenance et preuve de retour arrière.

```
LUDIVINE/
├── raw-scrivener/      proposition pour les seules sources Scrivener établies
├── notes/              proposition de couche de travail
├── _meta/              ce dossier : manifeste, index, rapports
└── README.md           origine, date d'export, règles
```

## Vérification exécutable, en lecture seule

Python 3.8 ou plus récent, bibliothèque standard uniquement. Depuis la racine
du dépôt (les chemins par défaut sont ancrés sur le script, pas le terminal) :

```bash
python3 -B _meta/verify.py
python3 -B -m unittest discover -s _meta -p 'test_verify.py' -v
python3 -B _meta/verify.py --json > /tmp/ludivine-integrity.json
```

Le script ne modifie aucun fichier. La redirection ci-dessus écrit seulement le
rapport dans `/tmp`. Le JSON distingue par fichier `snapshot_status` et
`source_status` : `not_checked` signifie aucune source indépendante fournie,
`unavailable` une source explicitement mappée mais illisible/absente,
`mismatch` des octets différents et `verified` une comparaison réussie.
L'erratum de provenance est inclus dans le rapport du manifeste par défaut.

Pour comparer des sources **déjà obtenues séparément**, utiliser une racine
locale dont les chemins relatifs correspondent à la carte Apple. Le script
n'effectue aucun téléchargement :

```bash
python3 -B _meta/verify.py --source-map _meta/APPLE-SOURCE-MAP.json \
  --source-root /chemin/vers/la-selection-source --json
python3 -B _meta/verify.py --require-sources
```

Pour une autre source, la carte JSON est `{"files": [{"path": "chemin-du-snapshot",
"source_path": "chemin-relatif-dans-la-source"}]}`. Les racines sont des arguments
locaux ; ne pas publier des chemins privés ni des exports bruts. Une copie du
snapshot ne devient pas une source indépendante par cette option.

Codes de sortie : **0** = snapshot conforme et aucune différence de source
constatée ; **1** = fichier manquant/altéré ou source différente ; **2** = entrées
invalides/inaccessibles (y compris manifeste altéré) ; **3** = snapshot conforme
mais au moins une source non vérifiée avec `--require-sources`. Sans cette
dernière option, une source inaccessible est explicitement signalée et peut
coexister avec le code 0. **Le code 0 ne certifie jamais l'exhaustivité du capital.**

`--allow-relocated` accepte, uniquement pour inspection, des occurrences
distinctes identiques ailleurs dans la racine. Il exige encore toutes les
copies enregistrées ; un seul doublon restant ne peut en remplacer deux. Ce
mode ne donne aucune autorisation de déplacement. Les liens symboliques, les
chemins sortant des racines et les objets `.git` sont refusés comme témoins.
Le mode strict par défaut reste celui de cette correction.
