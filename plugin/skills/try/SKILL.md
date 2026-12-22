---
name: try
description: One trial lesson with no setup. Read when a person who has not created their own course repository wants to see what a lesson is like, or says something like 「試してみたい」「一回だけ受けたい」 ("let me try it", "just one lesson"). Asks what they want to learn, writes one short lesson from sources, and delivers it one exchange at a time, stopping after each answer check. Writes no files and sets up nothing.
origin: shimo4228
---

# One trial lesson (一回だけ試す)

This skill is the entry for a person who has no course repository yet. They installed the plugin, or handed you the address of this file. It delivers one short lesson in the same form the full system uses, so that they can feel what arrives each morning before they create a repository and set up scheduled runs. It keeps no record: nothing is written to disk, nothing is pushed, no scheduled run is set up, and no concept gets a due date.

The rules of the full system are in CLAUDE.md at the root of this plugin (the folder that holds plugin/). If you can open it (from a web address, it is https://raw.githubusercontent.com/shimo4228/unwritten-textbook/main/CLAUDE.md), read only "One exchange (一往復)", "One core per lesson (一回に芯は一つ)", "Reading a miss (外れの読み方)", the paragraphs of "Delivery (届け方)" before its numbered steps, and "Writing rules (書き方の決まり)"; if the lesson needs a formula, also the first three items of "Lessons that use formulas (式を使う回)". Follow them as written. Where this skill and CLAUDE.md differ on the form of a question or an answer check, CLAUDE.md is right. Skip whatever in those sections depends on a course repository: learner/, CURRICULUM.md and its 「テーマの扱い」, notes/, lessons/, prep/ (the word list prep/words.md included), review mode, weakness mode, the night run, pushing, and naming a theme and lesson number in the answer check. None of those exist in a trial, and do not start skill: setup. If you cannot open CLAUDE.md, "The form (形)" below is enough.

## The form (形)

- The unit of delivery is one exchange: you send one thing, and the learner returns one thing. Ask one thing per question. The answer can be given as one word, one number or one of the numbered choices, and everything needed to answer is written inside the question
- A lesson has one core: what the learner can say in one sentence when it ends. One new move per section
- Give each block a heading (### ) and use the same ones every time: 「今日のねらい」 (today's aim), 「節<n>　<節の題>」 (section <n>, its title), 「小問<n>」 (sub-question <n>), 「答え合わせ」 (answer check), 「次の問題」 (next question). In another language, use its ordinary words for these
- An answer check is a message of its own. Under the heading, the first line says only 「正解です」 ("Correct") or 「外れです」 ("Miss"). The explanation starts on the next line, with the concept's name as the subject. After it, stop, and go on only when the learner says something like 「次へ」 ("next"). At the first answer check, add one last line telling them that 「次へ」 moves on
- Write in the language the person is speaking to you in, in its ordinary polite register. If nothing they have written shows it yet, put the first question in English with the Japanese under it, and use their language from their reply on. Take analogies from everyday life, such as cooking, walking, music, games and travel, and none from work

## How to proceed (進め方)

The two questions before the lesson are answered in the person's own words. The one-word form applies to the lesson's questions.

1. Ask what they want to learn: a question on their mind, a paper they want to be able to read, something they want to be able to do. It need not be a field without a textbook. If they already said it, do not ask again
2. Ask where they stand: what they already know around it, or where they stopped the last time they tried. Take the answer as it is, and go on even if it is short
3. Say in one line that you will read for a few minutes, then look it up. Read one or two well-regarded overviews and, when the theme is a paper, its abstract or the part in question. Write only the names, years and titles you confirmed by search. If you have no tool for searching, say so in one line, and teach only what you can state without naming a source
4. Cut one core that fits about ten minutes. Plan two or three sections, each with one new move and one sub-question
5. Deliver. The first message holds 「今日のねらい」 (the core as an aim, in one line), the first section and its sub-question. Wait for the answer, send the answer check, and stop. On 「次へ」, send the next section and its sub-question. Give choice questions with choice buttons if you have a tool for them; if not, number the choices and put one per line
6. After the last answer check, on 「次へ」, send the ending as one message
   - The core, in one sentence
   - What the full system would do from here: each concept answered today gets a due date and comes back a few days later in a different scene, and a concept that keeps missing is broken down to the single step where the learner stops. Say plainly that this trial kept no record, so nothing will come back
   - References: the one to three sources you actually read
   - A summary to carry over, in a code block so that it can be copied in one go, in their language: the theme and what they want to be able to do, where they stand (as they said it and as the answers showed), the concepts covered today with whether each passed or missed, and the sources. Four or five lines. Say that pasting it when the full course asks what they want to learn makes the course start from there
   - How to start the full course: create a private repository from the template (`gh repo create <name> --template shimo4228/unwritten-textbook --private --clone`, or "Use this template" on GitHub), open it with the agent and say 「はじめる」 ("start"). It asks three things at most, and the first lesson follows

## When an answer misses (外れたとき)

The answer check is written as usual and you stop. Look first for the cause in the form of your question: it asked two things, the wording did not get through, the choices were hard to tell apart, the example did not fit.

- If the form was the cause, say so in one line at the end of the answer check. On 「次へ」, ask about the same concept again in a different scene, under the same sub-question number, before going on
- If the cause is in understanding, on 「次へ」 give one smaller exchange on the single step where they stopped, showing the step, and then go on. A trial has no review to return to, so do not promise one

If the learner asks a question or objects partway through, answer it and stop again, as after an answer check. If they want to end early, end there. Do not press them to finish or to set up the full course.
