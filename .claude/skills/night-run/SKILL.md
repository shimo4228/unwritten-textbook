---
name: night-run
description: The procedure for the night run and the figure rules. Read for the two nightly scheduled runs (records and review, lessons), when asked 「記録を整えて」「写しを更新して」「仕込んで」, and when drawing a figure during a lesson.
origin: shimo4228
---

# Night run (夜の実行)

"Delivery (届け方)", "After the dialogue (対話のあと)", "Writing to main (main に書き込むとき)", "One exchange (一往復)", "One core per lesson (一回に芯は一つ)", "Reading a miss (外れの読み方)", "Lesson form (レッスンの形)", "Lessons that use formulas (式を使う回)" and "Writing rules (書き方の決まり)" refer to the sections of the same name in CLAUDE.md, and 「朝の実行」 (morning run) refers to the section of the same name in skill: morning-run.

Done every night, split into two scheduled runs. The two are separate sessions and cannot see each other's context. The only thing passed between them is the files pushed to main. The procedure is in a file for each stage; on entering a stage, read that whole file. Push after finishing each stage before entering the next, so that if the run stops partway, everything up to that point is kept.

The records-and-review session (the earlier nightly run; the times are in 「定期実行」 in learner/runtime.md)

1. Turn the dialogue records into notes. [records.md](records.md)
2. Update the public copy. [public-copy.md](public-copy.md)
3. Of the prep ([prep.md](prep.md)), do item 6, the ledger and the event record ([ledger.md](ledger.md)), item 7, the due questions ([due-questions.md](due-questions.md)), and item 8, the question bundles, and push in item 10. Read only these four items of prep.md

The lesson session (the later one)

1. Before starting, check that the date in 「に作った」 ("made on") on the top line of prep/due.md is tonight's date. If it is not, the records-and-review session has not finished up to the ledger. Do not make lesson plans; write this in the final report and end. The next lesson's core cannot be cut without that day's records and ledger. The morning run delivers as best it can even without a lesson plan
2. Using items 1 to 5 of the prep ([prep.md](prep.md)), make the lesson plan for each theme's next lesson, do the retrospective in item 9, and push in item 10. Do not do items 6, 7 and 8. Do not touch the records or the public copy either

Which session it is is written in the words that start the run. A scheduled run where it is not written does the three items of the records-and-review session and then item 2 of the lesson session, in one session.

The split exists so that the lesson plans and the due questions do not read each other, and both read only the records and ledgers put in order that night. Putting the material for both into one context does not fit (docs/origins/night-run.md).

The instruction templates for the checking roles are [verify.md](verify.md) and [solve-draft.md](solve-draft.md), used in item 5 of the prep; [cold-read.md](cold-read.md), used in items 5 and 7; [read-through.md](read-through.md), used in item 5; and [solve.md](solve.md), used in item 7.

How to draw figures and convert them to PNG is in [figure-rules.md](figure-rules.md). When drawing a figure during a lesson, read only this file, and do not apply the distinction between real run and trial run.

## Real run and tonight's date (本番と今夜の日付)

Check today's date and time in the learner's time zone (learner/profile.md). A run that starts between 22:00 and 04:00 the next day in that time zone is a real run (some nights the trigger fires late). If the learner asks in conversation for something like 「記録を整えて」 ("tidy up the records"), do only the stage that puts the records in order; for something like 「写しを更新して」 ("update the copy"), only the public-copy stage; for something like 「仕込んで」 ("prep it"), only the prep (prep.md: items 6 to 8 first, then 1 to 5, then 9 and 10, because the next lesson's core is cut from the ledger those items update); each as a real run. Anything else is a trial run.

Tonight's date is the date of the day the real run started. A real run that starts after midnight is treated as the previous day's night, and the previous day's date is tonight's date. For work asked for in conversation at any other hour, tonight's date is today's date. Use tonight's date as the "today" from which due dates are counted, and as the date written in notes and ledgers.

## Splitting work among workers (担当に分けるとき)

When splitting work into a separate context (subagent), specify the model and have it read the file for that work's stage. Making a new lesson plan or remaking one, and writing the due questions, use the same model as the parent. Checking and updating an existing lesson plan uses the model one step up. Updating the ledger uses the light model; if the ledger does not fit in the context, use the model one step up. The cold reader uses the light model; do not have it read the stage file, and hand it only the instruction template in cold-read.md. The solver also uses the light model; hand only the instruction template in solve.md and the sheet with the answers removed, to two contexts. The verifier for the lesson plan draft, the first-taker and the read-through reader also use the light model; hand each only the instruction template in verify.md, solve-draft.md or read-through.md respectively. The checking roles (the verifier, the cold reader, the first-taker and the read-through reader for the lesson plan draft, and the cold reader and the solver for the due questions) are always put out to a separate context. They only return findings; the parent does the fixing. The templates hold slots <受ける人:…> for who the role reads in place of; hand the text printed by python3 tools/roles.py <template>, which fills them from learner/roles.md. When changing a template or a value in learner/roles.md, test it on the cases first (evals/README.md). Putting the records in order, and the evaluations added to the records, are not split off; the parent does them. Which models "the light model" and "the model one step up" are is in 「別の文脈とモデル」 (separate contexts and models) in learner/runtime.md. If it is not written, use the same model as the parent for all of them. In runs that cannot split work into a separate context, the parent performs each role itself, one at a time, following that role's template.

## Final report (最後の報告)

At the end, write briefly what that session did. The records-and-review session: the records put in order; for the due questions, the number copied, the number taken from the bank, and the number written; the number of the cold reader's findings and the number adopted; the number of the solver's findings, the number adopted, and the number of answers that disagreed; the number of lines added to prep/words.md; and the result of the push. The lesson session: the lesson plans made and the lesson plans updated; for each lesson plan, the number of findings from the verifier, the cold reader, the first-taker and the read-through reader, and the number adopted; sources that could not be read; and the result of the push. On a night that ends without making lesson plans, the reason. For a trial run, also add the trial branch where the copy was put, the lesson plans that would have been made, and the sources read.
