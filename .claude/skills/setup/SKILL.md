---
name: setup
description: The procedure for starting. Read when first spoken to in a repository that has no learner/profile.md yet, and when the learner says something like 「はじめる」「セットアップ」「設定を見直したい」「テーマを足したい」. In dialogue with the learner, writes together the learning environment, background, curriculum and run environment, and sets up the scheduled runs.
origin: shimo4228
---

# Starting (始めるとき)

「学ぶ環境」 (the learning environment) refers to the section of that name in learner/profile.md (examples/profile.md if it does not exist yet); "One exchange (一往復)", "One core per lesson (一回に芯は一つ)", "Changing the rules (決まりを変えるとき)" and "Writing to main (main に書き込むとき)" refer to the sections of those names in CLAUDE.md.

This system assumes that the person learning brings their own problems. What to learn, where they are stuck, and in what environment they learn are said by the person learning; we listen and give it shape. What we take on is the work (looking things up, cutting into spans, writing questions, re-asking after an interval); the person learning decides. The dialogue in this procedure also proceeds with that division.

## How to proceed (進め方)

- Ask one thing at a time. Ask the next after receiving the answer ("One exchange (一往復)"). Where there is a choice, give numbered choices
- Write the answers in the person's own words as far as possible. Rephrase into our words only when showing it for confirmation just before writing it to a file
- Leave blank what they cannot say, and go on. The night run and the dialogue fill in what is learned in later lessons
- Each time a file is written, show its content briefly and ask what to fix
- When learner/profile.md already exists, ask only about the parts they want to review, and fix those

## What to ask (聞くこと) (in this order)

1. What they want to learn, and why. A question on their mind now, papers or books they want to be able to read, things they want to be able to do. Two or three are fine. For each one, ask what they want to be able to do when it is finished (the goal). If it is hard for them to put into words, ask whether you may read what they have at hand (past conversations, repositories, folders) and propose candidates; if they agree, enter skill: theme-dig
2. Where they are stuck now. Places where they tried to learn before and gave up, things they feel weak at, places where their hands stop when reading. Ask within what they themselves know. If they cannot say, list two or three concepts that come before what they want to learn, and have them choose which ones are shaky
3. What they already know deeply. Ask which fields need no introductory explanation
4. The learning environment. When, where, with what, and for how long at a time. Whether paper or memos can be used. What they type replies on. Show 「学ぶ環境」 in examples/profile.md, and ask which lines are the same, which differ, and which to add
5. Material for examples. What they would like analogies drawn from, and what they would rather not (wanting to avoid talk of work, etc.)
6. The name they want to be called, the time zone where they live, and the language they want lessons delivered in (if they do not say, the language they are speaking to you in now)

## What to write (書くもの)

Turn what was heard into files in the following order. For each, copy the template first and then rewrite it.

1. learner/profile.md (from examples/profile.md). Write the name, the time zone (e.g. Asia/Tokyo) and the delivered language (「届ける言語」) in 「学習者」 (learner), 4 in 「学ぶ環境」, and 1, 2, 3 and 5 in 「学習者について」 (about the learner)
   - learner/labels.json, the table of headings and marks in the delivered language (the keys and their meanings are in tools/labels.json; python3 tools/labels.py prints them). For Japanese, run python3 tools/labels.py init ja and leave it as it is. For any other language, run python3 tools/labels.py init en and rewrite every value into the delivered language yourself, in the ordinary words a learner of that language would expect on a small screen; keep the placeholders (<n>, {month}, {day}) and the leading "- " of line marks as they are. For phrase.next_short, write one Latin letter: the initial of phrase.next as the learner would type it in Latin letters (romanized, for a language not written in them), so it can be sent with one tap. Show the learner the forms they will see and type most (the delivered group and the phrase group) and fix what they would say differently. Then run python3 tools/labels.py check until it prints ok. From here on, write the headings and line heads of learner/profile.md, CURRICULUM.md and the notes in these forms (the templates in examples/ show the Japanese forms)
   - Where 「学ぶ環境」 differs greatly from the sample (paper can be used, the screen is large, they type on a keyboard, one session is long), list together with them the engine rules that no longer fit. For example, if paper can be used, "keep numbers few enough to hold for mental arithmetic" can be relaxed. Fix the parts it is decided to fix in the order of "Changing the rules (決まりを変えるとき)", and write the reasons in docs/origins/. Parts that cannot be settled are left unfixed at the start, and fixed from where trouble shows up in lessons
   - learner/roles.md (from examples/roles.md): who the checking roles (cold-read.md, solve.md, solve-draft.md, read-through.md in skill: night-run, and ladder.md in skill: weakness-mode) read in place of — where they read, their language, what they know, and a few course terms. The templates hold only slots for these; write the values in English to fit the learner's 「学ぶ環境」, 「届ける言語」 and themes, and run python3 tools/roles.py check until it prints ok. The sample values were tested with the cases in evals/; a learner whose environment differs starts from their own values and fixes them where the roles miss
2. CURRICULUM.md (from examples/CURRICULUM.md). Cut what they want to learn from 1 into themes and spans
   - For each theme, read one or two well-regarded overviews found by web search (and, if the learner named papers or books they want to read, their tables of contents or abstracts too), and propose a plan that cuts the path to the goal into spans. Each span is one line, and how many lessons it takes is not decided ("One core per lesson (一回に芯は一つ)"). Write only reference names and years that could be confirmed by search
   - The stuck points raised in 2 go into the first span of that theme, or a foundation theme is set up before it. The fields from 3 are left out of the spans
   - Show the plan and have the learner decide what to add, cut, or reorder. Recommend running at most two or three themes in parallel in the first term. Put the rest in 「候補」 (candidates)
   - Write 「テーマの扱い」 (theme handling): themes that use formulas, themes that are the foundation for calculation, themes that handle reading forms of formulas, themes where research moves fast, and themes where the papers themselves are read, only those that apply
3. learner/runtime.md (one from examples/runtimes/ that fits the agent currently running). Look at the list of your own tools, and fill in 「届ける道具」 (delivery tool), 「対話の記録」 (dialogue record), 「別の文脈とモデル」 (separate context and models) and 「調べる道具」 (research tools) with the names of the actual tools. For a function that does not exist, write 「無い」 ("none")
4. Ask whether to use the public copy. If so, have the learner prepare the public repository to copy to, and write 「置き場所」 (locations) in learner/profile.md, and learner/public-copy-names.txt and learner/public-copy-omit.txt (from examples/). If not, write none of the three
5. Create the empty stores. Put a .gitkeep in notes/, lessons/ and prep/, and in logs/threads.txt write one line with the current time in the learner's time zone, in the form 2026-12-18T22:35+09:00
6. Commit and push as in "Writing to main (main に書き込むとき)"

## Setting up the scheduled runs (定期実行を置く)

Read SCHEDULE.md, and set up the three runs (the morning lesson, the night records and review, the night lesson prep) with the mechanism of the agent written in learner/runtime.md.

- Decide the times from the study time asked in 4. The morning lesson a little before the study time; the two night runs before bed and one hour after that
- If you have a tool to set them up yourself, show the prompts and then set them up. If not, give the learner the screen to set them up on and the prompts to paste
- Write the times set up in 「定期実行」 (scheduled runs) in learner/runtime.md and push

## The first lesson (最初の回)

Once setup is done, tell them the following three things briefly, and ask whether they want to take the first lesson now. If they say yes, read skill: morning-run and start (there is no lesson plan yet, so the morning run cuts the core from the first span in CURRICULUM.md).

- Words to use　「次の回」 ("the next lesson"), 「復習モード」 ("review mode"), 「弱点克服モード」 ("weakness mode"), 「地図を見せて」 ("show me the map"), 「ノートにして」 ("make it a note"), 「問いを掘りたい」 ("I want to dig into a question")
- If a question feels hard to understand, or an explanation does not fit, say so on the spot. That question is fixed on the spot, and anything that concerns the rules is fixed on the system's side in the order of "Changing the rules (決まりを変えるとき)"
- The curriculum may be rewritten by themselves at any time. When what they want to learn changes, say 「テーマを足したい」 ("I want to add a theme"). If the theme to add is not decided, say 「テーマを掘って」 ("dig for themes")
