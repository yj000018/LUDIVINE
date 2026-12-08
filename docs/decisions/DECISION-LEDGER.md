# Durable decision ledger — Ludivine

## D-LUD-CANON-CI-01 — Vérification du canon en mode indicatif

Status: accepted, 2026-12-08.
Decision owner: Yannick (réponse « 1o2indic3md », session Writer Studio du 2026-12-08, option 2 « indicatif »).

Le workflow `.github/workflows/canon-check.yml` lance `tools/canon_check.py` du dépôt `yj000018/writer-studio` (branche `main`) sur `canon/` à chaque pull request qui touche `canon/**` et à chaque poussée sur `main` qui le touche. Le contrôle est indicatif : un échec apparaît dans la pull request mais ne bloque pas la fusion (`continue-on-error: true`).

Authority boundary: le vérificateur contrôle la forme des nœuds (frontmatter, statuts, provenance, sections « Proposition »). Il ne valide pas le fond ; un PASS ne vaut pas approbation de l'auteur, et toute fusion reste soumise à son accord explicite.
Rationale: attraper tôt les défauts de nœuds sans bloquer le travail tant que l'outil est jeune.
Alternatives: contrôle bloquant (écarté pour l'instant), aucun contrôle automatique.
Consequences: passer en bloquant demandera une nouvelle décision datée qui retire `continue-on-error`.
Evidence: pull request yj000018/LUDIVINE#16 ; ADR-0003 (canon Writer Studio, apporté par la pull request #15).
Rollback: supprimer le workflow ou le remplacer par une décision contraire datée.

## D-LUD-PMO-AUTONOMY-01 — Autonomie PMO bornée avec gates durs

Statut : accepté par Yannick le 2026-10-15, sur instruction « full autonomy » pour le plan long-run.

Propriétaire de la décision : Yannick. Opérateur d’exécution : tout opérateur autorisé appliquant le [runbook d’autonomie PMO](../operations/PMO-AUTONOMY-RUNBOOK-v0.1.md).

Décision : activer une autonomie PMO `FULL_AUTONOMY_WITH_HARD_GATES` limitée aux actions 🟢 / 🟠 réversibles, metadata-only et vérifiables. Chaque action exige un trigger admissible, un preflight, un reçu et une réconciliation des surfaces concernées.

Limites d’autorité : aucun accès à la prose ou au payload brut, OCR, mapping sémantique, mutation de vault, décision d’auteur D1/D2/D3, publication, contact externe ou réactivation automatique du parking. L1/EAU demeure `CREATIVE_GATE_CLOSED`; toute action 🔴 requiert une autorisation humaine distincte.

Mécanisme de révocation : une nouvelle décision datée marquée `superseded` désactive immédiatement l’exécution autonome et rétablit `PARKED__NO_AUTOMATIC_REACTIVATION`; les reçus et l’historique Git sont conservés.

Preuves : [PR #13](https://github.com/yj000018/LUDIVINE/pull/13) ; le [runbook promu](../operations/PMO-AUTONOMY-RUNBOOK-v0.1.md) et le [préflight](../operations/PMO-AUTONOMY-PREFLIGHT-RECEIPT-2026-10-15.md) sont présents à [`main@db99960707b6bdb8180e90c2c4370547d125a9ca`](https://github.com/yj000018/LUDIVINE/commit/db99960707b6bdb8180e90c2c4370547d125a9ca). Le [reçu de promotion](../operations/PMO-AUTONOMY-MAIN-PROMOTION-RECEIPT-2026-10-15.md) est créé par le présent [PR #14](https://github.com/yj000018/LUDIVINE/pull/14), au commit initial [`LUDIVINE@c590a359f701f29613c752617b12a94b15ae7330`](https://github.com/yj000018/LUDIVINE/commit/c590a359f701f29613c752617b12a94b15ae7330).


## D-LUD-E04-PROV-01 — Attestation de conservation autorisée d’E-LUD-04

Status: accepted by Yannick on 2026-10-13.
Decision owner: Yannick.

The Git EAU vault in `yj000018/LUDIVINE` is accepted as the authorized export and preservation of `E-LUD-04` (*Ludivine EAU.pdf*, version 2014-10-31), even though the original PDF binary is absent and no binary identity is claimed.

Authority boundary: this is an owner provenance attestation, not an independent forensic validation. It authorizes neither creative reading nor prose generation, note editing, D1/D2/D3 author decisions, publication, or source replacement.

Evidence: [attestation receipt](../operations/E-LUD-04-PROVENANCE-ATTESTATION-2026-10-13.md), [session fact sheet](../operations/SESSION-FACT-SHEETS/2026-10-13--E-LUD-04--owner-provenance-attestation.md), and immutable Git locator `LUDIVINE@166f595` / EAU tree `90ccc78c17389a2590adf120bfda7c21a1965bfb`.

Consequence: `MB-02` is reclassified from `BLOQUÉ_LOCALISATION_PRIMAIRE` to `PROVENANCE_ATTESTED__CREATIVE_GATE_CLOSED`. A separate, explicit creative authorization remains required to inspect prose or open the author gate.

Rollback: supersede this decision with a dated contrary decision; do not erase the prior localization audit or rewrite Git history.

## WA-2026-10-01 — Common documentary entry contract

Status: accepted for the user-authorized Wave A navigation/metadata scope.
Decision owner: Yannick (Wave A instruction). Engineering and sole execution owner: Codex.

Expose README, PROJECT, AGENTS, a documentary map, observed architecture and CURRENT while preserving existing payload paths and Git history. Use explicit repository roles from the YOS crosswalk. No semantic identity merge, physical consolidation, repo rename or archive is decided here.

Authority boundary: Historical extraction counts are dated evidence, not freshly recounted current totals. Creative text is not rewritten by normalization.

Rationale: humans and agents need the same clear entry without reconstructing authority from historical README or source transcripts.
Alternatives: forced directory migration or blanket canon promotion — outside this scope.
Consequences: existing domain documents retain their provenance and acceptance status; missing classes stay explicit.
Evidence: the baseline commit in [CURRENT](../status/CURRENT.md), the [YOS standard](https://github.com/yj000018/YOS/blob/main/00_META/GITHUB-REPOSITORY-ARCHITECTURE-STANDARD-v1.md), and the per-repository remote receipt in the YOS Wave A audit.
Rollback: revert the Wave A commit; do not reset or rewrite history.
