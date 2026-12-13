---
title: "Spiritual Solarpunk — AI Studio and Launch Roadmap"
tags: [type/business, element/universel, status/draft, lang/fr, maturity/3]
type: business
element: UNIVERSEL
status: draft
maturity: 3
priority: high
updated: 2026-12-13
---
# AI studio and launch roadmap v0.1

## 1. Operating model
Author is creative and spiritual authority; AI co-creates, proposes alternatives and executes approved production tasks. Separate world rules, story drafts and production artifacts from validated literary canon. Review gates protect quality rather than creating bureaucracy.

Parallel lanes:
- **Story room**: generate 10 premises, write 3 alternatives for each selected story, critique for cliché and emotional depth. Human chooses.
- **Canon editor**: reconcile characters, elements, quotations and spoilers against original manuscript and validated Writer Studio nodes. No automatic promotion.
- **Art director**: generate character turnaround sheets, consistent costume and lighting references, reusable location boards, color and shot grammar.
- **Sound director**: original motifs, voices, ambience, subtitle timing, commercial-use checks.
- **Film operator**: animatic first, image-to-video/multishot generation, native or separate lip sync, assembly and exports.
- **QA and distribution**: check visual continuity, naturalness of dialogue, sound, rights, accessibility, platform metadata. No autonomous publication until approved.
The story room and visual/sound exploration can proceed concurrently after a shared brief. Use Y-OS as orchestration and Git for versioned decision/production records; avoid building a custom platform before a repeatable manual pipeline works.

## 2. Asset contract
Each film has an ID (e.g. LSW-S01-E001), script version, source mapping, character IDs, set IDs, style ID, shot list with seconds, shot prompts, reference assets, voice IDs/licensing, music provenance, model/version/settings, cost, takes, QA status and release metadata. Filenames stable; preserve approved assets with hashes and access-controlled storage. Large video assets belong in designated media storage with manifests, not ordinary Git blobs unless existing policy permits. Keep deliverable links and hashes in Git. Do not commit tokens, personal details, private URLs, credentials or account data.

State model: IDEA → DRAFT → AUTHOR_REVIEW → APPROVED_SCRIPT → ANIMATIC → RENDER → QA → APPROVED_RELEASE → PUBLISHED. On failure: return to specific gate; no blind regeneration. Store rejected takes as rejected, not canon. A provider job marked ready is not proof of artistic success.

## 3. Lean production ladder
L0: Free local animatic, 480p, 60–90s; original still images, camera pans/zooms, temporary synthetic voices, licensed/original score, subtitles. Validate script and emotional rhythm. Avoid claiming full animation or lip sync.
L1: 10–20s proof of shot/acting; test one or two expressive exchanges, continuity, no extra cost without approval.
L2: 30–60s multi-shot short; approved reference sheet, exact per-shot dialogue, locked audio, visual continuity.
L3: 3–5 minute short film with sound design, richer locations and deliberate story arc.
L4: episodic anthology and site/community, only once sustained quality is established.

Candidate tools: ChatGPT/Claude for co-writing; GPT Image or comparable for reference frames; Canva for boards/animatics/editing if entitlements permit; Seedance/Veo/Kling/MiniMax or other video models depending on real availability, rights, cost and continuity; ElevenLabs or original authorized voices; original generated or licensed music; FFmpeg/Remotion/DaVinci for assembly. Check model capabilities and terms at time of use. No tool vendor is canonical. No automatic paid generation.

Canva Education is a candidate resource to validate in the correct workspace. Earlier connector returned a paid-plan requirement. This does not establish the entitlement of another workspace. Test selected workspace, confirm available generation duration, AI limits and export rights, and review commercial-use terms. No account identifiers in project docs. Until verified, default to free local animatic workflow.

## 4. Shot-level pipeline
1. Draft exact dialogue and silent beats; read aloud with timing.
2. Create vertical composition and character/location reference sheets. No typography in clean source frames.
3. Generate a contact sheet, select shot continuity and lock identity/wardrobe/lighting.
4. Build animatic with scratch audio first; cut shots to performance, not vice versa.
5. Generate motion only for selected frames. Keep shots short, action singular, camera instructions explicit. Preserve reference/seed when available.
6. For dialogue, use native model audio if credible, or approved synthetic voice then lip-sync. Validate actual lines and speaker attribution.
7. Assemble, normalize dialogue, add ambience and score, subtitle in English and French, export clean master and captioned vertical version.
8. QA: identity, fingers/eyes/props, physics, spatial continuity, line accuracy, audio level, visual originality, emotional arc, no invented claims about technology, no unlicensed likeness.
9. Human approves release. Record export hash and platform IDs. Track performance without optimizing away the soul of the project.

## 5. Launch experiments
P0: compare three styles within solarpunk — Living City, Human Intimacy, Poetic Impossible — using different original stories, then optionally repeat the same script across styles to isolate visual effect. Produce 3 free animatics, select strongest based on human feedback. P1: animate a 10–20s dialogue proof. P2: publish a small batch (e.g. 6 shorts) only after approval. P3: review retention at first seconds, completion, saves/shares, meaningful comments, returning viewers, cost per accepted minute and production time. Record metrics, distinguish small-sample noise. No guaranteed viral performance.

Proposed first batch: City That Listens, Last Unanswered Question, Apology Repair Shop, Garden of Unchosen Futures, Night the Lights Went Out, Friend Who Needed No Advice. Balance dialogue-heavy, visual, comedic and contemplative stories.

## 6. Website and business architecture
Working website structure: Home (film-first, immediate promise); Watch (series and theme filters); World (map, locations, characters); About (fictional AI cinema and values); Books (author-approved publication status only); Community (opt-in reflection prompts); Support (optional); Contact/rights. Original identity, not a copied layout from JoyRender. Site can start as static, accessible, mobile-first and localized. Do not expose unpublished scripts or source corpus by default. Keep editorial newsletter opt-in with transparent privacy.

Potential revenue stages: free films first; voluntary support and memberships once viewers ask for more; books/art/music where rights are clear; aligned partnerships with disclosure; longer films or licenses. Distinguish gross from net, include provider costs and rights. No misleading monetization claims; check YouTube current AI/altered content, audience classification and partner rules before publication. No sponsorship is allowed to determine philosophical conclusions.

## 7. First 14-day work package (proposed, no schedule assumed)
D1: approve project direction and age/character approach; retrieve validated literary source anchors.
D2–3: parallel writing room (12 premises, 4 polished scripts), visual lane (three look tests), sonic lane (two motif tests).
D4–6: assemble three low-cost animatics; compare with explicit rubric.
D7: pick one pilot and a repeatable visual signature.
D8–10: one animated acting proof, only within approved credits/budget.
D11–12: final short, subtitles and QA.
D13–14: prepare unlisted screening, feedback and revised plan. Public release requires explicit approval.
No claim of active background execution. Delegate future work to Codex or another authorized operator through a scoped mandate with checkpoints and evidence.

## 8. Open questions and failure modes
- Original Ludivine age vs adult adaptation; approve character bible before animation.
- One world/brand vs separate anthology channel; names and domains not yet checked.
- Magical realism intensity vs plausible eco-future; test separate modes.
- Script and philosophy fidelity to original source; no automatic validation of AI-authored text.
- Character continuity, lip-sync and scene costs; avoid long videos before proof.
- Commercial asset rights, account entitlements and platform classifications; verify before spend/release.
- Public/private repository mismatch: resolve separately; no external publication of drafts without explicit destination/visibility confirmation.
- Risk of beautiful generic AI content: distinctive premise and human behavior outrank effects. Risk of preaching: dramatize competing choices. Risk of utopia-as-propaganda: show constraints, mistakes and plural perspectives.

## 9. P0 acceptance
Three distinct visual boards and three original animatics, a documented source/rights manifest, one user-selected pilot, a tested cost-free or approved-cost route, and a versioned production package. No claim of E2E automation, publication, confirmed commercial rights or validated book canon.
