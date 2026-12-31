# Story tests — evidence before confidence

Statuses: REVISE, PROVISIONAL, SUPPORTED, NOT APPLICABLE with reason. A paper rationale supports a development decision; only observed footage/playback supports execution claims. Audience comprehension requires actual viewer evidence. Do not manufacture a PASS to keep production moving.

## Premise tests

Apply the [story workshop](STORY_ROOM.md) to the existing comparison. Test each finalist with the last explanatory line removed on paper. Does the choice still register? Keep words that change our understanding or carry the payoff. Respect approved dialogue. For a silent design, remove the most conspicuous effect and check which action still explains the ending.

1. **Obvious answer:** List at least two plausible alternatives where applicable. Why not use the door, ask for help, wait, leave, or use an established power? If an easy solution remains and no other uncertainty matters, revise the premise. Account for alternatives naturally; do not stack arbitrary barriers.
2. **Why care:** Name a specific desire, relationship, responsibility, embarrassment, loss, or moral cost. Identify the behavior or situation establishing it. A cute design, generic sadness, or narration declaring high stakes is insufficient.
3. **Connected hook:** Put opening question and final answer side by side. Does the hook expose or cause the main problem? Catching a gift immediately cannot sustain “will it fall?” for the remainder. If the question changes, show the causal connection.
4. **Choice causes outcome:** Remove the protagonist's decisive action. Would the same ending happen? If yes, investigate passivity/coincidence. Deliberate helplessness in tragedy or satire can be appropriate if meaningful.
5. **Earned solution:** Identify where each essential rule, clue, skill, object, or relationship is established. Remove unintroduced rescue powers. A twist is optional; earned resolution is essential.
6. **Distinctive experience:** What particular dilemma, relationship, image, insight, or comic mechanism makes this more than “a character has a problem and succeeds”? This is editorial judgment, not a novelty score.
7. **Share/replay hypothesis:** Who might value sending it to whom, and why? Does a detail gain meaning on rewatch? Do not force a loop, withhold resolution, or add engagement bait to satisfy this question.

## Beat and edit tests

- **Information:** Can the relevant evidence be perceived at actual speed and size? Locate the image/audio that communicates it.
- **Uncertainty:** At each turn, what remains unresolved? Does narration, staging, or an early reveal accidentally answer it?
- **Consequence:** Does each attempt change choices or stakes? Remove interchangeable attempts and unrelated complications.
- **Deadline:** Is it established and consequential? If removing the clock changes nothing, it is decoration. A clock is not required.
- **Hold:** What develops during the pause? Changing emotion or anticipated sound can justify it; inert remainder cannot.
- **Cut:** Why here? Check information, rhythm, gaze, action phase, screen direction, prop state, and audio.
- **Sound:** Is requested narration present? Does picture complement rather than merely duplicate it? Speech intelligibility requires listening.
- **Ending:** Is the promised outcome answered, caused, and emotionally readable? Does the film continue past its strongest final moment without purpose?

## Visual-development tests

Apply [VISUAL_DEVELOPMENT.md](VISUAL_DEVELOPMENT.md) alongside script tests:
- Three opening concepts must differ in staging, reveal, viewpoint, scale, or relationship, not merely adjectives.
- Identify a specific memorable story image/action; a style label or saturated palette alone is insufficient.
- Trace visual progression through the script's turns. Repetition without new action, feeling, or information needs redesign.
- Locate picture-led evidence for essential events. Narration adds meaning instead of substituting for absent action.
- Identify the final visual payoff and its earlier setup; a literal callback is optional.
- Each panel must answer why it is worth looking at and why viewers want what follows; the last panel must justify satisfaction.
- Review actual phone-size images and full motion/sound sequences. Readability, visual attraction, story utility, and feasibility are separate findings.

A quiet, restrained panel can satisfy these tests. Spectacle, fast cutting, identical shot-size alternation, and constant movement are not mandatory. Results remain provisional when only self-reviewed.

## Performance and finish tests

Apply [PERFORMANCE_AND_FINISH.md](PERFORMANCE_AND_FINISH.md): actual opening delivery comparison; natural full spoken performance; expression/key-pose and color/light references; timed phrase/reveal/reaction relationship; every-cut playback; dedicated stall/rush review; material animation-defect repair; finished representative two-shot method test before bulk footage; complete exact-export picture/sound review. Use N/A with a reason for narrator-specific checks in intentionally unnarrated films.

A smooth join cannot pass from matching stills alone. An attractive face cannot pass acting without motion. A checked form cannot pass unheard narration. Missing method playback blocks bulk polished generation, not document development. These are craft acceptance rules, not evidence of audience preference or studio equivalence.

## Required evidence record

| Claim | Planned evidence | Actual evidence/location | Reviewer and method | Status | Specific repair |
|---|---|---|---|---|---|
| Viewer understands obstacle | Close view and failed attempt | Not yet observed | Paper self-review | PROVISIONAL | Test complete rough sequence |

Forbidden substitutes: “the prompt says it”; “the image is cinematic”; “export succeeded”; “I know what it means”; “there is a hook shot”; “runtime fits.” None alone proves audience experience.

## Decision

REVISE before generation if the chosen story has an unexplained easy solution, disconnected hook, missing required narration, incoherent causality, unearned payoff, or cannot fit intelligibly. If the rough sequence fails to communicate obstacle/payoff, return to script/staging. Unobservable execution stays PENDING/PROVISIONAL. User review is the default before polished generation; explicit autonomous authorization permits a provisional run, not false validation claims.

## Smooth-editing regression cases — v2.3

Apply [SMOOTH_EDITING.md](SMOOTH_EDITING.md). These are required decision cases; observed playback remains separate.

| Input | Required decision |
|---|---|
| Silence detector flags a gap while a character's hand is still moving | Do not linked-ripple-delete picture; listen to speech and preserve complete motion |
| Every shot is rescaled in time to fill a narrated slot | Reject automatic fit; restore native cadence, align key events, and change coverage or boundaries first |
| A useful four-second shot changes expression throughout | Retain if it serves the beat; no fixed cut interval |
| A slow five-second shot is inert after its purpose is readable | Trim or redesign the demonstrated stall; do not preserve dead air for smoothness |
| Adjacent sources reverse movement or prop ownership | Repair coverage/state; a dissolve does not establish continuity |
| Slight crop of the same shot is cut in only to add variety | Keep continuous or motivate a real reframing; inspect for a jump |
| Each image change also drops the room tone | Repair audio continuity with supported independent edits/bridges |
| A dissolve ghosts the hand making important contact | Prefer a clean matched cut or readable continuous action |
| The two-shot join works but the whole passage feels rushed | Review the connected dramatic sequence and compare a breathing-room version |
| A caption clears the face at the first frame but covers the kitten during the lift | Reposition for the entire motion and inspect every caption event |
| No normal-speed continuous listening/motion review is available | Keep creative smoothness PENDING; do not certify it from a script, ASR, metadata, or stills |


## Craft, correction and independent-review regression cases — v2.4

Apply [FILM_CRAFT_AND_REVISIONS.md](FILM_CRAFT_AND_REVISIONS.md) and [GEMINI_REVIEW.md](GEMINI_REVIEW.md). These are documentation-level decision cases, not executed film or audience tests.

| Input | Required decision |
|---|---|
| Beautiful vehicle shot has its load pulling the towing vehicle backward | Inspect functional order, connections and actual trajectory; redesign or repair the affected action |
| A room begins sliding after stabilization or depth processing | Compare with the approved source and repair/remove the demonstrated processing cause before regenerating good footage |
| A mechanism changes construction between opening and closing | Preserve architecture and action states across the sequence; a new prompt adjective cannot establish continuity |
| A fantasy object appears from the wrong source or disappears after arrival | Repair source/path/destination and persistent result; do not rely on narration to excuse missing causality |
| A painted scene receives glossy three-dimensional prop overlays | Match medium, perspective, lighting and occlusion or obtain appropriate coverage |
| Visible laughter or contact has a silent or implausible sound | Review the actual mix, add appropriate sound within scope and check perspective/intelligibility |
| The brief says no music but a generated clip includes a score | Remove/replace unintended music and inspect the resulting mix; do not treat ambience as compulsory score |
| The user approves the film and asks for one opening change | Protect approved material outside the affected range; reuse existing development evidence and verify preservation claims |
| Gemini says a crowd member vanished, but only a tighter crop shows fewer people | Inspect the trajectory and occlusion; distinguish offscreen coverage from in-frame disappearance |
| Gemini gives confident timestamps or claimed sampling rates without supporting evidence | Treat them as reported, approximate or unverified; inspect the actual excerpt and record a resolution |
| A review upload completed but no critique was returned | Record incomplete review, recover sensibly, and do not call the film reviewed |
| A focused excerpt passes sampled AI review | Record exactly that scope; complete exact-export normal-speed sound-on review stays separate and pending if unavailable |
| Compressed audio packets match after a splice | Report packet preservation only unless decoded PCM equality was independently checked |
