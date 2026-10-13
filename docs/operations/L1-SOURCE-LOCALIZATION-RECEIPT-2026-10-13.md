# L1 — Reçu de localisation de sources

**Statut :** `PARTIAL_LOCALIZATION`  
**Date :** 2026-10-13  
**Portée :** localisation, empreintes et frontières de preuve uniquement.  
**Interdit :** aucune lecture narrative, édition de prose, inférence d’avancement créatif ou assimilation d’une représentation courante à une source primaire historique.

## 1. Référentiel de contrôle

| Élément | Référence immuable | Rôle |
|---|---|---|
| Fact sheet transverse | [`yj000018/YOS@cda5f552f166e2494253b3b22d8114a849b8e7d3` — PROJECT-FACT-SHEET-v0.1.md](https://github.com/yj000018/YOS/blob/cda5f552f166e2494253b3b22d8114a849b8e7d3/ontology/projects/YW-000404-LUDIVINE/PROJECT-FACT-SHEET-v0.1.md) | Définit E-LUD-01…05 et exige la localisation exacte des objets/hashes. |
| Corpus courant | `yj000018/LUDIVINE@a0d0726bb4dc9c8246606c6967626b366f9b4d3e` | Révision scellée observée pour les candidats ci-dessous. |
| Baseline PMO | [ADR-0002](../decisions/ADR-0002-PMO-NAVIGATION-PILOT.md) ; [PMO Cockpit](PMO-COCKPIT.md) | Définit la frontière L1 `BLOQUÉ_LOCALISATION_PRIMAIRE`. |

## 2. Candidats localisés — représentation active L1

| ID | Objet | Locator immuable | SHA-256 du contenu | Classe / usage permis |
|---|---|---|---|---|
| L1-LOC-01 | `Le Flocon.md` | [`LUDIVINE@a0d0726` — path](https://github.com/yj000018/LUDIVINE/blob/a0d0726bb4dc9c8246606c6967626b366f9b4d3e/---%20LUDIVINE%20---/EAU/HISTOIRES%20%28EAU%29/A.%20PARATEXTE%20%E2%80%94%20OUVERTURE/LA%20RENCONTRE%20%28Introduction%29/Le%20Flocon/Le%20Flocon.md) | `28101f4a47ece16a3518467756867bb9b9ece348c48989a64befdd51dd2d53fa` | Représentation active candidate ; localisation et métadonnées seulement. |
| L1-LOC-02 | `_Le Flocon.md` | [`LUDIVINE@a0d0726` — path](https://github.com/yj000018/LUDIVINE/blob/a0d0726bb4dc9c8246606c6967626b366f9b4d3e/---%20LUDIVINE%20---/EAU/HISTOIRES%20%28EAU%29/A.%20PARATEXTE%20%E2%80%94%20OUVERTURE/LA%20RENCONTRE%20%28Introduction%29/Le%20Flocon/_Le%20Flocon.md) | `c839b65194625d44b04fa419ab895dbbb4a68f3ee5f0163da6e05e2d21cb7983` | Représentation active candidate ; localisation et métadonnées seulement. |
| L1-LOC-03 | `_EAU.md` | [`LUDIVINE@a0d0726` — path](https://github.com/yj000018/LUDIVINE/blob/a0d0726bb4dc9c8246606c6967626b366f9b4d3e/---%20LUDIVINE%20---/EAU/_EAU.md) | `65e996259422571331ae071eef95d8a2f986b4b04e4d13c3294ca08a7a6be164` | Représentation active de structure EAU ; pas de statut éditorial déductible. |

## 3. Correspondance aux sources primaires historiques

| Source de la fact sheet | État au 2026-10-13 | Raison |
|---|---|---|
| E-LUD-01 — document de naissance, 2012-03-11 | `NON_LOCALISÉE` | Aucun objet d’origine, hash ou chaîne de provenance démontré. |
| E-LUD-02 — premier récit de mission, 2012-06-21 | `NON_LOCALISÉE` | Aucun objet d’origine, hash ou chaîne de provenance démontré. |
| E-LUD-03 — formulaire *Crystal d’Étoile*, 2014-08-06 | `NON_LOCALISÉE` | Aucun objet d’origine, hash ou chaîne de provenance démontré. |
| E-LUD-04 — manuscrit EAU, version 2014-10-31 | `NON_LOCALISÉE` | Les candidats EAU ci-dessus ne prouvent ni la date ni l’identité de cette version historique. |
| E-LUD-05 — vue d’ensemble/ledger 2026 | `NON_LOCALISÉE` | Le document primaire exact et son locator restent à établir. |

## 4. Delta d’acquisition

- **Nouveau :** trois locators immuables de représentation active L1, avec empreintes SHA-256 de contenu.
- **Non acquis :** toute prose, tout export privé, tout verbatim et toute déduction créative.
- **État de `SRC-PMO-11` :** `PARTIAL_LOCALIZATION` uniquement ; le mapping E-LUD-01…05 de `SRC-PMO-06` reste entièrement ouvert.
- **Statut L1 :** `BLOQUÉ_LOCALISATION_PRIMAIRE` maintenu. La réception de candidats contemporains n’autorise pas l’inspection narrative ni les gates D1/D2/D3.

## 5. Prochain gate admissible

Localiser, pour au moins l’objet E-LUD-04, la source primaire ou une chaîne de provenance démontrée vers elle : `objet d’origine → locator stable → hash/commit ou reçu équivalent → politique de conservation → correspondance justifiée`.

Toute réconciliation ultérieure doit ajouter de la preuve ; elle ne doit ni modifier les candidats ci-dessus ni masquer leur statut de représentation.
