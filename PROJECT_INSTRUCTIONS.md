# Roblox AI Studio workspace

- Use `D:\GitHub\Roblox AI Slop Videos` as the source of truth for project instructions,
  configurations, generation rules, documentation and references. Start each task by reading
  this file and the relevant project files. Inspect existing folders and files before writing.
- For each new requirement or technique, decide whether it applies to future tasks. Check for
  existing guidance and update the relevant rule or skill here. Create a new file only when
  needed. Preserve unrelated instructions and settings, resolve conflicts and apply the latest
  rules going forward. Keep individual story choices scoped to that story.
- Save requested deliverables under `%USERPROFILE%\Desktop\Roblox AI Studio`. Use descriptive
  filenames and project subfolders for scripts, code, assets, textures, materials, references,
  documents and exports. Check contents before replacing anything and avoid duplicates.
  When a tool produces working files in the repository, copy requested results to the Desktop
  folder and verify the copies.
- You may inspect, organize, create and update files within these two locations. Get explicit
  authorization before writing elsewhere. Always ask before deleting files or folders, making
  destructive changes, installing dependencies (including via `setup_check.py --fix`), changing
  Git configuration, remotes, credentials or history, committing, pushing or performing any
  remote repository operation. These limits apply to all project skills and commands.
- Verify saved files at their intended paths. Report changed files, locations and verification
  results. Only claim a file was saved after confirming it exists.

## Script and video duration

Generated scripts and finished videos may run up to **2 minutes 30 seconds (150 seconds)**.
Choose the length that fits the story, including narration, pauses and visual beats. Honor shorter
requests. Let the story pass one minute when needed and end at the payoff without padding.

## Narrator performance

Give generated narration a clear emotional progression. Speak the setup briskly, change pace and
pitch with the narrator’s reactions, and let a short silence set up a reveal. Keep the script intact.
Follow the voice section in `.codex/skills/make-town-video/SKILL.md` and check the final mix by ear.

## Audio balance

Keep sound effects slightly louder than narration. Target the combined active effects at
**1.5 dB above active narration** in RMS before final compression. Preserve relative cue
levels so background footsteps stay softer than featured effects. Keep music and ambience
separate. The default is SFX_OVER_VOICE_DB in audio_tools/mix.py.
