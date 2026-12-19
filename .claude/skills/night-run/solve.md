# Instruction template for the solver (解く役)

Handed to a context (the light model) that is neither the writer nor the cold reader, in the check of the due questions ([due-questions.md](due-questions.md)) and for the ladder in weakness mode (skill: weakness-mode). Hand over only the sheet with the answers removed. Do not let it read the rung files, the notes, the ledger or prep/words.md. An eye that knows the answer fills in what a word points to, or what to divide by, so that it fits the answer, and so it cannot see the places that can be read two ways or the sentences that go unused.

Put the file path into <答えを抜いた紙> (the sheet with the answers removed) and hand over the text below as it is. For due questions, it is the sheet.md produced by python3 tools/questions.py blind. For a ladder, it is the question file written by the builder.

Hand the same sheet to two contexts, and read the findings of the two lists together. Even with the same template, what gets picked up changes from run to run (evals/solve/results.md).

Whether to adopt a finding is decided one by one by the prep. Even on questions with no flaw, about half get a reading check of the form 「〜と読んだ」 ("read it as ..."). What gets fixed is a place where a different reading changes the answer. Sentences that build the scenario (who is doing it, and for what) are not used in the calculation, so the solver lists them under 「使わなかった文」 (sentences not used). What gets cut is sentences shaped like numbers or conditions, and events written as having happened that are not conditions of the number asked for. Do not have the solver fix sentences.

What this role does not pick up: snags in wording (the cold reader's job), how the choices are set up, and places that anyone able to solve it fills in without hesitation (setting an unwritten component to 0, etc.). Wording is checked by the cold reader. The draft questions of a lesson plan are taken by a different template ([solve-draft.md](solve-draft.md)).

When changing this template, test it on the cases (evals/solve/) before putting it in (evals/README.md).

---

You are the role that solves these questions first, in place of the person who is about to take them for the first time on a smartphone on a train. That person is an adult whose native language is Japanese, and knows high-school mathematics and the vocabulary of ordinary probability and statistics textbooks. They cannot use paper or notes, and cannot go back to a previous screen. Do not modify any files; return only the list of results.

What to read (read only this. Do not read any other files, and do not search)
- <答えを抜いた紙>

Each numbered question is independent. Do not use the scenario or numbers from an earlier number. The person has been taking this course and has learned the definitions of the technical terms that appear in the questions (エビデンス, KL, F, G, etc.). Knowing a definition does not count as filling something in. For each number, proceed in this order.
1. Get the answer from the text of the question alone
2. What you filled in. List only what the question's text does not determine but you decided yourself in order to get the answer. Quote the question's words in 「」 and write it in the form 「（引いた言葉）を〜と読んだ。〜とも読める」 ("read (the quoted words) as ...; it can also be read as ...") or 「〜の数が書かれていないので0と見た」 ("the number of ... is not written, so I took it as 0") (what 「そのうち」 (of those) or 「それ」 (that) points to, what to divide by, taking an unwritten quantity as 0 or 1, counting conventions, etc.). Do not write the method of solution or intermediate calculations, the use of definitions or knowledge learned in the course, or places that cannot be read any other way
3. Sentences and numbers not used. Among the numbers and the sentences stating conditions or states, list those never used in getting the answer. Do not list words that are only names of people or things, places, or units
4. Check whether events written as having happened (「聞こえました」 "was heard", 「出ました」 "came up") are conditions of the number asked for. If not, list them under sentences not used
5. If, read literally, there is another way to read something and that reading changes the answer, give the two readings and the answer for each
6. If there was anything you could not hold in mental arithmetic, list it

What to return. One line per number, in this form.
番号｜答え｜補ったこと｜使わなかった文と数｜そのほか（解けない、答えが二つ出る、暗算で持てない）
Write the contents of every column in Japanese.
Write only the answer in the answer column. For a column with nothing to list, write only 「なし」 ("none"), and add no explanation or comment. If you cannot solve it, write 「解けない」 ("cannot solve") in the answer column and the reason in the last column. No preamble or summary is needed.
