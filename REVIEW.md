# Hooked v2.5.0 review notes

This version adds [a short-form writing exercise](STORY_ROOM.md), integrates the selected treatment into the existing film record and adds [mode-aware screening](SCREENING.md). Run `python -m unittest -v` for local regression checks. The fixture tests cover duration boundaries, late audio, rotation, sound requirements, incomplete intervals and a synthetic video decode. These tests do not establish audience response or screen a production film. The photo booth exercise remains a paper example.

## Historical v2.3 smooth-editing revision

Status: **Historical release**, 2026-10-24. v2.3 is available on main and the previous review branch. The completed Christmas film stays unchanged. No new film generated for this revision; creative improvements require future playback evidence.

## What v2 changes

| Prior failure | v2 requirement | Evidence needed before claiming success |
|---|---|---|
| Hook danger resolves immediately and does not carry the film | Opening question must connect causally to the central outcome | Premise comparison and complete rough sequence |
| Blocked chimney still has an obvious front-door solution | Challenge easy alternatives before selecting the premise | Recorded alternatives/costs or a revised main problem |
| Attractive bar image mistaken for understood obstacle | Required viewer information, demonstrated consequence, readable response | Timed playback and actual comprehension evidence |
| Narration silently omitted | Current Santa script and rough/final edit must contain narration | Exact lines, consistent voice route, recorded timing, listening review |
| Generated scenes retained at near-uniform lengths | Source length and edited length separate; each retained interval has a job | Actual performance review and tighter-cut comparison where uncertain |
| A paper read substituted for an animatic | Explicit PAPER ONLY versus ROUGH PLAYBACK status | Identifiable playable rough artifact or clearly pending review |
| Self-review treated as audience validation | Separate internal judgment from fresh-viewer evidence | Actual unprompted responses, or comprehension PROVISIONAL |
| Export success treated as creative completion | Creative, technical, and release decisions separate | Exact export review, measured metadata, distinct publication authorization |
| Clear but ordinary visuals treated as engaging | Required visual-development package, distinct openings, memorable visual idea, progression, panel-level interest and anticipation, and visual payoff | Annotated concepts/storyboard plus actual phone-size rough playback; audience preference provisional without fresh viewers |
| No systematic learning from release | Compare appeal, attention, satisfaction, and sharing | Authorized platform results with baseline and uncertainty |

## The production path

1. Define audience and emotional promise.
2. Compare different premise/opening/payoff combinations and reject weak ones.
3. Map what viewers know, expect, and still want answered through the story.
4. Write the complete timed picture-and-sound script.
5. Complete VISUAL_DEVELOPMENT.md: compare three distinct visual opening designs, select two for rough playback, define memorable imagery and visual progression, annotate each storyboard panel, and plan a picture-led payoff; maintain voice/performance/continuity.
6. Compare opening variants in a complete rough sequence; gather fresh-viewer feedback when available/authorized.
7. Present the development package for review by default; generate polished footage only within authorization.
8. Edit actual performances, then separately review creative execution and technical export requirements.
9. Deliver a review version; publish only when authorized and learn from real audience results.

## Paper stress test performed for this draft

Method: applied the written v2 decisions to the following hypothetical inputs. These are the producer's explicit rule-based development judgments, not external viewers, measured retention, or rendered-film tests.

| Input case | Result from applying v2 | Why |
|---|---|---|
| Blocked chimney, freely available front door, no other dilemma | REVISE at premise selection | Easy alternative removes the intended central uncertainty |
| Spectacular gift catch resolves in opening; unrelated problem follows | REVISE unless causal handoff is established | First-frame danger alone does not sustain the main promise |
| Narrator calls an entrance blocked; pictures never demonstrate why | REVISE staging; comprehension remains PROVISIONAL | Prose intention cannot establish visual clarity |
| Narration requested, only character dialogue is planned | REVISE before polished footage | Required sound deliverable is missing |
| Five-second clips retained because that is their generated duration | Require actual-performance review; pacing PROVISIONAL | Length alone is neither a pass nor a fail; meaningful development must justify retention |
| New magic power solves the climax without setup | REVISE | Ending is unsupported by established cause |
| In romance, speaking is physically easy but admission risks rejection | May continue PROVISIONALLY | Meaningful emotional uncertainty can remain despite an easy physical action |
| No fresh viewer, autonomous production already authorized | Continue provisionally with limitation stated | Permission is not audience validation; no invented test responses |
| Export plays and is 51 seconds, but agent cannot hear it | Technical runtime can be supported; sound/creative review PENDING | Metadata cannot approve narration, natural delivery, mix, or suspense |
| Opening variants differ only in color adjectives | REVISE visual concepts | Does not provide distinct staging, reveal, scale, viewpoint, or relationship |
| Beautiful images repeat the same fact without change | REVISE panels/edit; attraction claims PROVISIONAL | Polish alone does not establish sequence development |
| Narration supplies all action while pictures remain decorative | REVISE visual evidence and picture/sound relationship | Essential events need readable action and consequences |
| Quiet close-up reveals a consequential decision | May continue PROVISIONALLY | Specific performance can create visual interest without spectacle or camera motion |
| Final image echoes the opening but changes no meaning | REVISE payoff relationship if it adds nothing | A visual callback alone does not establish emotional reward |
| Strong retention on a small unmatched audience sample | Exploratory result, no viral guarantee | Reach and response have alternative explanations and sample limitations |

These tests show the draft now explicitly catches the previous reasoning errors. They do not show that a future film will be compelling, that every failure will be caught in practice, or that any film will go viral.

## Required film-development review package

Before a default production run proceeds, present the selected premise and rejected alternatives; clear central question and payoff; obvious-solution findings; complete timed narration/dialogue/picture script; viewer information map; three distinct visual opening concepts and selection reasons; story-specific memorable visual idea; progression map; panel-level interest/anticipation answers; visual payoff/setup; storyboard/opening comparison; rough playback status and findings; fresh-viewer results or SELF-REVIEW ONLY; and proposed fixes/remaining uncertainties. The user reviews a concrete film plan rather than a general promise.

## What remained untested at the original v2 draft

- v2 timed animatic execution in the current browser tools.
- A consistent narrator workflow and full listening review in VideoExpress.
- Fresh-viewer comprehension, emotional investment, and payoff satisfaction.
- A complete v2-generated film and its audience performance.

Review focus: does this process give enough evidence before spending on polished footage, respect narration and pacing requirements, remain practical across genres/styles, and prevent assumptions from being labeled successful execution? Source support and limits are in [RESEARCH.md](RESEARCH.md).

## v2.2 performance and finish revision — 2026-10-24

Added PERFORMANCE_AND_FINISH.md and connected it to the controlling workflow, visual development, prompts, adapter, tests, and production record. The prior version specified desired qualities without enough execution evidence. Required additions are directed opening narration comparisons and a timed full delivery; acting/design references; phrase-to-picture timing; every-join records and playback; a dedicated pacing pass; a representative finished two-shot method test before bulk generation; and actual mix/color/motion review before creative approval.

Document-level cases reviewed for this revision:
- Intelligible but flat narration: consistency alone is insufficient; compare actual opening performances and direct the complete delivery.
- Matching boundary stills but an awkward moving cut: inspect the join in normal-speed sound-on context.
- A five-second source with idle remainder: retain only developing action/meaning; compare a tighter cut when a stall is found.
- Polished image with drifting face or floating gift: inspect motion and repair the material defect.
- Correct words with an early solution reveal: inspect timed phrase/picture evidence and restore the intended uncertainty.
- Two attractive isolated shots with an untested narrator or join: complete the integrated representative method sample before bulk footage.
- Autonomous authorization with unavailable sample playback: development may continue, but bulk polished generation remains pending.
- Intentionally unnarrated comedy or graphic animation: narrator fields may be N/A; retain performance, story, timing, continuity, and finish checks appropriate to the medium.

At the time of the v2.2 document revision, these were documentation-level rule checks, not executed audiovisual trials or fresh-viewer tests; no film or quality sample had yet been produced under that revision. Disney-quality craft remains the requested benchmark, not demonstrated equivalence.

## v2.3: what the completed film exposed

The user judged the completed Christmas edit acceptable but a little too choppy. Its actual local edit ledger contains nonuniform shot retiming, linked silence removal from sound and picture, and a cropped continuation cut. Those facts support investigating interrupted motion and compressed rhythm; they do not establish which boundary caused the user's response without a new moving/sound-on comparison. No changes to that film are authorized for this revision.

The prior instructions already rejected universal cut intervals and requested per-join playback. More general language would not solve the execution gap. SMOOTH_EDITING.md now specifies a concrete order and disallowed shortcuts: independent speech cleanup, complete native-speed action assembly, event anchors rather than phrase-boundary matching, justified coverage and sound bridges, breathing-room comparison for rushed passages, caption clearance throughout motion, and continuous exact-export review. The two-shot test is retained and supplemented by a connected dramatic sequence; it is not multiplied into repeated auditions or new approvals for already accepted assets.

The new regression cases in STORY_TESTS.md are documentation-level rules. A future production must record actual outcomes before any smoothness claim. Technical decode and ASR do not supply that evidence. The default GitHub branch previously held v1 while the revised documents lived on workflow-v2-review; v2.3 makes the same current instructions accessible from both paths and keeps the prior history recoverable.


## v2.4: general craft, controlled corrections and Gemini review — 2026-11-22

Iterative film production exposed recurring problems beyond cut rhythm: plausible connected motion, persistent character/set/prop state, contained and style-matched effects, literal picture/speech timing, silent visible actions, competing effects over narration, and regressions introduced by new processing. FILM_CRAFT_AND_REVISIONS.md turns those experiences into general decisions across genres rather than prescribing one seasonal film's staging or voice.

GEMINI_REVIEW.md adds a practical second-review loop: authorized exact-export upload, independent timecoded diagnostic, focused recheck with offsets, producer verification of disputed observations, repair and actual new-artifact review. In production, some Gemini requests stalled; a fresh short-clip review later returned useful findings, and a replacement received a more favorable sampled diagnostic. This demonstrates a supplementary diagnostic route, not reliable success for every request, validated audience response, or uninterrupted real-time audiovisual viewing. AI-reported timing and defects can be wrong and must be investigated.

The new STORY_TESTS cases and document link/content checks are documentation-level regression checks. User approval of a particular film and local technical comparisons do not certify the entire workflow. Keep complete normal-speed sound-on review, sampled AI analysis, measured technical properties and actual audience feedback separate. This repository update generates or publishes no film and preserves prior Git history.
