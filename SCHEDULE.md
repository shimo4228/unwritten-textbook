# Setting up the scheduled runs (定期実行の置き方)

This system runs on three runs a day. Each of them is just "open the repository and hand over one prompt"; the procedure is held by the documents inside the repository (CLAUDE.md and the skills). So any agent that can hand over a prompt at a fixed time can host them.

They are set up at the end of the starting dialogue (skill: setup). Ask the agent to 「定期実行を置いて」 ("set up the scheduled runs"), and it will read this document and go through it with you.

## The three runs (三つの実行)

| Run | Suggested time | What it does | Deals with a person |
|---|---|---|---|
| Morning lesson | A little before the study time | Writes the next lesson, puts it on main, and delivers it one exchange at a time | Yes (the learner answers) |
| Night: records and review | Before bed | Turns that day's dialogue into notes, and builds the ledgers, the review due dates and the due questions | No |
| Night: lesson prep | One hour after that | Makes the lesson plan for each theme's next lesson and has the checking roles review it | No |

The two night runs keep their order. On a night when records and review has not finished, the lesson prep ends without making lesson plans (skill: night-run). An hour between them is enough.

A night run works as a real run if it starts between 22:00 and 4:00 the next morning in the learner's time zone (「時間帯」 (time zone) in learner/profile.md). Run at any other time, it becomes a trial run and does not write to main (「本番と今夜の日付」 (real run and tonight's date) in skill: night-run). Dates are counted in that time zone too.

## Prompts (指示文)

Replace `<…>` with your own and hand them over as they are.

Morning lesson

```
This is the morning run for studying. Pull main of <repository>, follow the "Morning run (朝の実行)" procedure in CLAUDE.md (AGENTS.md), and write and deliver today's lesson. Delivery follows "Delivery (届け方)" in CLAUDE.md and 「届ける道具」 (the delivery tool) in learner/runtime.md. This starts unattended, so do not stop to ask questions until the lesson is written and delivered; after that, respond to the learner's replies one exchange at a time.
```

Night: records and review

```
This is the records-and-review session (記録と復習のセッション) of the night run for studying. Pull main of <repository>, follow the "Night run (夜の実行)" procedure in CLAUDE.md (AGENTS.md) (.claude/skills/night-run/SKILL.md), and do the three tasks of the records-and-review session in this order. Do not prep the lesson plans; that is the job of the lesson session (講義のセッション), which runs afterwards. Write to main. This runs unattended, so do not stop to ask questions; go through to the end, and when finished, leave a few lines on what you did.
```

Night: lesson prep

```
This is the lesson session (講義のセッション) of the night run for studying. Pull main of <repository>, follow the "Night run (夜の実行)" procedure in CLAUDE.md (AGENTS.md) (.claude/skills/night-run/SKILL.md), and do the two tasks of the lesson session. The records, the public copy, the ledgers and the due questions are the job of the records-and-review session (記録と復習のセッション), which runs first, so do not do them. Write to main. This runs unattended, so do not stop to ask questions; go through to the end, and when finished, leave a few lines on what you did.
```

If you use the public copy, add to the records-and-review prompt that it should also open the destination repository.

## What every run needs (どの実行にも要るもの)

- The ability to push to the repository's main. All three write directly to main. If the branch is protected, allow that run's permissions to push to main
- Python 3.11 or later, and `pip install -r tools/requirements.txt` (fsrs, pillow, matplotlib)
- If figures are used, rsvg-convert (or cairosvg if it is missing) and a Japanese font. Runs without them go on without drawing figures
- Web search and a tool for reading web pages. The night prep uses them to read overviews and primary sources and to confirm people's names and years
- Night runs take a long time per run (because they make lesson plans and have a separate context review them). Even if a run is cut off partway, it pushes at each stage, so everything up to that point remains

## How to set it up for each agent (エージェントごとの置き方)

What follows was confirmed against each company's documentation on 2026-12-19. The original learner actually runs only the first one. Scheduled-run features change often, so check the official documentation before setting them up.

### Claude Code (a claude.ai project)　In actual use

Add the repository to the project, and inside the project ask 「定期実行を三つ置いて」 ("set up the three scheduled runs"). Runs open as threads of the project, and the morning lesson arrives in the Claude app on the smartphone. The night run reads that day's threads and turns them into notes. learner/runtime.md is made from examples/runtimes/claude-projects.md.

### Claude Code (cloud scheduled runs)

Set them up at [claude.ai/code/routines](https://claude.ai/code/routines) or with `/schedule` inside a session ([docs](https://code.claude.com/docs/en/web-scheduled-tasks)).

- The interval is at most once an hour. That is enough for a fixed time each day
- A cron expression can be written in a time zone by prefixing it with the time zone, like `CRON_TZ=Asia/Tokyo`. Without it, it is UTC. Runs at exact times can be a few minutes late, so offset the time, like 7:49
- By default it pushes to a branch starting with `claude/`. The prompts say "Write to main", so it pushes to main
- For the morning lesson, open the session the run opened and answer there
- learner/runtime.md is made from examples/runtimes/claude-code.md

There are also scheduled runs that run on your own computer (desktop scheduled tasks), but they work only while the app is open and the computer is awake.

### Codex (Scheduled in the ChatGPT desktop app)

Set them up from Scheduled in the desktop app's sidebar ([docs](https://learn.chatgpt.com/docs/automations?surface=app)). The Codex CLI and the IDE extension do not have this screen.

- Runs that work in a local folder work only while the computer is awake and the app is open
- Each run opens a new chat, which arrives in the Scheduled list. Answer the morning lesson in that chat
- Skills are read from `.agents/skills/` (in this repository, a symlink to `.claude/skills/`). They can be called in a prompt like `$night-run`
- It reads AGENTS.md. The `@learner/profile.md` lines are not loaded, so, as AGENTS.md instructs, the agent opens the two files itself
- learner/runtime.md is made from examples/runtimes/other-agents.md

### Cursor (Automations)

On the web or the Agents screen, choose a Scheduled trigger, the prompt and the repository ([docs](https://cursor.com/help/ai-features/automations)). It runs as a cloud agent, and cron expressions can be used. For the repository, choose "Single repository". learner/runtime.md is made from examples/runtimes/other-agents.md.

### Gemini CLI and other CLIs without scheduled runs

Call the non-interactive one-shot form (for Gemini CLI, `gemini -p "<指示文>"`, [docs](https://geminicli.com/docs/cli/tutorials/automation.md)) from cron, a systemd timer, or a GitHub Actions schedule.

- Runs in this form cannot deal with a person. Set up only the two night runs, not the morning lesson; when you study, open the agent yourself and say 「次の回」 ("the next lesson"). The lesson plan was made the night before, so it starts right away
- A setting that automatically allows tool execution is needed. The name of the setting differs per agent, so check the official documentation
- learner/runtime.md is made from examples/runtimes/other-agents.md

## What to check after setting up (置いたあとに確かめること)

1. Ask 「試しに朝の実行をして」 ("do a trial morning run"). A trial run writes nothing to main, and arrives with the lesson chosen and the result of whether it can push
2. After the first night, check whether main has gained 「記録を整える」 (tidy up the records) and 「夜の仕込み」 (night prep) commits
3. The next morning, check whether the lesson plan that was in prep/ has moved to lessons/ and notes/

When it does not work, open the run's record (that session) and read which stage it stopped at. The two most common causes are that it cannot push to main, and that the Python dependencies are not installed.
