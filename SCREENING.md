# Review the film that actually plays

Use the same production record for development, the two-shot test and final review. The checks below consolidate existing requirements. Reference earlier findings rather than rewriting them. Keep creative approval, technical verification and permission to publish separate.

## Three viewings

1. **Pictures alone.** Mute and hide captions. Use a matching clean cut for burned-in titles and record the differences. Without consulting the script, describe the actor, action, object and result at the decisive beat. In dialogue films, check the physical information the image owes the viewer. A secret spoken aloud need not be visible.
2. **Sound alone.** Listen without the picture and write what you understood first. Then compare exact words, voices, timing, clipped endings and transitions against the selected performance. In a visual film listen for spatial continuity, contact and unwanted noise. A deliberately absent soundtrack is a justified exception. A missing requested voice is a defect.
3. **Together.** Watch the exact export continuously at normal speed. Check phone readability, sync, cuts, captions and closing reaction. Review both sides of each correction. Record method, version, actual intervals and defects. Gaps, samples and unavailable playback stay pending.

## 27 questions for the existing film record

For each group, cite a timecode or artifact, what actually happened, the decision and any repair. Keep planned and observed answers distinct. Use N/A with a reason when a technique is intentionally absent.

| Stage | Questions |
| --- | --- |
| Promise | 01 Who is this for? 02 What makes the first frame worth following? 03 Which final action answers the opening? |
| Character | 04 What is wanted? 05 Why does it matter to this person? 06 Why isn't the easy solution enough? |
| Progression | 07 What changes on each attempt? 08 Who knows what at the reveal? 09 Does the decisive choice cause the result? |
| Performance | 10 Are identity and acting consistent? 11 Are contact, weight and reaction legible? 12 Did the finished two-shot test prove the difficult join? |
| Picture | 13 Does the eye land on the right detail? 14 Do light, geography and prop states carry across cuts? 15 Does the final image gain meaning from its setup? |
| Sound | 16 Does the selected sound mode match the brief? 17 Are the approved words and performances intact? 18 Are effects, quiet and room tone motivated and intelligible? |
| Edit | 19 Are preparation and follow-through intact? 20 Does each hold earn its duration? 21 Are captions timed and clear at phone size? |
| Export | 22 Does the complete file decode? 23 Are aspect, orientation, duration and headroom correct? 24 Do all applicable playback records cover this exact version? |
| Handoff | 25 Are protected elements unchanged and retired defects absent? 26 Can the next session recover the right assets and unresolved issues? 27 Does the delivery label reflect actual evidence and authorization? |

## Optional local inspection

When an authorized local export is available, use Python 3.10+, FFmpeg and FFprobe. The helper runs offline. It creates no project, media or publication. Existing browser-based review remains available when a local file is unavailable. Keep the private record outside Git.

    python inspect_film.py start film.mp4 review-v1.json --mode narrated --ratio 9:16
    python inspect_film.py check film.mp4 review-v1.json

Modes are narrated, dialogue, visual and silent. Visual expects a soundtrack without required speech. Silent expects no audio stream. For an intentionally silent film with an encoded quiet track, use visual and check the actual track. Specify the brief's intended display ratio. Exact 60 seconds fails. Keep editing margin below it. The tool measures the longest reported container or stream end, accounts for sample aspect and quarter-turn rotation, and decodes the primary picture and any audio. Check other tracks, the delivery player's actual orientation, duration and edit behavior separately.

Start writes an unchecked record. Add distinct observations and a method to each applicable pass, then mark complete only after playback. Enter intervals_ms in integer milliseconds from zero to the ceiling of the measured duration, e.g. [[0,12000],[12000,32000]] for 32 seconds. Keep defects in open_issues until resolved and retested. Check repeats technical inspection, compares the file fingerprint and checks the coverage entries. It cannot certify playback, silence, intelligibility, artistic quality or approval. Preserve prior records. Any changed export needs a fresh review.
