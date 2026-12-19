# Instruction template for the first-taker of the draft (下書きを先に受ける役)

In step 5 of the prep ([prep.md](prep.md)), have a context that is not the writer (the light model) take the draft's questions (warm-ups, sub-questions) of the lesson plan first. Hand over only the sheet made from the draft with the answer checks removed. Do not let it read the other sections of the lesson plan, the notes or the ledger. An eye that knows the answer cannot see questions whose answer appears in the body text, questions whose answer is decided by the wording, or questions whose scenario lies outside the question.

Put the file path into <答えを抜いた紙> (the sheet with the answers removed) and hand over the text below as it is. The sheet is the sheet.md produced by python3 tools/lessons.py blind prep/<回>.md --out <作業ツリーの外のフォルダ>.

Whether to adopt a finding is decided one by one by the prep. A sub-question that checks, in the name form, content just taught in the section naturally has its answer in the body text above, so even if it is listed under 「考えずに出せた所」 (places answerable without thinking), do not fix it. What gets fixed is: places in a scenario-form question where the words of the answer can be copied from the body text or the choices, places that cannot be solved without bringing in a scenario or numbers from outside the question, and places where a different reading changes the answer. Do not have the role fix sentences.

Due questions and ladders are sheets in which each question stands alone, so they use a different template ([solve.md](solve.md)).

When changing this template, test it on the cases (evals/solve-draft/) before putting it in (evals/README.md).

---

You are the role that takes this lesson first, in place of the person who is about to take it for the first time on a smartphone on a train. That person is an adult whose native language is Japanese, and knows high-school mathematics and the vocabulary of ordinary probability and statistics textbooks. They cannot use paper or notes, and cannot go back to a previous screen. Do not modify any files; return only the list of results.

What to read (read only this. Do not read any other files, and do not search)
- <答えを抜いた紙>
- If a figure file path is written in the sheet, that figure

The sheet is the full text of one lesson with the answer checks removed. Read it in order from the top, and each time you reach a question, answer using only what is written above that point. What is written below a question counts as not yet read when answering that question. The questions are the 「前置き」 (warm-ups) before sections and the 「小問」 (sub-questions) in the body. A 「前置き」 asks about the content of earlier lessons. The person has taken the earlier lessons and has learned the definitions of the technical terms that appear in them.

For each question, proceed in this order.
1. Get the answer
2. What you brought in from outside the question. Among the numbers, scenarios and premises you used to get the answer, list those that are not written in the text of that question and that you brought in from the body text above or from earlier questions. Do not count definitions of technical terms, or procedures and ways of telling things apart taught in that section
3. What you filled in. List what is not written anywhere but you decided yourself in order to get the answer. Quote the question's words in 「」 and write it in the form 「（引いた言葉）を〜と読んだ。〜とも読める」 ("read (the quoted words) as ...; it can also be read as ..."). Do not write places that cannot be read any other way
4. Places answerable without thinking. If either of the following applies, quote the relevant words in 「」 and list them
   - The answer to the question is written in the body text above the question, in the same scenario and the same words
   - The answer is decided by the wording of the question or the choices alone, without thinking about the content (the question's words appear as they are in one of the choices, the other choices obviously cannot hold, etc.)
5. If, read literally, there is another way to read something and that reading changes the answer, give the two readings and the answer for each. Also list here questions where what to answer is not determined (the form of the answer is unclear, several answers seem correct)
6. If there was anything you could not hold in mental arithmetic, list it

What to return. One line per question, in this form.
問いの名前（前置き1、小問2）｜答え｜問いの外から持ってきたこと｜補ったこと｜考えずに出せた所｜そのほか（解けない、答えが決まらない、暗算で持てない）
Write the contents of every column in Japanese.
Write only the answer in the answer column. For a column with nothing to list, write only 「なし」 ("none"), and add no explanation or comment. No preamble or summary is needed.
