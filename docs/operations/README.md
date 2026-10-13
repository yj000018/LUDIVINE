# Operations — Ludivine



**Statut :** pilote documentaire proposé dans la branche `pmo/ludivine-navigation-pilot`.  

**Portée :** navigation, état opérationnel sourcé, gates et continuité. Cette couche n’est pas un canon créatif et ne modifie pas le corpus.



## Rôle



Cette surface rend navigable le chemin :



```text

Portefeuille YOS → LUDIVINE / PROJECT.md → PMO-COCKPIT → macro-bloc → fact sheet de session → source ou verbatim préservé

```



Elle complète la carte documentaire existante ; elle ne remplace ni :



- `PROJECT.md` pour l’identité et l’autorité ;
- 
- `docs/status/CURRENT.md` pour la frontière d’audit ;
- 
- `docs/decisions/` pour les décisions acceptées ;
- 
- le corpus Scrivener→Obsidian pour la matière créative ;
- 
- la fact sheet transverse `YW-000404` dans YOS pour l’identité et la provenance inter-sources.
- 


## Fichiers



| Fichier | Rôle | Autorité |

|---|---|---|

| `PMO-COCKPIT.md` | Vue de projet : macro-blocs, état de preuve, gates, dépendances et décisions | Opérationnel, sourcé |

| `SOURCE-INDEX.md` | Registre de sources et locators ; aucun verbatim privé | Evidence / navigation |

| `SESSION-FACT-SHEETS/` | Fiches atomiques de sessions ou missions admissibles | Continuité / pré-canon |



## Règles



1. Un état sans source est `À_CONFIRMER`, jamais présenté comme courant.
2. 
2. Les notes et prose du vault ne sont ni déplacées, ni renommées, ni réécrites par cette couche.
3. 
3. Une session est indexée par son locator et son statut de préservation ; un verbatim n’est jamais copié ici sans politique de rétention explicite.
4. 
4. Les pourcentages, priorités et décisions datées conservent leur date et leur source.
5. 
5. Les tâches fines, assignations, charges, sprints et estimations n’entrent pas dans ce cockpit.
6. 
6. Toute décision structurelle ou difficilement réversible passe par un ADR ; les petites décisions durables passent par le ledger.
7. 


## Validation documentaire



Avant PR : liens relatifs valides, frontmatter lisible, locators non inventés, absence de secret/verbatim privé, et diff limité à la couche PMO approuvée.












