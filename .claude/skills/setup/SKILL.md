---
name: setup
description: The procedure for starting. Read when first spoken to in a repository that has no learner/profile.md yet, and when the learner says something like 「はじめる」「セットアップ」「設定を見直したい」「テーマを足したい」. In dialogue with the learner, writes together the learning environment, background, curriculum and run environment, and sets up the scheduled runs.
origin: shimo4228
---

# Starting (始めるとき)

「学ぶ環境」 (the learning environment) refers to the section of that name in learner/profile.md (examples/profile.md if it does not exist yet); "One exchange (一往復)", "One core per lesson (一回に芯は一つ)", "Changing the rules (決まりを変えるとき)" and "Writing to main (main に書き込むとき)" refer to the sections of those names in CLAUDE.md.

This system assumes that the person learning brings their own problems. What to learn, where they are stuck, and in what environment they learn are said by the person learning; we listen and give it shape. What we take on is the work (looking things up, cutting into spans, writing questions, re-asking after an interval); the person learning decides. The dialogue in this procedure also proceeds with that division.

## Two stages (二段に分ける)

Open with one short message: what this is (a course on their own theme, one lesson at a time, with each concept coming back), that there are three questions and then a lesson, and the first question.

The first lesson comes early. What a person needs in order to judge this system is a lesson on their own theme, and most of the settings are easier to decide after taking one.

1. Before the first lesson: ask only the three things in "What to ask first", write the files with defaults for the rest, and deliver the first lesson
2. After the first lesson: ask the rest, and set up the scheduled runs. If the learner stops after the lesson, tell them that saying 「はじめる」 ("start") again picks up from there

If the learner says they want to settle everything first, do both stages before the lesson.

## How to proceed (進め方)

- Ask one thing at a time. Ask the next after receiving the answer ("One exchange (一往復)"). Where there is a choice, give numbered choices
- Do not ask again what they have already said. If they paste the summary that the trial lesson (skill: try) leaves at its end, take the theme, where they stand and the concepts covered from it, and ask only what is missing
- Write the answers in the person's own words as far as possible
- Leave blank what they cannot say, and go on. The night run and the dialogue fill in what is learned in later lessons
- Before the first lesson, show the content once, as in "Before the first lesson". After it, each time a file is written, show its content briefly and ask what to fix
- When learner/profile.md already exists, find where the dialogue stopped and go on from there. No note in notes/ yet: deliver the first lesson. A lesson stopped partway: ask whether to finish it first. Otherwise look for lines marked 「まだ」 ("not yet") in learner/ and continue with the second stage from its first item that is still marked. If nothing is left, ask only about the parts they want to review, and fix those

## What to ask first (先に聞くこと) (in this order)

1. What they want to learn, and what they want to be able to do when it is finished. A question on their mind now, a paper or book they want to be able to read. One is enough to begin with; keep any others for 「候補」 (candidates). If it is hard for them to put into words, ask whether you may read what they have at hand (past conversations, repositories, folders) and propose candidates; if they agree, enter skill: theme-dig
2. Where they stand. What they already know around it, and where they stopped the last time they tried. If they cannot say, list two or three concepts that come before what they want to learn, and have them choose which ones are shaky
3. Where they will study: with what device, for about how long at a time, and whether they have paper at hand

Do not ask the name, the time zone or the language. Take the language they are speaking to you in, the name from what they call themselves or their git user name, and the time zone from the machine's clock. Show these in the confirmation below. When the clock is UTC because the run is in the cloud, ask for the time zone there.

## Before the first lesson (最初の回の前に書くもの)

Copy each template first and then rewrite it. The templates in examples/ show the Japanese forms of the headings and line heads; write them in the forms of learner/labels.json.

1. learner/labels.json, the table of headings and marks in the delivered language (the keys and their meanings are in tools/labels.json; python3 tools/labels.py prints them). For Japanese, run python3 tools/labels.py init ja; for English, init en; and leave it as it is. For any other language, run init en and rewrite every value into the delivered language yourself, in the ordinary words a learner of that language would expect on a small screen; keep the placeholders (<n>, {month}, {day}) and the leading "- " of line marks as they are. For phrase.next_short, write one Latin letter: the initial of phrase.next as the learner would type it in Latin letters (romanized, for a language not written in them), so it can be sent with one tap. Run python3 tools/labels.py check until it prints ok
2. learner/profile.md (from examples/profile.md). The name, the time zone (e.g. Europe/Berlin) and the delivered language in 「学習者」 (learner), 3 in 「学ぶ環境」, and 1 and 2 in 「学習者について」 (about the learner). In 「学ぶ環境」, keep the sample's lines that also hold for them, drop those that do not, and add theirs. What their setting relaxes is written here as a line too (for example, "Paper is at hand, so a calculation may take two or three steps on it"); do not edit CLAUDE.md for it, because the engine is the same for every learner and is overwritten by the next version. Leave the lines not asked about yet as 「まだ」, and add one line 「始め方の残り」 listing the items of "After the first lesson" by name, each with 「まだ」. Take an item off when it is settled, declined ones included, and take the line off with the last
3. CURRICULUM.md (from examples/CURRICULUM.md), with the one theme cut into spans
   - Say in one line that you will read for a few minutes. Read one or two well-regarded overviews found by web search (and, if they named a paper or book, its table of contents or abstract), and cut the path to the goal into spans. Each span is one line, and how many lessons it takes is not decided ("One core per lesson (一回に芯は一つ)"). Write only reference names and years that could be confirmed by search
   - Where they stopped goes into the first span. What they already know is left out
   - Write 「テーマの扱い」 (theme handling), only the lines that apply. 「読む形のテーマ」 (the reading-form theme) is for a theme given over to reading formulas; concepts of that theme are never asked by name, so do not mark an ordinary theme with it just because notation is where the learner stops
4. learner/runtime.md (one from examples/runtimes/ that fits the agent currently running). Look at the list of your own tools and fill in the names of the actual tools. For a function that does not exist, write 「無い」 ("none"). Under 「定期実行」 (scheduled runs), write 「まだ」 for all three
5. learner/roles.md (from examples/roles.md): who the checking roles read in place of. Do not ask; derive the values in English from 「学ぶ環境」, the delivered language and what the learner knows, and run python3 tools/roles.py check until it prints ok
6. The empty stores. Put a .gitkeep in notes/, lessons/ and prep/, and in logs/threads.txt write one line with the current time in the learner's time zone, in the form 2026-12-18T22:35+09:00

Then show one confirmation: the spans, and one line with the name, the time zone and the language. Ask what to change. After the reply, fix it, commit and push as in "Writing to main (main に書き込むとき)", and go straight to the first lesson without asking whether to begin. If the push fails, say so in one line and deliver the lesson anyway.

## The first lesson (最初の回)

Read skill: morning-run and start (there is no lesson plan yet, so the morning run cuts the core from the first span in CURRICULUM.md). In its first message, add one line: if a question is hard to understand or an explanation does not fit, say so on the spot, and it is fixed on the spot. At the end of the first answer check, add one line telling them that 「次へ」 ("next", or its one-letter short form) moves on.

## After the first lesson (最初の回のあと)

When the lesson has ended, say in one line that the lesson is saved and what remains is the part that makes the concepts come back, and ask whether to go on now. Then, one at a time

1. What to change after taking a lesson: too easy or too hard, too long or too short, the examples. Fix profile.md, roles.md or the spans accordingly
2. Which fields they know deeply enough that no introductory explanation is needed, and what they would like analogies drawn from or would rather not (wanting to avoid talk of work, etc.). Write these in 「学習者について」
3. The words they see and type most (python3 tools/labels.py, the delivered group and the phrase group), only when the delivered language is neither Japanese nor English. Fix what they would say differently
4. Whether to add a second theme. Recommend running at most two or three in parallel in the first term. The rest go in 「候補」
5. The scheduled runs, as below
6. The public copy: whether to publish notes and lessons with names masked. Say that nothing is published unless they choose it. If they do, have the learner prepare the public repository to copy to, and write 「置き場所」 (locations) in learner/profile.md, and learner/public-copy-names.txt and learner/public-copy-omit.txt (from examples/). If not, write none of the three

Replace each 「まだ」 as it is settled, and push. Close by telling them the words to use, in their own forms: 「次へ」 ("next"), 「次の回」 ("next lesson"), 「復習モード」 ("review mode"), 「弱点克服モード」 ("weakness mode"), 「地図を見せて」 ("show me the map"), 「ノートにして」 ("make it a note"), 「終わり」 ("done"), 「問いを掘りたい」 ("I want to dig into a question"), and, when what they want to learn changes, 「テーマを足したい」 ("I want to add a theme") or 「テーマを掘って」 ("dig for themes"). The curriculum may be rewritten by themselves at any time.

## Setting up the scheduled runs (定期実行を置く)

Read SCHEDULE.md, and set up the runs with the mechanism of the agent written in learner/runtime.md. All three together are the full form. A learner who wants to watch the usage first can begin with the two night runs, or with none and ask for the night's work by hand ("Without scheduled runs" in SCHEDULE.md); say so when you ask.

- The morning lesson is a little before the study time. The two night runs start at 22:00 or later, one hour apart, whatever time the learner goes to bed: they are unattended, and a run started before 22:00 becomes a trial run and saves nothing
- If you have a tool to set them up yourself, show the prompts and then set them up. If not, give the learner the screen to set them up on and the prompts to paste
- If they decline some or all, write 「置かない」 ("not set up") for those in 「定期実行」 in learner/runtime.md, and tell them that after studying, 「記録を整えて」 ("tidy up the records") and then 「仕込んで」 ("prep it") do the night's work
- The night's tools need Python 3.11 or later with tools/requirements.txt. Check that the environment the runs use can install them, in a temporary venv as in ledger.md of skill: night-run, so that the first night does not stop there
- Write the times set up in 「定期実行」 (scheduled runs) in learner/runtime.md and push
