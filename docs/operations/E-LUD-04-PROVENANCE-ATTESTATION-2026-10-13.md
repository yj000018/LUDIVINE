# E-LUD-04 — Attestation de provenance par le détenteur d’autorité

**Statut :** `OWNER_PROVENANCE_ATTESTED`
**Date :** 2026-10-13
**Classe de preuve :** attestation de provenance par Yannick — détenteur d’autorité du projet.
**Portée :** établir une chaîne de conservation autorisée pour `E-LUD-04`, sans reconstituer, lire, copier ou comparer le contenu créatif.

## 1. Objet attesté

| Champ | Valeur |
|---|---|
| Source historique référencée | `E-LUD-04` — *Ludivine EAU.pdf*, version 2014-10-31 |
| Attestation d’autorité | Le vault Git EAU est l’export et la conservation autorisés de cet objet primaire historique, même si le PDF binaire d’origine n’est pas présent ni identique dans Git. |
| Auteur de l’attestation | Yannick — détenteur d’autorité du projet Ludivine |
| Référence de l’attestation | Instruction explicite dans la session Manus `CrEH5fNNu7NEnZbh74ZY4v`, le 2026-10-13 |
| Locator de conservation attesté | [`yj000018/LUDIVINE@166f595` — arbre `--- LUDIVINE ---/EAU`](https://github.com/yj000018/LUDIVINE/tree/166f595b0c2ca47e28e59afccd41e1b2512d2955/---%20LUDIVINE%20---/EAU) |
| Empreinte Git de l’arbre EAU | `90ccc78c17389a2590adf120bfda7c21a1965bfb` |

## 2. Ce que l’attestation établit

- La relation de provenance `E-LUD-04 → export/conservation autorisée → arbre Git EAU` est établie par le détenteur d’autorité.
- L’absence du fichier binaire `Ludivine EAU.pdf` et d’un hash du PDF d’origine n’invalide pas cette chaîne de conservation attestée.
- Les locators actifs déjà consignés dans le reçu L1 peuvent désormais être situés dans une conservation autorisée de la source E-LUD-04.

## 3. Ce que l’attestation n’établit pas

- Elle ne démontre pas une identité binaire, textuelle ou forensique entre le PDF 2014 et un fichier Git actuel.
- Elle ne requalifie pas les représentations actives comme fac-similés exacts du PDF original.
- Elle ne rend pas la provenance indépendante ou vérifiée par un tiers.
- Elle n’autorise ni ouverture de prose, ni lecture créative, ni modification de note, ni décision D1/D2/D3, ni rédaction.

## 4. Effet de gate

| Gate | État avant | État après | Limite durable |
|---|---|---|---|
| Mapping de provenance `E-LUD-04 → EAU Git` | `MANQUANT_LOCALISATION` | `OWNER_PROVENANCE_ATTESTED` | Attestation humaine ; pas de preuve binaire indépendante. |
| MB-02 / L1 — *Fin de Le Flocon* | `BLOQUÉ_LOCALISATION_PRIMAIRE` | `PROVENANCE_ATTESTED__CREATIVE_GATE_CLOSED` | Une autorisation créative séparée reste obligatoire. |
| D1/D2/D3 | non ouvert | non ouvert | Aucun choix d’auteur n’est déduit de l’attestation. |

## 5. Chaîne de preuve

```text
E-LUD-04 — Ludivine EAU.pdf (2014-10-31)
  └─ attestation de provenance par Yannick (2026-10-13)
       └─ yj000018/LUDIVINE@166f595
            └─ --- LUDIVINE ---/EAU
                 └─ tree Git 90ccc78c17389a2590adf120bfda7c21a1965bfb
```

## 6. Liens et reprise

| Direction | Référence |
|---|---|
| Contrôle antérieur | [Contrôle de localisation E-LUD-04](E-LUD-04-LOCALIZATION-CHECK-2026-10-13.md) — résultat négatif de métadonnées, conservé sans réécriture. |
| Candidats L1 | [Reçu de localisation L1](L1-SOURCE-LOCALIZATION-RECEIPT-2026-10-13.md) — locators et empreintes, sans lecture narrative. |
| Gouvernance | [PMO Cockpit](PMO-COCKPIT.md) ; [Source Index](SOURCE-INDEX.md). |
| Fiche de session | [Attestation de provenance](SESSION-FACT-SHEETS/2026-10-13--E-LUD-04--owner-provenance-attestation.md). |

> Cette attestation est une preuve d’autorité et de conservation. Elle ne contient aucun verbatim, aucune prose créative et n’emporte aucune autorisation créative implicite.
