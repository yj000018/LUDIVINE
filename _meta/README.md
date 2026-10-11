# `_meta` — référence d'intégrité de LUDIVINE

## Ce que contient ce dossier

`LUDIVINE-MANIFEST.json` — le **sha256 de chaque fichier** du vault, capturé avant toute restructuration.

## À quoi ça sert

LUDIVINE est l'**export brut de Scrivener**. C'est une source de vérité : on ne la modifie pas, on travaille au-dessus.

Avant de réorganiser le dépôt, on fige une référence. Après réorganisation, on vérifie que **chaque empreinte du manifeste existe toujours**. Si une empreinte manque, quelque chose a été perdu ou altéré — et on le voit immédiatement, au lieu de le découvrir six mois plus tard.

## Structure cible

```
LUDIVINE/
├── raw-scrivener/      export brut figé — jamais édité
├── notes/              couche de travail vivante
├── _meta/              ce dossier : manifeste, index, rapports
└── README.md           origine, date d'export, règles
```

## Vérification après restructuration

```bash
python3 _meta/verify.py            # compare le manifeste au contenu actuel
```

Aucune empreinte ne doit manquer. Un fichier **déplacé** est acceptable (le chemin change, l'empreinte reste) ; un fichier **disparu** ne l'est pas.
