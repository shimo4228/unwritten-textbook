# Guide and background

This continues the [README](README.md): the setup steps, daily use, how it differs from other tools, the evidence, and things to know.

## Getting started

You need

- An AI coding agent. The author uses Claude Code
- A private GitHub repository. Your notes will contain personal remarks, so keep it private
- Python 3.11 or later where the night's work runs. The agent installs the packages itself

Steps

1. Create your own private repository with [Use this template](https://github.com/new?template_name=unwritten-textbook&template_owner=shimo4228&visibility=private), or with `gh repo create my-course --template shimo4228/unwritten-textbook --private --clone`
2. Open it with your agent and say "start". To study on a phone, open it in a claude.ai project from the beginning ([the steps](SCHEDULE.md#claude-code-a-claudeai-project))
3. Answer three questions: what you want to learn, where you stand, and where you will study. If you took the trial lesson, paste its summary here. If you cannot yet put what you want to learn into words, the agent reads the places you allow (past conversations, repositories, folders) and proposes themes. You choose
4. The agent researches the theme and shows a plan cut into spans. You add, remove and reorder
5. The first lesson begins
6. After it, the agent asks what to change now that you have taken one, and offers the scheduled runs (morning lesson, nightly records and review, nightly lesson prep). If you stop here, say "start" again another day and it picks up from this step

## What the agent does, what you decide

| The agent does the work | You set the direction |
|---|---|
| Cuts a theme into segments and picks the core of the next lesson | What to learn and how far to go |
| Reads surveys and primary sources, and verifies names and years | Where you are stuck (you bring your weak spots) |
| Writes the lesson and questions, and has a second reader check them | Objections to a question or to the teaching |
| Computes a due date per concept and asks again after an interval | When to review and when to repair a weak spot |
| Writes notes, a ledger and a retention map every night | Changes to the curriculum |

It does not run for a passive learner. The setup dialogue asks what you want to learn, where you are stuck, and in what setting you study. While you use it, you say so when a question is hard to read. That question is fixed on the spot, and when the cause is a rule, the rule of the system is changed.

## A day

| When | What happens |
|---|---|
| Morning | The day's lesson arrives. You read a section and answer one question, and repeat. After each answer check it stops, and goes on when you say "next" |
| Any time | Review mode gives you the concepts that are due that day |
| When misses repeat | Weakness mode rebuilds one concept with questions split into single steps |
| Night (unattended) | The dialogue becomes notes, each concept gets its next due date, and tomorrow's lesson is prepared |

A question looks like this (from lesson 6 of "Getting work to readers", translated):

> **Question 2**
>
> A friend sent you this paragraph.
>
> "The bookshop by the station has the best selection in town. The staff are kind, and there are seats where you can read. But it closes for good next month."
>
> What is someone reading in a hurry likely to take this paragraph to be **about**?
>
> 1. That the bookshop by the station is a shop with a good selection
> 2. That the bookshop by the station is closing next month

(The answer is 1. Readers decide what a paragraph is about from its first sentence.)

Seven phrases drive it. They need not be exact, and in another language you say them in that language.

| You say | What happens |
|---|---|
| next lesson | The next lesson starts |
| next (or n) | After an answer check, the next question or the next section is given |
| review mode | The concepts that are due are asked |
| weakness mode | A concept you keep missing is rebuilt from one step |
| show me the map | A picture of retention per concept is shown |
| make it a note | The dialogue of that lesson is written up as a note |
| I want to dig into a question | You explore the open questions that have accumulated, against your own interests |

Without the night runs, two more do their work by hand after you study: "tidy up the records", then "prep it".

## What the author studies

It suits an interest that crosses fields, where you move between a handful of papers and your own questions. The author's curriculum currently looks like this.

| Theme | Examples | Lessons taken |
|---|---|---|
| Judgment and measurement | Clinical versus statistical prediction, noise, tacit knowledge, Goodhart's law | 20 |
| Probability and information theory | Surprisal, entropy, cross-entropy, KL divergence | 20 |
| Conceptual engineering | Chalmers's survey, verbal disputes, essentially contested concepts | 20 |
| Reading Laukkonen | Three papers on consciousness and active inference, separating what the formulas support from what is analogy | 10 |
| Getting work to readers | What readers pay attention to, where to put what matters | 6 |
| Reading formulas | Practice in reading Σ, the conditional bar and expectation as sentences | 9 |
| Reading interpretability research | Tracing circuits, what models say about themselves | upcoming |

The themes are joined by the author's own interest. Probability, reading formulas and conceptual engineering are also the ground for reading the Laukkonen papers. One lesson and its note can be read in English: [The first sentence decides what a paragraph is about](examples/author/en/F-06.md). Three more are in [examples/author/](examples/author/) in Japanese (conceptual engineering, KL divergence, and a paper-reading lesson), together with the whole curriculum. All 80-odd lessons are in [commute-learning-notes](https://github.com/shimo4228/commute-learning-notes) (in Japanese). If you carry themes of about this size, you can start in the same way.

## How it differs from other tools

Studying by talking with an LLM ends where the discussion ends. You feel you have studied, but with no retrieval practice and no spaced review, nothing accumulates. Flashcard apps do run the review, but you write the cards. This system runs everything from the lesson to the review and the weak-spot repair together with the LLM. The system does its work while you are not there.

| | Flashcard apps | Agent tutors you talk to | This system |
|---|---|---|---|
| Role of the LLM | None, or only making cards | A tutor for the session | Researching, teaching, re-asking, and revising the rules with you |
| Writing questions | You (or an LLM, from your material) | The agent | The agent. Calculations get new numbers each time |
| Material | You supply it | Material you hand over, or search on the spot | Researched overnight from surveys and primary sources |
| How a session starts | You open it | You open it | A prepared lesson arrives in the morning |
| What has a due date | A card | An item or a module | A concept (recomputed nightly with FSRS) |
| What comes next | Deck order | Plan order, going back on a low score | The core of the next lesson is recut every night from the record |
| Form of a question | Front and back of a card | Not fixed | One exchange: one thing asked, answerable in a word |
| After the answer check | The next card | The conversation runs on, or flows to the next item | It stops, and does not go on until you say "next" |
| After a miss | The interval shrinks | Back to the weak topic | The question is suspected first, fixed and asked again. If the cause is understanding, the concept is rebuilt from the step where you stop |
| Checking the questions | None | Not described | A second reader that does not know the answer takes them first |
| Rules that do not fit | Change settings | Change settings | Change the rule in dialogue, and record why |

The LLM use in the left column and the middle column summarise the descriptions of several apps and tools that were public in December 2026. They differ from one another: some use FSRS, some search the web, and some write the next lesson from your reactions. Among those examined, none kept every question to one exchange and stopped at the answer check, ran review and weak-spot repair on per-concept due dates, and read a miss on the side of the question first.

The other difference is how it was made. Each rule came from a question that was missed in a real lesson, or from an objection by the learner. Do not ask two things at once. Do not make the learner carry a number over from the previous question. Do not make the learner recall a name from a scene. The rules about the form of a question are the thickest part.

## Evidence, and what cannot be claimed yet

The system combines three findings that are well established in research on learning.

- Practising retrieval is retained longer than rereading (Roediger & Karpicke, 2006)
- Spaced repetition is retained better than massed repetition (Cepeda et al., 2006)
- Instruction fitted to one person works better than studying the same content without a tutor (VanLehn, 2011; the effect size of human tutoring is about 0.79)

The effect of this system itself has not been measured. One person has used it, and there is no comparison. What can be said is that it lets you keep up a well-supported way of studying without the work of making cards. The thinking behind it is in [APPROACH.md](APPROACH.md).

## Things to know

- The rules about the form of a question were hardened in the strictest setting: a phone only, no notebook, 30 minutes. A question that works there works on a computer and in a spare few minutes too. You describe your own setting in the setup dialogue. The checking roles read your lessons as you would; who you are for them (where you read, your language, what you know) is a few lines in learner/roles.md, written in the setup dialogue
- Claude Code is the best-tested agent. For other agents you write one page that maps the system's roles to that agent's tools ([examples/runtimes/](examples/runtimes/))
- The night runs read and write a good deal and use your agent allowance. The author's two, covering several themes, usually take about 20 minutes each, and up to an hour and a half after a long day of review. Fewer themes mean less work. To see the usage first, begin without them
- The night runs save their work only when they start between 22:00 and 04:00 in your time zone. They are unattended, so set them inside those hours whatever time you go to bed
- The author's own lessons are in Japanese. English has been checked through setup, the first lesson and the first night. If the wording in your language reads oddly, say so in the lesson, and [open an issue](https://github.com/shimo4228/unwritten-textbook/issues) if it is the system's doing
- The agent writes directly to the main branch of your repository

## Updating to a new version

The rules and tools (the engine) are separate from your settings and records. One line brings in a new version. It does not touch learner/, CURRICULUM.md, your notes or your records.

```bash
python3 tools/engine.py update
```

If you changed the rules yourself, it stops before writing anything and lists the files. Or tell your agent "bring in the new version", and it reads what changed, settles those files with you, and does the rest.

Changes per version are in [CHANGELOG.md](CHANGELOG.md).

## More from the author

- [commute-learning-notes](https://github.com/shimo4228/commute-learning-notes): the public copy of the lessons and notes this system has delivered
- [writing](https://github.com/shimo4228/writing): the author's articles and essays
