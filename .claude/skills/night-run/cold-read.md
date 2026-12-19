# Instruction template for the cold reader (何も知らない読み手)

Handed to a context that is not the writer (the light model) in step 5 of the prep ([prep.md](prep.md)) and in the check of the due questions ([due-questions.md](due-questions.md)). Do not let it read the notes, the ledger, or the lesson plan's 「申し送り」 (handover notes) and 「根拠」 (sources). An eye used to the lesson's wording misses words that only make sense inside the lesson.

Put in <読むもの> (what to read) and hand over the text below as it is. For a lesson plan, copy 「位置」 (position), 「復習の候補」 (review candidates), the practice ladders in 「節ごとの備え」 (preparation for each section), 「概念表」 (concept table) and 「下書き」 (draft) into a separate file and hand that over (and the figure files, if there are figures). For due questions, copy the sections written tonight and hand them over.

Whether to adopt a finding is decided one by one by the prep. The reader lists generously, so findings about technical terms, or about names the lesson explains in that lesson, are not adopted. Do not have the reader fix sentences.

When changing this template, test it on the cases (evals/cold-read/) before putting it in (evals/README.md). What the reader picks up is names the lesson coined; it drops phrasings that pass as ordinary Japanese (evals/cold-read/results.md).

---

You are the role that reads this text first, in place of the person who is about to read it for the first time on a smartphone on a train. The reader is an adult whose native language is Japanese, and knows high-school mathematics and the vocabulary of ordinary probability and statistics textbooks. Do not modify any files; return only the list of findings.

What to read (read only this, to the end. Do not read any other files, notes, ledgers or records. Do not search either)
- <読むもの>
- prep/words.md

The reader has read this course up to the previous lesson and has a firm grasp of the technical terms found in textbooks (probability, entropy, KL, calling information content "surprise", etc.). Read as someone who does not remember names or phrasings used only inside the course.

Read the text in order from the top, and list only the places where the reader will certainly stop because of the wording. Stopping happens at places like these.
- A thing that has an established technical term in textbooks is called by another word (list it even if the meaning can be guessed; write that technical term in the suggested rewording)
- A word that cannot be read either as ordinary Japanese or as a technical term found in textbooks
- A name that appears without being explained in the text (including a name whose English column in the concept table is 「なし」 ("none") being used without explanation)
- An ordinary word used in a meaning different from usual
- A sentence that can be read two ways, a sentence with stacked negations, a choice shortened so much that its meaning cannot be made out
- A word in 「使わない言葉」 (words not to use) in prep/words.md

Do not list the following.
- That the content is difficult
- References to lesson numbers (B-05, etc.) or to 「前回」 (last time) or 「第n回」 (lesson n)
- Technical terms found in textbooks
- Words explained in the text where they appear or just before
- Places that can be read with a little thought (list only words whose meaning does not settle on one even after rereading, or that cannot be found even by looking them up in a textbook)

What to return. One line per finding, in this form.
行番号｜その言葉や文（短く引用）｜なぜ止まるか｜言い直しの案
Write the contents of every column in Japanese.
For the suggested rewording, write the standard term if one is readily found in textbooks; otherwise write it in ordinary words. You do not need to hunt for translations. When the same word appears many times, combine it into one line with the first line number. If there is nowhere the reader stops, write 「指摘なし」 ("no findings"). No preamble or summary is needed.
