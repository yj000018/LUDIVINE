---
title: "YAML Schema — Vault Ludivine"
tags: [type/meta, project/ludivine]
---

# 📐 Schéma YAML — Vault Ludivine

## Champs standard (tous les fichiers)

```yaml
---
title: "Titre de la note"
tags: [type/X, element/X, status/X, theme/X, form/X, lang/fr, maturity/X]
type: index | chapter | idea | cluster | story | form | business | meta
element: EAU | FEU | TERRE | AIR | ETHER | UNIVERSEL
status: draft | active | complete | placeholder | archived
priority: high | medium | low          # business/roadmap uniquement
phase: "Phase 1 — Nom"                 # roadmap uniquement
livre: 1 | 2 | 3 | 4 | 5              # notes narratives
chapitre: 01..12                       # chapitres uniquement
maturity: 1..5                         # 1=idée brute → 5=finalisé
related: ["note1", "note2"]            # wikilinks sans [[]]
updated: YYYY-MM-DD
---
```

## Valeurs de `type`

| Valeur | Usage |
|---|---|
| `index` | Fichiers `_INDEX*.md`, `_EAU.md` etc. |
| `chapter` | Fichiers `Chapitre XX.md` |
| `idea` | Fichiers dans `IDEES/` |
| `cluster` | Fichiers `💡 Nom.md` |
| `story` | Fichiers dans `HISTOIRES/` |
| `form` | Fichiers dans `Formes/` |
| `business` | Fichiers dans `BUSINESS/` |
| `meta` | Matrices, schémas, canvas |

## Valeurs de `tags` (taxonomie)

### type/
`type/index` `type/chapter` `type/idea` `type/cluster` `type/story` `type/form` `type/business` `type/meta` `type/roadmap`

### element/
`element/eau` `element/feu` `element/terre` `element/air` `element/ether` `element/universel`

### status/
`status/draft` `status/active` `status/complete` `status/placeholder` `status/archived`

### theme/
`theme/non-dualite` `theme/nature` `theme/corps` `theme/conscience` `theme/transformation` `theme/liberation` `theme/creation` `theme/ego` `theme/amour` `theme/mort`

### form/
`form/dialogue` `form/fragment` `form/metaphore` `form/histoire` `form/poeme` `form/insight`

### credo/
`credo/m1` .. `credo/m12` (messages fondamentaux)

### lang/
`lang/fr` `lang/en` `lang/fr-en`

### maturity/
`maturity/1` (brut) → `maturity/5` (finalisé)

---

## Usage Graph Obsidian

- `element/X` → couleur par élément dans le graph
- `type/index` → nœuds centraux (taille max)
- `type/cluster` → nœuds moyens
- `type/idea` `type/story` → petits nœuds feuilles
- `related: []` → liens explicites entre notes

## Usage Mindmap (Markmap / XMind)

- Headers H1/H2/H3 → branches
- `tags` → filtres de vue
- `status` → couleur de branche (✅ ❌ 🔄)
