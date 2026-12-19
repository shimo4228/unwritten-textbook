---
name: weakness-mode
description: The procedure for weakness mode. Read when the learner says 「弱点克服モード」. A concept that keeps missing is rebuilt from a single move, within the same day, with a ladder of questions made on the spot.
origin: shimo4228
---

# Weakness mode (弱点克服モード)

「学ぶ環境」 (the learning environment) refers to the section of that name in learner/profile.md; "One exchange (一往復)" and "Reading a miss (外れの読み方)" to those in CLAUDE.md; 「朝の実行」 (morning run) to that in skill: morning-run; and 「復習モード」 (review mode) to that in skill: review-mode.

Where the learner gets stuck changes with how they miss that day, so the ladder of questions is built on the spot when called.

## Entering

- The concept is the one the learner names. If they do not name one, tell them the first candidate from python3 tools/recall.py weak that has not yet been handled that day, and start. If there are no candidates, say so and stop
- Use the concept's name exactly as in the records (in the form weak and history output)
- In a run where no lesson has been delivered yet, if the learner's first message was 「弱点克服モード」 ("weakness mode"), do item 1 of 「朝の実行」 (check the date and time in the learner's time zone) before starting. If they say 「本文へ」 ("to the main text"), carry out 「朝の実行」 from item 2 and deliver

## Building the ladder

- Build the whole ladder before starting, and do not build any while giving it. Hand the building and the reviewing each to a separate context (subagent), both on the same model as the parent. For the instructions, fill the two templates in [ladder.md](ladder.md) with the concept's name, today's date in the learner's time zone, today's way of missing (if that day's exchanges include a miss on this concept, the question and the learner's answer and words, in two or three lines; if not, 「無し」 ("none")), and the location (outside the working tree), and hand them over. When the builder has finished writing, hand only the file of questions without answers to the solvers (two on the light model; the solve.md template in skill: night-run), at the same time as to the reviewer. The parent decides one by one whether to adopt the solvers' findings (what they filled in, sentences and numbers not used, disagreements in the answer), puts them into the ladder, and then gives it
- While it is being built, any due questions remaining for that day may be given as review-mode questions
- In runs where subagents cannot be used, the parent writes the ladder only to the location, following the builder's template, rereads it once against the points of the reviewer's template, and then gives it (the solvers are skipped). Before the first question, say in one line that you built and reviewed it yourself

## Giving it

- On starting, tell the learner the concept's name and the ladder's judgement of 「止まっている所」 (where it is stuck) in one or two sentences
- Give the ladder in order, one exchange at a time, as it is. If a miss is on the question side, fix it and ask again as in "Reading a miss (外れの読み方)"
- Give the single-move questions in order. On a miss, return the answer and, in one sentence, the way of going wrong that the chosen option stands for; after other questions have come in between, give the 「場面を替えた形」 (changed-scenario form) of that move. On a pass, go on to the remaining single-move questions
- Once all the single-move questions have been passed, give the bridge (if there are two, the one that leaves blank the move that missed more; passing one is enough) and then the first of the whole form, in that order, with nothing shown
- If the changed-scenario form, the bridge or the first of the whole form misses, return the answer and end that concept for that day. If the first of the whole form misses on the question side, ask again with the second
- The questions put in between are the remaining due questions for that day, given as review-mode questions. If none remain, first give a later single-move question from the ladder and then come back. If there is nothing at all to put in between, give the changed-scenario form straight away
- When ending the concept, tell the learner in one line the move it stopped at, how far it passed, and the scenario of the first of the whole form, and stop. If the learner says so, go on to the next concept

## Checking later that day

For a concept that passed with nothing shown up to the first of the whole form, within the same session, when the learner enters review mode after other questions have come in between, or says they want to check, give the second of the ladder's whole form once, first, without counting it toward the number of items. Give it with nothing shown, and say in a word whether it passed or missed. Even if it misses, that is the end for that day. Do not give it in another session (the ladder is outside the working tree and cannot be read from other sessions). Checking across days is left to the due questions.

## Ending

End when the learner says something like 「終わり」 ("done") or 「本文へ」 ("to the main text"). The results and assessment are written by the night run from the records (what goes into the note is in "What goes into the note (ノートに整える中身)" in CLAUDE.md; the assessment is in ledger.md in skill: night-run).
