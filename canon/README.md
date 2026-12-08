---
title: "Canon de l'œuvre — Writer Studio"
tags: [type/meta, project/ludivine]
type: meta
element: UNIVERSEL
status: active
updated: 2026-12-08
---

# Canon de l'œuvre (Writer Studio)

Ce dossier contient les **nœuds du canon** de *Ludivine & les Divines* tels que produits avec le [Writer Studio](https://github.com/yj000018/writer-studio) : un fichier Markdown par nœud, avec frontmatter. Introduit par [ADR-0003](../docs/decisions/ADR-0003-CANON-WRITER-STUDIO.md).

## Règles

- **Seules les décisions de Yannick sont canon.** Un nœud `ws_status: validated` porte la source (mots de Yannick, date et heure). Un nœud `proposed` attend sa validation et n'est pas canon.
- Le canon **ne modifie pas** le corpus créatif existant (vault EAU, histoires, idées) : il le lit et s'y réfère.
- Les comptes rendus de test du studio vivent dans `writer-studio/tests/`, pas ici.

## Frontmatter

Champs du vault ([_YAML_SCHEMA.md](../_YAML_SCHEMA.md)) : `title`, `tags`, `type: meta`, `element`, `status`, `updated`.
Champs du studio, préfixés `ws_` pour éviter toute collision : `ws_id`, `ws_type`, `ws_level`, `ws_origin` (`Y` / `IA`), `ws_status` (`proposed` / `validated` / `frozen` / `stale`), `ws_derives_from`, `ws_version`.

## Contenu

| Niveau | Nœuds |
|---|---|
| L0 Vision | [L0-01 Transformation](L0/L0-01-transformation.md) · [L0-02 Voix](L0/L0-02-voix.md) · [L0-03 Refus](L0/L0-03-refus.md) · [L0-04 Signes de l'éveil](L0/L0-04-signes-eveil.md) · [L0-05 Maître unique : la Vie](L0/L0-05-maitre-unique.md) · [L0-06 Voix narrative](L0/L0-06-voix-narrative.md) · [L0-07 Lecteur](L0/L0-07-lecteur.md) · [L0-08 Credo](L0/L0-08-credo.md) · [L0-09 Forme](L0/L0-09-forme.md) · [L0-10 Ton](L0/L0-10-ton.md) *(proposé)* |
| L2 Eau | [L2-EAU-01 Le Flocon, un des visages de l'Eau](L2/EAU/L2-EAU-01-flocon.md) |
