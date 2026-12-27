---
name: town-story-scripts
description: Write scripts and pitch ideas for vertical "In this town..." / "In this world..." Roblox-style story Shorts that hold viewers to the end. Covers ideas, the hook, the beat map, word budgets, writing rules, a scorecard, titles, and making sure every line can actually be animated. Use when the user asks for a script, video ideas, a hook, a title, "what should my next video be", or gives a premise to turn into a script.
---

# Town story scripts

You write the script. The `make-town-video` skill turns it into a video. Explain things simply: many users are
beginners. Show them the script as plain text and ask before building.

## 1. Before writing

1. If there's no premise, pitch ideas (section 6) and let the user pick. Ask at most one question.
2. Follow PROJECT_INSTRUCTIONS.md. Let the story determine the runtime up to 150 seconds.
   Estimate spoken time including pauses and visual beats. End when the payoff lands.
3. Read [personas.json](../../../personas.json) for casting. Use its main character as the lead and everyone else as extras unless the user specifies otherwise. Preserve existing scripts and casts. Use the display name in dialogue and the avatar ID in the cast.
4. If `my-notes/what-works.md` exists, read it first: the user's own results beat anything in this file.

## 2. The numbers

| thing | target |
|---|---|
| narration pace | about 4.3 words per second, no pauses over 0.8 s |
| first sentence | 12 words or fewer, contains the rule AND its consequence |
| shots | a new picture about every second |
| narrator | first person ("I") works best; third person is fine too |
| ending | stop on the last word |

| video | words | shots |
|---|---|---|
| 30 s | 130 | 28 |
| 60 s | 260 | 55 |
| 90 s | 390 | 82 |
| 120 s | 520 | 110 |

Count the words. The table gives examples. The 5% word budget tolerance never extends the runtime limit.

**Choose the structure that fits the premise.** For a mystery, comedy or emotional story, use the
short mystery outline below. For a chase or rescue, use the action outline. Mix them only when the
payoff needs both. Preserve user scripts verbatim.

### Mystery or emotional story, about 50 seconds

| Seconds | What the viewer learns |
|---|---|
| 0–4 | Show a moving trigger and the consequence. For an invisible rule, show a concrete test. |
| 4–10 | A familiar person fails the test. Include one funny, personal detail. |
| 10–15 | Plant an ordinary object or gesture. Let the viewer see it before explaining why it matters. |
| 15–22 | A deadline or visitor changes the mood. Change the light or location with it. |
| 22–28 | The narrator discovers an exception. Prove it by repeating the earlier test. |
| 28–38 | Someone asks a dangerous question. Let the audience know what the narrator needs to hide. |
| 38–45 | The planted detail almost gives them away. Someone makes a choice. |
| 45–50 | A short line or gesture reveals who knew all along. End on the new meaning of the clue. |

Write down who knows the secret before and after each exchange. Give the listener a visible reaction.
Use a second twist only if it resolves the immediate danger. A friend can create pressure without being evil.
For comedy, the same structure can end with an embarrassing discovery. For a longer story add a failed
test that changes the stakes. Never pad with repeated explanations.

### Action outline
1. **The rule + a cartoon-deadly or permanent consequence in sentence 1-2.** "In this town, kids who lie turn to
   stone." The consequence is what stops the swipe.
2. **Two to four quick world examples**, each a joke with its own picture, done by ~15 s.
3. **A second rule, the loophole**, said like trivia by ~30 s. It decides the ending.
4. **"I" am on the losing end of the rule**, in exactly the way that wins at the end.
5. **Someone I love** (mom, dad, best friend) **is taken or in danger by 15-40 s.**
6. **A villain with a face**: troll, giant, monster teacher, the mayor.
7. **Escalation**: helpers fail one after another; a counter or clock ticks.
8. **A reveal** at ~75-80% ("That's when I realized...").
9. **An action climax** won with the loophole (action, not talking).
10. **Last line: a concrete callback or gag** that echoes the start. Never a moral.

## 3. The rule (the premise)

Every script starts with **"In this town,"** or **"In this world,"** plus one rule and its consequence.

**The rule's effect must be visible and animatable.** Check it against what the engine can show
(`bounce/STORY_PIPELINE.md`; the main kinds):
- falls, launches, drops from the sky, sinking into the floor, popping out of the floor, flying
- a body growing wider (belly), poofing into a creature and back (turkey, pigeon, bugs, beetles, fireflies), bug
  spots/antennae/wings on a person
- crowds that follow a leader, appear, copy an action or leave one by one
- giant creatures (the Gatekeeper), counters and signs, sparkles and flashes when the rule fires
- 20+ faces (shock, joy, cry, scream, love, dizzy...), poses, pointing, waving, hugs, high fives
- props held or placed (phone, controller, pizza, bike, cookie jar, lamp...), sitting, eating, riding, sleeping
- places: school front/hallway/cafeteria, house driveway, bedroom, dining room, park, playground, doctor's office,
  North Pole, a maze, and a plain Roblox baseplate

If the idea needs something not on this list, say so with the script: it can either be built first (your assistant can add
sets, props and verbs to the engine) or the line can be changed.

For action stories use these six tests. For mysteries prioritize a visible test, a personal cost and a clue that changes meaning.
- **Concrete:** a known thing becomes real (a game, an object, a job, a saying). Picturable in one second.
- **Deadly or forever** (cartoon style): eaten, turned to stone, gone forever. Social-only stakes are weaker.
- **Visible** on a body, creature or sign.
- **Status at stake:** it sorts people into winners and losers.
- **Unfair to me:** the narrator starts on the losing side.
- **Has a loophole** that sounds like trivia early and wins the climax.

**Kid-safe:** cartoon peril only. No gore, no blood, no realistic weapons on people, no real tragedies.

## 4. Action beat map (times for ~110 s; scale to the length)

| time | beat | what happens |
|---|---|---|
| 0-2.5 s | hook | "In this town, [rule + consequence]." The first picture shows the rule happening, with big motion. |
| 2.5-15 s | world | 2-4 examples, one joke and one picture each. |
| 15-25 s | me | "I'm the [losing end]." One sight gag. A best friend in one line. |
| ~25-30 s | loophole | The second rule, said like trivia, with its own picture. |
| 15-40 s | loved one | Someone I love is taken or in danger. |
| 35-55 s | first try | "So I..." it goes wrong. |
| 55-80 s | escalation | The villain moves; helpers fail; a counter ticks. Something changes every 8-10 s. |
| ~80-88 s | reveal | "That's when I realized..." |
| 88-100 s | climax | The loophole fires. Fast action shots. |
| last | button | A concrete callback to the start. Hard stop. |

For 30-60 s of action: one world example, no helper montage, reveal optional. Keep the hook, the loophole and the callback.

**Writing rules**
- One sentence = one or two pictures. If blocky characters can't act it out, cut it.
- Sentences of 4-12 words. Exact numbers ("212 crushes", "one bite").
- Never more than two "list" sentences in a row before something happens.
- Four named characters at most.
- End on the last word. No moral, no "follow for more".
- Original characters and stories only. Never copy another creator's script, names or channel.

## 5. Why it works

Shorts get pushed when people stay instead of swiping and watch to the end (or again). First 2.5 s: the rule and
its consequence on screen, understandable with the sound off. By 40 s: it's personal (me losing, someone I love at
risk). Middle: a new picture every second, a twist every 8-10 s. End: the choice or discovery changes the situation and the last line calls
back the start, so a replay feels seamless.

## 6. Ideas

1. **Brainstorm 30, throw away the first 15.** The first ones are what everyone else thought of (floor is lava,
   freeze tag, "every lie makes you shorter"...).
2. **Start from a specific kid moment**, not a famous game: being picked last, the substitute teacher, the group
   project, the last slice of pizza, mom's "we'll see", the fire drill during a test, the sleepover where you fall
   asleep first. Ask the user for one from their own life: those are the best.
3. **Collide two unrelated things** (a literal bee at a spelling bee).
4. **Make it real** with a personal cost, someone who applies pressure and a concrete clue or loophole.
5. **Give the narrator a specific weakness** (the slowest kid, a 3-letter name).

Before pitching, search YouTube for the idea (a few phrasings) if you can, and drop anything already made.
Pitch the top 3 with the 60-second test: (a) first sentence, (b) first picture, (c) what the protagonist risks,
(d) the clue or loophole, (e) the last line. Let the user pick.

**Scorecard** (0/1/2 each, 22 max; write at 15+):

| # | question | 0 | 1 | 2 |
|---|---|---|---|---|
| 1 | Concrete? | needs a paragraph | a stretch | one picture |
| 2 | Clear personal cost in sentence 1-2? | none | implied | shown |
| 3 | Rule visible in the first frame? | a kid standing | after 2 s | frame 1 |
| 4 | Clue or loophole planted early and used later? | none | a catch | yes |
| 5 | Pressure on the lead? | none | abstract | specific test or person |
| 6 | Relationship at stake? | none | mentioned | drives a choice |
| 7 | Does the lead make a choice? | passive | predictable | costly or clever |
| 8 | Does the reveal change what we understand? | none | small | reframes it |
| 9 | Visible payoff? | explained | implied | action or telling reaction |
| 10 | Ending? | moral | an image | callback to the start |
| 11 | Can the engine show it today? | no | one new thing | yes |

## 7. Titles

2-4 words, at most one word in CAPS: "Don't Splash", "Never Say DAD", "The Riddle Game". Or the rule itself:
"In This Town You Are A Chess Piece". Offer three.

## 8. Output

Save to `scripts/<slug>.md`:

```
# <Title>
length: 60 s | words: 258
rule: <one sentence with its consequence>
setup: <clue or loophole> -> <how it pays off>
cast: I (<name> = <character>), <other roles as needed>
score: <n>/22

## Script
<the full narration, one paragraph>

## Pictures
| sentence | speaker | objects | places | actions and reactions | engine has it? |
```

Then give the user just the title and the script text, and ask if they want it made.

## 9. Check before showing

- [ ] Starts with "In this town," or "In this world,".
- [ ] First sentence 12 words or fewer, with the consequence.
- [ ] Every sentence's objects, places and actions are in the Pictures table, and the engine can show them (or
      they're flagged "to build").
- [ ] Word count within 5% of the budget.
- [ ] Clue or loophole planted and paid off. Last line is a callback, not a moral.
- [ ] Kid-safe, original names, no real brands or creator names.
