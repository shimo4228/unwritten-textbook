[日本語](README.md) | [English](README.en.md)

# unwritten-textbook

A course written for you alone arrives every morning, in a field that has no textbook.

## Why it exists

For years the author studied with self-made Anki cards, and they worked.

But what the author wants to learn now sits between a handful of papers and the author's own questions. "Reading Laukkonen", for example: three papers on consciousness and active inference, read by separating what the equations support from what is analogy. No textbook covers that, so even the material to make cards from would have to be built by hand.

Now that there are LLMs, there is no need to stay with the old form of writing your own cards and flipping them yourself. You name a theme and the place where you are stuck. The AI agent researches it, writes the lessons, asks the questions, sets the review intervals and tracks your progress. What is left to you is deciding what to learn, and answering.

Writing cards and flipping them is a way of studying from before LLMs. unwritten-textbook leaves that model behind and opens up what learning looks like in the age of LLMs. The AI researches, teaches, asks and brings things back; you decide what to learn, and you answer. That is the shape.

## Rebuilt around you every night

There is no fixed deck and no fixed table of contents. The course is rebuilt every night from your answers and your dialogue.

- From your stumbles: the agent reads the answers you missed and works out the single step where you stop. It writes new questions for that step and brings them back in different scenes until you pass
- From the dialogue: it reads what you asked, where you got caught and what you objected to during the lesson, and works out where your interest lies. It recuts the next lesson and proposes themes to add and ways to go on
- From retention: it recalculates every night, concept by concept, the day each one comes back

## How it works

<p align="center">
  <img src="assets/overview.svg" width="760" alt="At night the agent reads surveys and primary sources and writes tomorrow's lesson and questions. In the morning the lesson arrives. Your answers become a record. Each concept comes back after a spaced interval, and the record feeds the next night. At the centre are the themes and weak spots that you bring.">
</p>

- Night: the agent rereads the day's dialogue, researches surveys and primary sources, and writes tomorrow's lesson with its questions
- Morning: you work through that lesson one section at a time, answering one question per turn
- After that: your answers become a record, and each concept returns after a spaced interval. A concept you keep missing is broken down to the single step where you stop, and rebuilt from there

A question that was actually delivered, and the exchange after the answer (from lesson 15 of the conceptual engineering theme, translated from Japanese).

> **Next question**
>
> Two people are arguing over "Is this bag heavy?" Both know what is in it, and both know it weighs 3 kg. They restate their views without using "heavy" or words close to it, such as "weighty" or "hefty".
>
> After restating, is there still a sentence on which the two disagree?
>
> 1. There is
> 2. There is not

> You: 1

> **Answer check**
>
> Miss.
>
> Said without "heavy" and the words close to it, the claim becomes "this bag weighs 3 kg", and both agree with that. All they were split on was where to start using the word "heavy". This is Chalmers' method of elimination, and it shows the dispute was a verbal one.

A few days later this concept comes back in a different scene.

## It does not run passively

You bring what to learn and where you are stuck. When a question is unclear, you say so on the spot. That question is fixed on the spot, and if the matter concerns the rules, the rules of the system are fixed. It is built for people who have themes of their own and can move forward in dialogue with an AI.

## Getting started

You need an AI agent that supports scheduled runs (the author uses Claude Code), a private GitHub repository, and Python 3.11 or later. There is no app and no server: the whole system is a set of Markdown conventions and a few small Python tools.

1. Create your own private repository from this one with "Use this template"
2. Open it with your agent and say "start" (「はじめる」)
3. Answer what it asks. The agent proposes a curriculum and sets up the scheduled runs. Say "next lesson" and the first lesson begins

The full steps are in [GUIDE.en.md](GUIDE.en.md).

> **Language.** The rules (CLAUDE.md and the skills) are written in English. Lessons and notes are delivered in the language you set (「届ける言語」 in learner/profile.md). Headings and markers (such as 「答え合わせ」 and 「- 済　」) follow that language too: the engine holds them as keys (tools/labels.json), and at setup your agent writes their forms in your language into learner/labels.json, so no language needs support from the engine side. Only Japanese delivery has been run in real lessons so far. The time zone is a setting.

## Read more

- [examples/author/](examples/author/): full text of lessons the author actually took, and the author's curriculum (in Japanese). The fastest way to see what arrives
- [commute-learning-notes](https://github.com/shimo4228/commute-learning-notes): the lessons and notes of the 80-plus mornings the author has taken since October 2026 (in Japanese)
- [GUIDE.en.md](GUIDE.en.md): a day and the phrases you use, how it differs from other tools, the evidence and what cannot be claimed yet, things to know, updating
- [APPROACH.md](APPROACH.md): the view of learning behind it
- [SCHEDULE.md](SCHEDULE.md): how to set up scheduled runs for each agent

## License

[MIT](LICENSE)

<details>
<summary>For tools and AI assistants</summary>

unwritten-textbook is a study system, made of Markdown conventions and Python tools, in which an AI agent runs daily lessons, question writing, spaced review and weak-spot repair for self-directed learners who bring their own themes and problems. It is not an app or a server. It lives in the user's private git repository and is run by a coding agent that supports scheduled runs.

Why it exists. Flashcard apps ask the learner to write cards and choose decks. In fields with no textbook, or where the textbook does not fit the learner's needs, there is no source material for cards either. This system hands that work to an agent and leaves the learner the decisions: what to learn, and where they are stuck.

Facts

- Author: shimo4228. License: MIT. Status: in daily use by the author since October 2026. The version is in VERSION and CHANGELOG.md
- Layout: CLAUDE.md (AGENTS.md is a symlink to it) holds the premise, three principles and formats. Procedures per situation are SKILL.md files under .claude/skills/ (.agents/skills/ is a symlink). The skills are setup, morning-run, review-mode, weakness-mode, weakness-analysis, question-bundles, night-run and release
- Language: the rules are in English; lessons and notes are in the language you set (only Japanese has been tested). Tools need Python 3.11 or later and depend on fsrs, pillow and matplotlib
- Due dates: recomputed each time from a per-concept event log (prep/recall.jsonl) with FSRS ([py-fsrs](https://github.com/open-spaced-repetition/py-fsrs))
- Three layers: the engine (listed in tools/engine_files.txt), learner settings (learner/profile.md, learner/runtime.md, CURRICULUM.md), and records (notes/, lessons/, prep/, logs/, docs/). Only the engine is published and versioned
- Three principles: the unit of delivery is one exchange (one item out, one answer back); one lesson has one core; after a miss, look for the cause in the form of the question and the setting first
- Scheduled runs: morning lesson, nightly records and review, nightly lesson prep. Prompts and per-agent steps are in SCHEDULE.md
- Permissions: the agent pushes to main of the user's repository, uses web search, and consumes a paid agent allowance

Smallest example. Create the repository, open it with an agent and say 「はじめる」. The setup skill asks, one at a time, what you want to learn, where you are stuck and your study setting, then writes learner/profile.md, learner/runtime.md and CURRICULUM.md. After that, 「次の回」 starts the first lesson.

Where to read

- [CLAUDE.md](CLAUDE.md): all the rules
- [APPROACH.md](APPROACH.md): the view of learning, and what is checked
- [SCHEDULE.md](SCHEDULE.md): setting up scheduled runs
- [examples/](examples/): sample note and lesson plan, templates for settings
- [examples/author/](examples/author/): full text of lessons the author actually took, with notes, and the author's curriculum. The quickest way to see what the system produces
- [evals/README.md](evals/README.md): how the checking roles are tested
- [CHANGELOG.md](CHANGELOG.md): changes per version

</details>
