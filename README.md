[English](README.md) | [日本語](README.ja.md)

# Unwritten Textbook

<p align="center">
  <img src="assets/cover.png" width="760" alt="For curiosity that crosses fields, a course written for you alone arrives every morning. One question is asked, the lesson stops at the answer check, and the concept comes back days later in a different scene. The question shown: someone can pick the good wild mushrooms but knows hardly any names. Two people who both know this argue over calling them a mushroom expert. Is it about a fact or a word?">
</p>

For curiosity that crosses fields, a course written for you alone arrives every morning.
It does not end when you finish reading. Each concept comes back as a question until it sticks.

**[Try a real lesson in your browser](https://shimo4228.github.io/unwritten-textbook/demo/#en)** (three questions, about five minutes, nothing to install)

## Why it exists

Textbooks are written one field at a time. What you really want to know does not fit inside one.

For the author it was "Reading Laukkonen": three papers on consciousness and active inference, read by separating what the equations support from what is analogy. That interest runs through probability, reading formulas and conceptual engineering. No textbook lays those out in order.

Talk to an AI and you are at the door of any field. A specialist digs deep into one field. You can now dig just as deep into one interest, across fields. What that asks of you is to decide what you want to know, to connect distant fields through your own interest, and to have enough ground under you to check what the AI says.

Conversation alone does not leave you that ground. You hand over a paper, argue, and end satisfied. A week later, asked to use the concept yourself, you cannot.

Unwritten Textbook starts from your interest, gathers what it needs from each field, puts it in order, and stays with you until it sticks. It asks one question per section and stops after the answer check. Each concept comes back days later in a different scene. One you keep missing is broken down to the step where you stop, and rebuilt from there.

It fits into spare minutes, on a phone or a computer, with no notebook. It is learning built for the kind of mind the age of AI calls for.

## Rebuilt around you every night

There is no fixed deck and no fixed table of contents. The course is rebuilt every night from your answers and your dialogue.

- From your stumbles: the agent reads the answers you missed and works out the single step where you stop. It writes new questions for that step and brings them back in different scenes until you pass
- From the dialogue: it reads what you asked, where you got caught and what you objected to during the lesson, and works out where your interest lies. It recuts the next lesson and proposes themes to add and ways to go on
- From retention: it recalculates every night, concept by concept, the day each one comes back

## How it works

<p align="center">
  <img src="assets/overview.png" width="760" alt="At night the agent reads surveys and primary sources and writes tomorrow's lesson and questions. In the morning the lesson arrives. Your answers become a record. Each concept comes back after a spaced interval, and the record feeds the next night. At the centre are the themes and weak spots that you bring.">
</p>

- Night: the agent rereads the day's dialogue, researches surveys and primary sources, and writes tomorrow's lesson with its questions
- Morning: you work through that lesson one section at a time, answering one question per turn. After each answer check the lesson stops, and it does not move on until you say "next". That pause is where you digest the answer or push back on it
- After that: your answers become a record, and each concept gets a date to return on. Say "review mode" whenever you have a few minutes, and the ones that are due are asked. A concept you keep missing is broken down to the single step where you stop, and rebuilt from there

A lesson the author took: it opens with one idea to take away, asks a question and stops at the answer check, and the idea comes back the next day in a new scene.

<p align="center">
  <a href="https://shimo4228.github.io/unwritten-textbook/demo/#en"><img src="assets/lesson-1.png" width="265" alt="Lesson opening. Title: Are you arguing about the facts, or about a word? What you take away: when an argument will not end, ban its key word and say it again. If nothing is left to disagree on, you were arguing about the word."></a>
  <a href="https://shimo4228.github.io/unwritten-textbook/demo/#en"><img src="assets/lesson-2.png" width="265" alt="Question 2. Two people argue over whether a loaf is freshly baked. Both feel it is warm. One thinks it was made this morning, the other heard it is yesterday's bread warmed up. Without the words freshly baked, is there still a sentence they disagree on? The learner chose There is not. Answer check: Miss. They differ on when it was made, a fact they can go and check. A Next button waits below."></a>
  <a href="https://shimo4228.github.io/unwritten-textbook/demo/#en"><img src="assets/lesson-3.png" width="265" alt="The next day, the concept comes back. Someone can tell which wild mushrooms are good to eat but knows almost none of their names. Two people who both know this argue over calling them a mushroom expert. Are they arguing about a fact or a word?"></a>
</p>

[Take this lesson yourself](https://shimo4228.github.io/unwritten-textbook/demo/#en). At every answer check you can ask why, object to the question, or say "next".

## It does not run passively

You bring what to learn and where you are stuck. When a question is unclear, you say so, and it is rewritten then and there. When the cause is one of the system's own rules, the rule is changed too. It is built for people who have themes of their own and can move forward in dialogue with an AI.

## Try one lesson first

**In your browser, five minutes.** [Are you arguing about the facts, or about a word?](https://shimo4228.github.io/unwritten-textbook/demo/#en) is a lesson the author took, translated and cut down to three questions. You read a section, answer, get the answer check, and see the concept come back in the question it returned as the next day.

**On your own theme, about ten minutes.** Paste this into any AI assistant that can open web pages, on a phone or a computer:

```
Read https://raw.githubusercontent.com/shimo4228/unwritten-textbook/main/plugin/skills/try/SKILL.md and give me the trial lesson it describes.
```

In Claude Code, you can install it as a plugin instead:

```
/plugin install unwritten-textbook --marketplace shimo4228/unwritten-textbook
/unwritten-textbook:try
```

It asks what you want to learn, writes one short lesson from sources, and delivers it one question at a time. Nothing is saved, so nothing comes back afterwards. At the end it hands you a short summary. Paste it into your own course and you do not have to explain yourself twice.

## Getting started

You need an AI coding agent (the author uses Claude Code) and a private GitHub repository. There is no app and no server: the whole system is a set of Markdown conventions and a few small Python tools that the agent runs for you.

1. Create your own private repository with [Use this template](https://github.com/new?template_name=unwritten-textbook&template_owner=shimo4228&visibility=private), or with `gh repo create my-course --template shimo4228/unwritten-textbook --private --clone`
2. Open it with your agent and say "start". To study on a phone, do this in a claude.ai project ([four steps](SCHEDULE.md#claude-code-a-claudeai-project))
3. Answer three questions: what you want to learn, where you stand, and where you will study. The agent researches the theme, shows you a plan, and your first lesson begins

The rest is settled after that lesson, once you have seen what you are setting up. That includes the scheduled runs that prepare a lesson every night and bring each concept back.

| Before you start | |
|---|---|
| Cost | The system is free. It uses the allowance of your agent's plan. In Claude Code, scheduled runs come with Pro and above. The author's two night runs, covering several themes, usually take about 20 minutes each |
| Without scheduled runs | It works. Say "next lesson" when you want one, and "tidy up the records", then "prep it", when you finish |
| On a phone | Take lessons in the Claude app through a claude.ai project. [The steps](SCHEDULE.md#claude-code-a-claudeai-project) |
| Where your answers go | Into your private repository, as Markdown. Nothing is published unless you turn that on |
| Language | Lessons, headings and the phrases you say come in the language you write in |
| Pausing or stopping | Turn the scheduled runs off. Your notes stay yours, readable without the system. [How](SCHEDULE.md#pausing-and-stopping-休むときやめるとき) |

Stuck anywhere in this? [Open an issue](https://github.com/shimo4228/unwritten-textbook/issues). A place where setup stops you is a bug.

## Read more

- One full lesson and its note in English: [The first sentence decides what a paragraph is about](examples/author/en/F-06.md), with [the note the night run wrote](examples/author/en/F-06-note.md)
- More lessons the author took, in full (in Japanese): [verbal disputes](examples/author/lessons/C-10.md), [KL divergence](examples/author/lessons/B-12.md), [the surprise of an observation](examples/author/lessons/E-03.md) from the paper-reading theme. Their notes and the author's curriculum are in [examples/author/](examples/author/)
- [commute-learning-notes](https://github.com/shimo4228/commute-learning-notes): the 80-plus lessons the author has taken since October 2026, with their notes (in Japanese)
- [GUIDE.md](GUIDE.md): a day and the phrases you use, how it differs from other tools, the evidence and what cannot be claimed yet, things to know, updating
- [APPROACH.md](APPROACH.md): the view of learning behind it
- [SCHEDULE.md](SCHEDULE.md): how to set up scheduled runs for each agent

## License

[MIT](LICENSE)

<details>
<summary>For tools and AI assistants</summary>

Unwritten Textbook is a study system, made of Markdown conventions and Python tools, in which an AI agent runs daily lessons, question writing, spaced review and weak-spot repair for self-directed learners whose interests cross fields and who bring their own themes and problems. It is not an app or a server. It lives in the user's private git repository and is run by a coding agent that supports scheduled runs.

Why it exists. Textbooks are written one field at a time, and an interest that crosses fields has none. This system starts from one interest, gathers what it needs from each field and puts it in order. Studying by talking with an LLM ends where the discussion ends: the learner feels they have studied, but with no retrieval practice and no spaced review, nothing accumulates. Flashcard apps do run the review, but they ask the learner to write the cards, and for an interest that crosses fields the source material for the cards has to be gathered first. This system hands lessons, questions, answer checks, review with due dates and weak-spot repair to an agent, and leaves the learner two things: deciding what to learn and where they are stuck, and answering. It is built to fit into spare minutes, on a phone or a computer, with no notebook (one question at a time, answerable in a word).

Facts

- Author: shimo4228. License: MIT. Status: in daily use by the author since October 2026. The version is in VERSION and CHANGELOG.md
- Layout: CLAUDE.md (AGENTS.md is a symlink to it) holds the premise, three principles and formats. Procedures per situation are SKILL.md files under .claude/skills/ (.agents/skills/ is a symlink). The skills are setup, theme-dig, morning-run, review-mode, weakness-mode, weakness-analysis, question-bundles, night-run and release
- Language: the rules are in English; lessons and notes are in the language you set (Japanese is in daily use; English has been checked through setup, the first lesson and the first night). Tools need Python 3.11 or later and depend on fsrs, pillow and matplotlib
- Due dates: recomputed each time from a per-concept event log (prep/recall.jsonl) with FSRS ([py-fsrs](https://github.com/open-spaced-repetition/py-fsrs))
- Demo: [demo/index.html](demo/index.html), served at https://shimo4228.github.io/unwritten-textbook/demo/, is one real lesson cut down to three questions, in English and Japanese. A single static page that records nothing
- Trial: a plugin manifest (.claude-plugin/) exposes one skill, try (plugin/skills/try/), which delivers a single lesson with no setup and keeps no record. An agent without plugins can read that file directly
- Three layers: the engine (listed in tools/engine_files.txt), learner settings (learner/profile.md, learner/runtime.md, CURRICULUM.md), and records (notes/, lessons/, prep/, logs/, docs/). Only the engine is published and versioned
- Three principles: the unit of delivery is one exchange (one item out, one answer back); one lesson has one core; after a miss, look for the cause in the form of the question and the setting first
- Pacing: an answer check is a message of its own. The lesson stops there and goes on to the next question or section only when the learner says "next"
- Scheduled runs (optional): morning lesson, nightly records and review, nightly lesson prep. Without them, the same work is done when asked. Prompts and per-agent steps are in SCHEDULE.md
- Permissions: the agent pushes to main of the user's repository, uses web search, and consumes a paid agent allowance

Smallest example. Create the repository, open it with an agent and say "start". The setup skill asks, one at a time, what you want to learn, where you stand and where you will study, writes learner/ and CURRICULUM.md, and delivers the first lesson. The remaining settings and the scheduled runs come after it. From then on, "next lesson" starts a lesson.

Where to read

- [CLAUDE.md](CLAUDE.md): all the rules
- [APPROACH.md](APPROACH.md): the view of learning, and what is checked
- [SCHEDULE.md](SCHEDULE.md): setting up scheduled runs
- [examples/](examples/): sample note and lesson plan, templates for settings
- [examples/author/](examples/author/): full text of lessons the author actually took, with notes, and the author's curriculum. The quickest way to see what the system produces
- [evals/README.md](evals/README.md): how the checking roles are tested
- [CHANGELOG.md](CHANGELOG.md): changes per version

</details>
