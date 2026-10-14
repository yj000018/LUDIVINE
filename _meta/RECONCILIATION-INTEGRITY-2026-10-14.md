# Réconciliation et contrôle d'intégrité — 14 octobre 2026

## État distant vérifié

Le dépôt est privé. La base de ce contrôle est
`main@dca26701ef661ec124b703e4ca04438e7b6fcaa7`.

- PR #2 est déjà fusionnée : `1eaa24e4fcf7005574e077b513101e1800077d00`,
  le 13 octobre à 22:29:06 UTC, depuis `be5f3a6f8a84d05993eb915c72f9438c7e9818c5`.
- PR #10 : `476895e8b9fbf66fc1f0bc17d8fd60186b2a5dc7`.
- PR #11 : `dca26701ef661ec124b703e4ca04438e7b6fcaa7`.

Ces publications ne sont pas rejouées. Le reçu de stockage et le parking sont
des documents datés ; ils ne constituent pas, à eux seuls, une instruction
utilisateur ni une attestation créative. Ce contrôle ne change aucun statut
E-LUD, aucune frontière créative, aucune prose ni décision éditoriale.

## Couverture effectivement prouvée

Le [reçu machine](RECONCILIATION-INTEGRITY-2026-10-14.json) enregistre :

| Contrôle | Résultat |
|---|---|
| Snapshot historique aux objets Git de `be5f3a6` | 1 952 chemins, tailles et SHA-256 conformes ; zéro absence ou écart |
| Archive native intégrée | 60 611 248 octets ; SHA-256 `6e4148eef56271df45c7ebd19fe43d8415e4acce10d12375cc8245877a87dc3d` conforme |
| Entrées ZIP et reçus | 1 088 fichiers / 94 001 058 octets ; zéro écart individuel ; CRC valides |
| `Files/Data` dans cette archive | 1 085 fichiers ; aucun `docs.checksum` |
| Payload `_recovery` présent dans main | 767 fichiers ; les 817 fichiers du diff PR #2 comprennent aussi 50 fichiers hors de ce répertoire |
| Consolidation locale de la veille | Non présente dans main ; sa réconciliation physique reste bloquée par l'accès macOS à Documents |

L'intégrité des entrées incluses ne prouve pas la couverture de tout le paquet
source. Aucun taux de préservation historique global n'est calculé.

Le contrôle strict du dossier **courant** (`python3 -B _meta/verify.py --json`)
retourne le code 1 : 1 949 fichiers conformes, 3 documents de navigation changés
depuis le snapshot (`docs/README.md`, `docs/decisions/DECISION-LEDGER.md`,
`docs/status/CURRENT.md`). Il ne faut pas confondre ces changements avec le
contrôle des 1 952 originaux conservés dans les objets Git historiques ci-dessus.
Sans comparaison indépendante fournie, ce lancement laisse les 1 952 sources
au statut non vérifié ; il n'annule pas les reçus de comparaison antérieurs.

## Revue P2 : exclusion de `docs.checksum`

Le constructeur excluait ce nom silencieusement, puis vérifiait seulement la
liste filtrée. Le correctif inclut désormais tous les fichiers réguliers de
`Files/Data`, y compris `docs.checksum`, et refuse les symlinks non comptabilisés.
Quand la source est disponible, le vérificateur compare aussi l'inventaire
réel de ce répertoire au ZIP et échoue pour toute entrée manquante ou en trop.
Le parcours propage toute erreur d'accès, refuse les liens symboliques depuis
la racine du paquet (y compris `Files`) et échoue si `Files/Data` manque.
Un sous-dossier illisible ne peut donc pas produire une attestation de couverture.

Sans source, le résultat déclare `selected_source_coverage=not_checked` et
`source_checksum_status=not_in_archive_source_presence_unverified` pour
l'archive historique. Celle-ci et son reçu restent inchangés.

Le checksum du paquet **2019** est accessible et conforme à son inventaire :
130 340 octets, SHA-256
`cbe4c7eab5942e3e53370ce8bb1129d3de999a1d114c75d08de10760c25fc176`.
Il n'est pas substitué au checksum du paquet **2026** : son existence et ses
octets doivent être contrôlés dans cette source distincte, actuellement sous
Documents et refusée par macOS. Aucune nouvelle archive brute n'est publiée.

## Revue P1 : stockage des exports privés bruts

La présence signalée est confirmée : l'archive de 60 Mo et les copies brutes
de récupération sont déjà dans Git. Le correctif interdit toute nouvelle
capture native vers un chemin versionnable : la destination doit être sous
`.local-preservation/` et son exclusion doit être confirmée par `git check-ignore`.
La règle d'exclusion est ajoutée à `.gitignore`.

**Le P1 de stockage existant n'est pas déclaré résolu.** Aucune suppression,
réécriture d'historique ou dépublication aveugle n'est faite. Retirer les
payloads déjà intégrés demande d'abord une destination privée durable approuvée,
une copie complète vérifiée et une décision explicite sur leur retrait de
l'arbre Git. Une copie temporaire dans `/tmp` n'est pas un archivage durable.
L'autre possibilité est une exception de stockage Git expressément assumée ;
le seul reçu documentaire de promotion ne suffit pas à inventer cette exception.

Exemple pour une future capture privée, après rétablissement de la source :

```bash
python3 -B _meta/preserve_native_archive.py build \
  --source-root '/chemin/source.scriv' \
  --archive .local-preservation/native-source-nouvelle-capture.zip \
  --receipt _meta/NATIVE-ARCHIVE-LOCAL-NOUVELLE-CAPTURE.json
```

Utiliser un reçu neuf ; aucun reçu immuable ni archive existante n'est écrasé.
Les paramètres par défaut de vérification conservent l'accès à l'archive
historique, avec ses limites désormais explicites.

## Intégration et points encore nécessaires

Les tests couvrent l'omission de checksum, l'inventaire source, la limite
d'une vérification sans source, le refus d'une capture versionnable, les erreurs
d'accès, les liens symboliques parents et l'absence du répertoire Data.
Les données historiques et les œuvres ne sont pas modifiées.
Les 67 tests passent. La revue indépendante du correctif au commit
`dd70a18652d2a9d965a82fdf8e44706cdb3abcac` ne relève plus de défaut ; elle
confirme séparément que le P1 de stockage existant et l'accès source 2026
restent ouverts. Cette attestation documentaire ne vaut pas autorisation de fusion.

La règle locale de publication conserve ses étapes : lot audité, validation
explicite, PR dédiée, validation de fusion. Ce lot doit être revu séparément
des 1 447 matières locales tant que l'accès à Documents n'est pas rétabli.
Il ne promeut pas ces matières et ne réactive pas *Le Flocon* par inférence.

Minimum restant : rétablir la lecture des deux dossiers connus dans Documents
(clone isolé et paquet Scrivener 2026), puis comparer la consolidation locale
au main actuel ; choisir le lieu privé durable avant tout retrait des exports
déjà intégrés ; valider la PR précise et son SHA avant une fusion si ce gate
n'est pas déjà couvert explicitement. Aucun tri de 164 variantes n'est demandé.
