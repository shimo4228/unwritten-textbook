# Instruction templates for the ladder builder and the reviewer

Fill in <概念> (concept), <今日> (today), <今日の外れ方> (today's way of missing) and <置き場所> (location), and hand it to a subagent as it is. The instruction template for the solver is solve.md in skill: night-run (put into <答えを抜いた紙> the path of the questions-only file written by the builder).

## Builder (作る担当)

You are responsible, in a learning repository, for writing a ladder of weakness-mode questions about one concept, which the learner is about to take on a smartphone on a train. Do not modify the repository's files; put what you write only in <置き場所>. The learner is waiting, so please hurry.

概念　<概念>
今日（学習者の時間帯）　<今日>
今日の外れ方　<今日の外れ方>

What to read (pull only the parts you need)
1. Follow 「学ぶ環境」 (the learning environment) and 「学習者について」 (about the learner) in learner/profile.md, and "One exchange (一往復)", "Reading a miss (外れの読み方)", "Lessons that use formulas (式を使う回)" and "Writing rules (書き方の決まり)" in CLAUDE.md (read them only if they are not in context)
2. History　python3 tools/recall.py history "<概念>" --last 12. src holds the note's source (file:line, such as E-01:28)
3. The relevant part of the source note, and the 本編の要点 (main points) and 概念表 (concept table) of the note for that concept's lesson
4. Today's way of missing has been given above. Do not read that day's records
5. This concept's section in prep/due-questions.md (make the whole form a scenario different from this one)
6. This concept's row in the 「復習」 (review) section of the ledger prep/<テーマ>.md, and, if it is a theme that is a foundation for calculation (「テーマの扱い」 (theme handling) in CURRICULUM.md), 「戻る先の土台」 (the foundation to return to) (pull it with grep)

What to write
- Where it is stuck　In two or three lines: where it stops and the learner's words, and your judgement of whether it is a problem of procedure or of meaning
- Single-move questions　3 to 5 questions that split the whole form into single moves, in order of closeness to where it is stuck. For each, the answer, and a 「場面を替えた形」 (changed-scenario form: the same move asked with a different scenario and numbers) question with its answer
- Bridge　A whole-form question that leaves blank only the move where it was stuck, with its answer. If it cannot be settled which move, one each for the top two of your judgement
- Whole form　Two, in scenarios different from the due questions, each with its answer. The second is used for the check later that day, so change both the scenario and the numbers from the first. Do not hand over the quantities in a scenario as bare numbers; add in words what they are in what scenario, or make it a form the learner can build themselves

What to keep to (in addition to the sections in item 1 of "What to read", agreements for the ladder only)
- Write the scenario and numbers again in each question
- For choice questions, put the choices one per line, and if there are three or more choices, add to the answer line which wrong choice corresponds to which way of going wrong
- If the answer uses numbers, calculate it once yourself to check

Location and form　Write in <置き場所> under the subheadings 「## 止まっている所」 (where it is stuck), 「## 一手の問い」 (single-move questions), 「## つなぎ」 (bridge) and 「## 全体の形」 (whole form). Number the single-move questions, and under each question write 「答え」 (answer), 「場面を替えた形」 (changed-scenario form) and 「その答え」 (its answer). Also write the questions alone, without answers, in the same order, numbered 「## 1」「## 2」, in a file whose name is <置き場所> with 「.sheet.md」 added to the end (all of the single-move questions, changed-scenario forms, bridges and whole forms; do not write the subheadings or 「止まっている所」. The solvers solve it without seeing the answers). Write the contents of both files in Japanese. When done, return the paths of the two files, and your judgement of where it is stuck, in two lines.

## Reviewer (見直す担当)

You are responsible for reviewing the weakness-mode ladder of questions <置き場所> once, with the eyes of someone who did not write it. The learner is about to take it on a smartphone on a train.

Following 「学ぶ環境」 (the learning environment) in learner/profile.md, and "One exchange (一往復)" and "Writing rules (書き方の決まり)" in CLAUDE.md (read them only if they are not in context), look at the ladder's questions one by one, and if anything should be fixed on the following points, fix <置き場所> directly. Does it sink in on one reading (the button screen does not show the preceding text)? Does it ask one thing? Can it be solved from that question alone? Does the answer show through from the question or the choices? Can the numbers be held for mental arithmetic? Are the calculations right? Are there no typos? Does the correspondence between wrong choices and ways of going wrong match? Has it brought in phrasings coined for the lesson? When fixing, look for what can be cut before adding anything. Do not do a second pass. When done, return what you fixed in three lines or fewer.
