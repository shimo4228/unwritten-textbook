# Guide and background

This continues the [README](README.en.md): the setup steps, daily use, how it differs from other tools, the evidence, and things to know.

## Getting started

You need

- An AI agent that supports scheduled runs, with a usage allowance. The author uses Claude Code on a paid plan
- A private GitHub repository. Notes contain personal remarks, so keep it private
- Python 3.11 or later where the nightly run executes

Steps

1. Create your own private repository from this one with "Use this template"
2. Open it with your agent and say 「はじめる」 (start)
3. Answer the questions: what you want to learn and why, where you are stuck, your study setting, and what kind of examples you like. If you cannot yet put what you want to learn into words, the agent reads the places you allow (past conversations, repositories, folders) and proposes candidate themes. You choose
4. The agent researches the theme and proposes a curriculum cut into segments. You add, remove and reorder
5. Set up three scheduled runs (morning lesson, nightly records and review, nightly lesson prep). [SCHEDULE.md](SCHEDULE.md) has the steps per agent
6. Say 「次の回」 (next lesson) to begin

To check only the tools:

```bash
pip install -r tools/requirements.txt
python3 -m unittest discover -s tools -p "test_*.py"
```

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
| Morning | The day's lesson arrives. You read a section and answer one question, and repeat |
| Any time | Review mode gives you the concepts that are due that day |
| When misses repeat | Weak-spot mode rebuilds one concept with questions split into single steps |
| Night (unattended) | The dialogue becomes notes, each concept gets its next due date, and tomorrow's lesson is prepared |

A question looks like this (a sample, translated):

> **Question 1**
>
> A family tracked how well the house was being tidied by the number of rubbish bags put out each week.
> When they decided that whoever put out the most bags would choose the weekend menu, half-empty bags started to appear.
>
> Which is true of the bag count now?
>
> 1. It tells them less than before about how well the house is being tidied
> 2. It tells them as much as before about how well the house is being tidied

Six phrases drive it.

| You say | What happens |
|---|---|
| 次の回 | The next lesson starts |
| 復習モード | The concepts that are due are asked |
| 弱点克服モード | A concept you keep missing is rebuilt from one step |
| 地図を見せて | A picture of retention per concept is shown |
| ノートにして | The dialogue of that lesson is written up as a note |
| 問いを掘りたい | You explore the open questions that have accumulated, against your own interests |

## What the author studies

It suits fields where you move between a handful of papers and your own questions, more than fields you want to follow down a textbook's table of contents. The author's curriculum currently looks like this.

| Theme | Examples | Lessons taken |
|---|---|---|
| Judgment and measurement | Clinical versus statistical prediction, noise, tacit knowledge, Goodhart's law | 20 |
| Probability and information theory | Surprisal, entropy, cross-entropy, KL divergence | 20 |
| Conceptual engineering | Chalmers's survey, verbal disputes, essentially contested concepts | 20 |
| Reading Laukkonen | Three papers on consciousness and active inference, separating what the formulas support from what is analogy | 8 |
| Getting work to readers | Why people pass things on, how things spread | 4 |
| Reading formulas | Practice in reading Σ, the conditional bar and expectation as sentences | 9 |
| Reading interpretability research | Tracing circuits, what models say about themselves | upcoming |

None of these has a single textbook that would do. Three lessons that were actually delivered are in [examples/author/](examples/author/) with their full text and notes (conceptual engineering, KL divergence, and a paper-reading lesson), together with the whole curriculum. All 80-odd lessons are in [commute-learning-notes](https://github.com/shimo4228/commute-learning-notes) (in Japanese). If you carry themes of about this size, you can start in the same way.

## How it differs from other tools

The difference is how far the LLM is trusted with the work. Many apps that schedule reviews on a forgetting curve keep their old shape and swap an LLM in for one part, usually making the cards (from your notes or a PDF, for example). This system runs the whole course of study together with the LLM: researching, writing the lesson, asking the questions, suspecting the question first when you miss, and changing a rule in dialogue when it does not fit. The system does its work while you are not there.

| | Flashcard apps | Agent tutors you talk to | This system |
|---|---|---|---|
| Role of the LLM | None, or only making cards | A tutor for the session | Researching, teaching, re-asking, and revising the rules with you |
| Writing questions | You (or an LLM, from your material) | The agent | The agent. Calculations get new numbers each time |
| Material | You supply it | Material you hand over, or search on the spot | Researched overnight from surveys and primary sources |
| How a session starts | You open it | You open it | A prepared lesson arrives in the morning |
| What has a due date | A card | An item or a module | A concept (recomputed nightly with FSRS) |
| What comes next | Deck order | Plan order, going back on a low score | The core of the next lesson is recut every night from the record |
| After a miss | The interval shrinks | Back to the weak topic | The question is suspected first, fixed and asked again |
| Checking the questions | None | Not described | A second reader that does not know the answer takes them first |
| Rules that do not fit | Change settings | Change settings | Change the rule in dialogue, and record why |

The LLM use in the left column and the middle column summarise the descriptions of several apps and tools that were public in December 2026. They differ from one another: some use FSRS, and some search the web. Among those examined, none ran unattended at night to prepare a lesson and deliver it in the morning.

The other difference is how it was made. Each rule came from a question that was missed in a real lesson, or from an objection by the learner. Do not ask two things at once. Do not make the learner carry a number over from the previous question. Do not make the learner recall a name from a scene. The rules about the form of a question are the thickest part.

## Evidence, and what cannot be claimed yet

The system combines three findings that are well established in research on learning.

- Practising retrieval is retained longer than rereading (Roediger & Karpicke, 2006)
- Spaced repetition is retained better than massed repetition (Cepeda et al., 2006)
- Instruction fitted to one person works better than classroom teaching (VanLehn, 2011; the effect size of human tutoring is about 0.79)

The effect of this system itself has not been measured. One person has used it, and there is no comparison. What can be said is that it lets you keep up a well-supported way of studying without the work of making cards. The thinking behind it is in [APPROACH.md](APPROACH.md) (in Japanese).

## Things to know

- It was built for one setting: a commuter train, a phone only, 30 minutes. The setup dialogue rewrites the setting, but some prompts for the checking roles still assume it. The setup dialogue points to the places to change
- Claude Code is the best-tested agent. For other agents you write one page that maps the system's roles to that agent's tools ([examples/runtimes/](examples/runtimes/))
- The nightly run reads and writes a good deal every night and uses your agent allowance
- The agent writes directly to the main branch of your repository

## Updating to a new version

The rules and tools (the engine) are separate from your settings and records. With a checkout of the published engine at hand, one line brings in a new version. It does not touch learner/, CURRICULUM.md, your notes or your records.

```bash
python3 tools/engine.py update <path to a checkout of the published engine>
```

Changes per version are in [CHANGELOG.md](CHANGELOG.md).

## More from the author

- [commute-learning-notes](https://github.com/shimo4228/commute-learning-notes): the public copy of the lessons and notes this system has delivered
- [writing](https://github.com/shimo4228/writing): the author's articles and essays
