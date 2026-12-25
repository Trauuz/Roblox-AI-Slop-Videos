---
name: make-town-video
description: Make a finished vertical "In this town..." Roblox-style story Short from an idea or a script, start to finish (script, characters, staging, voice, checks, render). Use when the user says "make a video", gives an "in this town / in this world" idea, pastes a script, or says "render it". Talks to the user like a beginner and does all the commands for them.
---

# Make a town story video

The user talks; you do the work. Keep them posted in short, friendly lines ("Writing the script...", "Now drawing
the video, this part takes a while"). Never show them JSON or code unless they ask.

## 0. Ready?

If `settings.json` is missing or a command says something isn't installed, use the `setup` skill first.

## 1. The story

- **They pasted a script:** use it word for word. Only change it if they ask. If a line names something the engine
  can't show (see step 3), tell them which line and suggest a small rewording.
- **They gave an idea:** write the script with the `town-story-scripts` skill. Show them the script (just the text,
  plus the title) and ask "Want me to make this, or change anything?" Wait for a yes.
- **They have nothing:** use `town-story-scripts` to pitch 3 ideas and let them pick.
- **Length:** Follow PROJECT_INSTRUCTIONS.md. Choose a natural runtime up to 150 seconds.
- Pick a short folder name: lowercase, underscores (`nose_grows`).

## 2. Start it

```
python make_video.py new <name> --text "<the whole script>"
python make_video.py cast
```

That makes `bounce/clips/<name>/` with `script.txt` and a starter `plan.json` (one beat per sentence).
Look at `assets/cast_lineup.jpg` to choose who plays whom. Ask the user only if they care ("Want to pick the
characters, or should I?"). Need someone who doesn't exist (a coach, a robot kid)? Use the `new-character` skill.

## 3. Stage it: write plan.json

Before the first video in a session, read:
1. `bounce/STORY_PIPELINE.md` (all rules: hooks, sets, props, verbs, checks): the whole file.
2. The docstring at the top of `bounce/tools/plan_story.py` (the plan.json format and every verb).
3. `examples/demo/plan.json` (a small working example).
4. [Cinematography and walking](cinematography.md) for shot examples, pacing, lighting
   and a tested clip-level walk and camera setup. Apply it to new scenes unless the user directs otherwise.

Then fill in every beat:
- `"cast"`: role -> character name (`{"leo": "red", "mia": "mia"}`).
- Each beat: `"set"` (the place the line names: school_front, school_hall, cafeteria, bedroom, driveway, park,
  playground, dining_room, doctor_office, north_pole, baseplate, ...), `"place"` (where everyone stands:
  `[x, y, yaw]`, yaw 0 faces the camera), `"do"` (actions on words: `"at": "w3"` = the 4th word of that beat).
- **Beat 1 is the hook:** the rule happening with big motion from the first frame (run, fall, crash, crowd...).
- Every object, place and action a line names must be on screen (props, `hold`, verbs). See STORY_PIPELINE.
- **Plan the camera around what the audience learns.** For each shot name the subject, the change
  the viewer should notice, and the action that motivates the cut. Use explicit `"shots"` for travel,
  exchanges, physical jokes and reveals. Start at 0. Save automatic coverage for simple incidental action.
  Use a moving close view to establish the emotion, open out to show relationships and rise only when
  the surroundings explain the stakes. Choose a different opening if the premise needs it.
- **Follow the action.** Keep faces above the captions, hold screen direction and let landmarks move
  behind the cast. Track backward at walking speed. Let the characters supply the bounce. Start with
  0.7–1.3 s per conversational angle. Cut faster for a physical detail, slower for a geography reveal.
  Cut from a cause to the person who notices, then show what they do about it.
- **Keep people walking through cuts.** Use a single beat with multiple shots for an uninterrupted path.
  For sustained walking apply the clip-level nine-frame step in the guide. Stagger the walkers' footfalls,
  leave room for arm swings and keep them moving through dialogue. Give each listener a glance or small
  reaction while their feet continue on course. Use the brisk gait for quick entrances.
- Busy places get extras automatically; `"life": [walkers, groups]` changes it (`[0, 0]` = nobody).
- If no set fits a place in the script, you can build one (STORY_PIPELINE "Making and keeping new sets"), or pick
  the closest set. Tell the user which.

- Keep `"caption_style": "phrase"` at the top of new plans. Preserve existing styles on revisions.
- Mark direct dialogue with `speak` using exact word ranges. Follow STORY_PIPELINE “Dialogue and reveals”.
  Give the listener a timed blink, head turn or expression change. Keep narration off the characters’ mouths.
- **Light for continuity.** Outdoors, use low warm side light, cool fill and long shadows for early or
  late daylight. Keep light direction consistent across cuts. At night, separate faces from dark
  backgrounds with local light and warm accents. Use room_warm or room_night in bedrooms.
  Carry positions, costumes, props and expressions across cuts. Give recurring characters a distinct gesture.

## 4. Voice

```
python make_video.py voice <name> --target <seconds>
```

Uses the voice in settings.json (free Microsoft voice by default; falls back to free Kokoro if that fails).
`--target` uses the chosen story duration. Verify the narration timing and final MP4 duration with ffprobe.
If either exceeds 150 seconds, tighten the edit and recheck. Get permission before changing user-supplied text.
If the user recorded their own voice, put it at
`bounce/clips/<name>/audio/vo_raw.mp3` first; it always wins. `--redo` makes a fresh voice after a script change.

Once word timings exist, align cuts to the actual words and foot plants. Recheck travel distance,
beat indices and the length of the opening reveal. A short voice line may need a simpler camera move.

## 5. Check and fix (repeat until 0 problems)

```
python make_video.py check <name>
```

Check movement for **every character, extra, animal, mount and vehicle**, including custom Blender
animation. Follow [Movement checks](cinematography.md#movement-checks) before final rendering.
For each moving subject compare the intended path, facing, gait and stopping point. The TRAVEL
check covers standard forward walking and running. For custom rigs, check final world transforms
after all animation overrides. Keep intentional side steps, backing up and stationary actions distinct.

Fix **every** problem it lists in plan.json, then run it again. What the tags mean and how to fix each is in
STORY_PIPELINE section 5 (PICTURE, BACK, BLOCK, INSIDE, EDGE, TINY, CLIP, HOOK). Typical fixes: turn people to face
the camera, move them apart, give a shot a different `az` or size, fewer extras (`life`).

## 6. Preview and look

Tell the user: "Making a quick preview so I can check how it looks (a minute or two)."

```
python make_video.py preview <name>
```

Then **look at the contact sheets yourself**: `bounce/clips/<name>/sheet_01.jpg`, `sheet_02.jpg`, ... (one row = a
few seconds). Check: the right place for each line, faces visible, nobody tiny or cut off, no camera inside a wall,
the hook moves. Fix what's wrong in plan.json, then check + preview again. One or two rounds is normal.

Review each moving subject at the start, in motion, through turns and at the stop. Watch at normal
speed and inspect consecutive frames over two steps and both sides of each cut. For mounts check
hoof contact and saddle alignment. If the camera hides the path, verify from a fixed side or overhead
view. Fix unintended sliding or sideways travel and recheck the affected shots before final rendering.
Check the planted shoe against the ground, opposite arm swing, staggered steps and consistent travel.
Check the widest formation for cropped shoulders and the closest view for faces behind captions.
Watch the horizon for footfall jitter. Fix sliding, early stops or a reset to standing between lines.
Compare matched light and shadow direction, face detail and the visibility of the action at night.

Review the opening, each clue and the final reveal at phone size with sound off. Inspect adjacent frames
around dialogue to confirm that only the speaker's mouth moves and the listener reacts on cue. Check that
highlights track the words, faces retain detail, clues clear the captions and the ending pays off the setup.
Re-stage and preview any unclear moment even if the automatic checks pass.

You can offer the preview to the user too: `bounce/clips/<name>/out.mp4` (small, quick quality).

## 7. Final

Tell the user: "Now drawing the full-quality video. This is the slow part: roughly 5-30 minutes depending on the
length and your computer. I'll tell you when it's done."

```
python make_video.py final <name>
```

Run it in the background if you can. If the computer struggles, set `"render_jobs": 1` in settings.json.

## 8. Done!

- Tell them the file: `bounce/clips/<name>/out.mp4` (1080x1920, ready for YouTube Shorts / TikTok). Open the
  folder for them if you can.
- Say what you checked (the pictures) and what you could not (you can't hear it): ask them to listen to the voice.
- **Music (optional):** without a music file, a soft background bed is made automatically. For real music: free
  instrumental tracks from the YouTube Audio Library (studio.youtube.com -> Audio library) or pixabay.com/music.
  Save it as `bounce/clips/<name>/audio/music.mp3` (no singing!), then run `python make_video.py post <name>` (a
  few seconds; it only redoes the sound and captions).
- Want changes? Small sound/caption changes: `post`. Picture changes: edit plan.json, `check`, then `final` again.
