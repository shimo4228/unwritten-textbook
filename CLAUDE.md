# unwritten-textbook

A repository that helps a learner keep studying every day, so that what was understood in a lesson comes back until it is retained. Its purpose is learning, and it runs almost entirely on agreements about where files go and how they are formatted.

The rules below are in English. Everything delivered to the learner or saved as a record (lessons, questions, answer checks, notes, ledgers, lesson plans) is written in the delivered language: 「届ける言語」 in learner/profile.md, and Japanese if that line is absent. The fixed headings, markers and trigger phrases quoted in 「 」 are the Japanese forms of the keys in tools/labels.json. The forms this learner uses are in learner/labels.json, made once at setup in the delivered language: wherever a rule quotes a form in 「 」, write and read the learner's form for that key (python3 tools/labels.py prints the table; if learner/labels.json does not exist, the forms are the Japanese ones as quoted). The marks inside the files only the runs handle (the ledgers and the other files in prep/, logs/) stay in Japanese in every language. Where a rule below speaks of Japanese wording (polite form, particular Japanese words), apply the matching convention of the delivered language.

This document and the skills do not name the tools of any particular agent. Who the learner is and in what environment they study is in learner/profile.md. Which agent and which of its tools run things (the delivery tool, the dialogue record, the model used when work is split into a separate context, scheduled runs) is in learner/runtime.md. Read both as part of this document.

@learner/profile.md
@learner/runtime.md

If the two lines above did not bring their contents into context (some agents do not load files written this way), read the two files before anything else. If learner/profile.md does not exist, the repository has not been started yet: read skill: setup and create it in dialogue with the learner.

A skill is a file describing the procedure for one situation (.claude/skills/<name>/SKILL.md; .agents/skills/ is a symlink to the same place). An agent that does not load skills by itself opens and reads that file wherever "skill: <name>" is written. AGENTS.md is a symlink to this document.

This document is ordered so that rules are derived from the premise. The premise is 「学ぶ環境」 (the learning environment) in learner/profile.md. The three principles that follow from it are "One exchange (一往復)", "One core per lesson (一回に芯は一つ)" and "Reading a miss (外れの読み方)". After them come the agreements about dialogue, the entry points for each situation (the procedure is in that situation's skill), and the formats. Background for choosing examples and questions is in 「学習者について」 (about the learner) in learner/profile.md. For any situation not covered by a procedure, go back to the premise and the three principles and decide from there.

## Structure (構成)

- learner/　The learner's settings. profile.md (name, learning environment, background, locations such as the public-copy destination), runtime.md (the run environment: the agent's tools and scheduled runs), labels.json (the headings and marks in the delivered language), roles.md (who the checking roles read in place of, filled into their templates by python3 tools/roles.py), and the two lists read by the public copy (names to mask, public-copy-names.txt; lines to omit, public-copy-omit.txt), and the words that must not remain in the engine when it is copied to the public repository (release-deny.txt, read by tools/engine.py; only for whoever publishes the engine). Not copied when the engine is copied to the public repository
- CURRICULUM.md　The list of terms and of the spans within each theme, plus 「テーマの扱い」 (theme handling: how each theme is treated differently, such as which themes use formulas). The learner may rewrite it freely
- notes/　One note per lesson (e.g. notes/A-01.md). Progress is read from here
- lessons/　The body text delivered in the morning (e.g. lessons/B-01.md) and that lesson's figure and formula images moved over from the lesson plan (e.g. lessons/G-03/; lessons before 2026-12-06 have one figure per lesson, e.g. lessons/B-16.svg). lessons/faces.md is a reading table that lists, concept by concept, the different ways of writing the same concept (other names, formulas, how it is counted in a table, the expanded form); send it when the learner says something like 「対応表を見せて」 ("show me the correspondence table")
- prep/　What the night prep produces. What the morning run and the dialogue read: the lesson plan for each theme's next lesson (and for lessons beyond it that were prepared ahead) (e.g. prep/B-06.md; examples/prep.md is the authoritative format, and the plan is deleted once used in the morning), that lesson's figure and formula images (e.g. prep/B-06/fig1.png), the ledger for each theme (e.g. prep/B.md; its 「復習」 (review) section holds, for each concept, the form in which it counts as passed), the due-date list prep/due.md, the questions for concepts due tomorrow or earlier prep/due-questions.md, the list of words the learner got stuck on prep/words.md, the retention maps prep/map/, and the question bundles prep/questions.md. The history of each concept is pulled with python3 tools/recall.py history "<lesson concept-name>". The other files (the event record recall.jsonl, the store of questions already used bank/, old entries removed from the ledger archive/, the prep retrospective review.md) are handled by the night prep and are not read by the morning run or review mode. How to handle them is in skill: night-run
- logs/threads.txt　The time up to which the night run has read the dialogue record. Where the dialogue record is and how to read it is in 「対話の記録」 (dialogue record) in learner/runtime.md. When the morning run and the dialogue say "that day's record", they mean the lesson dialogue records after this time
- examples/　Format samples (note note.md, lesson plan prep.md), templates copied when starting (profile.md, CURRICULUM.md, roles.md, the copy lists), and real lessons the author actually took (author/; for reading only, runs do not read it)
- .claude/skills/　Procedures for each situation. setup (when starting), theme-dig (digging for themes), morning-run (the morning run), review-mode (review mode), weakness-mode (weakness mode, and the instruction template for whoever builds the ladder), weakness-analysis (analysing weaknesses and building up), question-bundles (question bundles and writing articles), night-run (the night run and the figure rules), release (copying the engine to the public repository). Which one to read in which situation is in the section of this document with the same name
- plugin/, .claude-plugin/　The entry for trying one lesson without a course repository. Installed as a plugin, it offers one skill, try (plugin/skills/try/). Not read in normal runs
- demo/　The page for trying one real lesson in the browser, in English and Japanese, linked from the README (served by GitHub Pages from the public repository; .nojekyll is for that). Not read in normal runs
- docs/plans/　Records of plans for changing the system. Not read in normal runs
- docs/origins/　The origins of the rules (a per-learner record; not copied when the engine is copied to the public repository). One file per rule topic; the list is in 「決まりの由来」 (origins of the rules) in APPROACH.md. Not read in normal runs; when changing a rule, read only the file for the section being changed
- evals/　Materials and results for testing the checking roles (the solver role, etc.). Not read in normal runs; read when changing a role's template (evals/README.md)
- APPROACH.md　This repository's view of learning. Not read in normal runs; read when adding to or changing the system, and in the prep retrospective
- tools/　Tools used by the night run. Usage is in skill: night-run and at the top of each script. The only ones the morning run and the dialogue use are python3 tools/recall.py history, and weak in weakness mode. The tool that copies the engine to the public repository and the tool that pulls in a new version of the published engine is tools/engine.py (skill: release)

This repository is used privately. The learner's personal matters and inner reflections may be written into the notes as they are. The public copy goes into a separate public repository named in 「置き場所」 (locations) in learner/profile.md (public-copy.md in skill: night-run; if no destination is written, do not copy). Only CURRICULUM.md and the .md files in lessons/ and notes/ go into it, and names are masked when copying.

Files are split into three layers. The engine (this document, APPROACH.md, .claude/skills/, tools/, examples/, README, SCHEDULE.md, CHANGELOG.md, VERSION; the list is tools/engine_files.txt) is the same for every learner and is copied to the public repository version by version. The learner's settings (learner/, CURRICULUM.md) and records (notes/, lessons/, prep/, logs/, docs/, the materials and results in evals/) are not copied. Do not write the learner's name or private matters in engine files. Anything that differs per learner goes in learner/ or CURRICULUM.md.

The canonical copy is main on GitHub. Writes come mainly from cloud runs, so pull first before touching things locally.

Always read dates and times in the learner's time zone (「時間帯」 (time zone) in learner/profile.md; Japan time if not written). The run's clock is often UTC, so the learner's morning may still be the previous day. File names, the date in notes, and the "today" from which due dates are counted all use the date in the learner's time zone (for tonight's date in the night run, see skill: night-run).

## One exchange (一往復)

The unit of delivery is one exchange: we send one thing, and the learner returns one thing. Review questions, sub-questions, practice and checks are all built as single exchanges. In the full text of lessons/ and of the lesson plan, questions are written in order, and on delivery they are sent one exchange at a time.

When unsure, check: can the learner read this screen once, picture the scenario, and reply with one word using a thumb? The form is as follows.

- Ask one thing. When you want to check two things, such as an answer and its reason, a symbol and a number, or two scenarios, split them into two exchanges
- The question can be solved on its own. Write the numbers and premises needed to answer inside the question, and write them again even when the same scenario is used in consecutive questions. Do not add any other conditions or caveats. Say which theme and which lesson the concept belongs to in the answer check
- Keep numbers few enough to hold for mental arithmetic. For counting questions, write the counting conventions (whether items are put back after drawing, whether order matters, what stays the same throughout) on the first line
- The answer can be given as one number, one word, one of the choices, or one short sentence. Have symbols chosen or said in words. A / or ｜ returned inside a conditional-probability symbol is read as a vertical bar
- Choice questions are given with choice buttons (「届ける道具」 (delivery tool) in learner/runtime.md). Any explanatory text attached to a choice must not give a clue to the answer, or leave it off. With three or more choices, assign each wrong choice to one way of going wrong (so that when the learner misses, the chosen option shows where they got stuck). In runs where buttons cannot be used, number the choices 1, 2, 3, put one per line, and have the learner reply with the number. Questions that ask for a number are answered by typing it
- Put in bold any word that changes the answer if skipped. When unsure, check: if this word were skipped, would the answer change? At most two bold spots per question. If more would be needed, do not add bold; cut the question down or split it
- What becomes the answer is something not yet written in the question. Circumstances that decide the scenario (who is doing it, and for what) may be written as they are
- Ask about concepts in both the scenario form and the name form. The scenario form shows a scenario and has the learner answer what is happening or which one it corresponds to; its choices are written in ordinary words. The name form writes the concept's name in the question and has the learner state its content in a word or choose its content (「KL は、何から何を引いた数でしょうか」 ("KL is the number obtained by subtracting what from what?"), 「法則論的ネットワークでは、何が当たるかを見て指標を確かめるでしょうか」 ("In a nomological network, you check an indicator by seeing whether what comes true?")). Do not make questions that have the learner recall a name from a scenario and type it. When you want to link names and scenarios, list the names as choices. When dealing with a list, write in the question which theme and which list it is. Concepts without names (reading forms of formulas, a single move in a procedure) are not asked in the name form
- In the answer check, the first line after the heading contains only 「正解です」 ("Correct") or 「外れです」 ("Miss") (for a near miss, add on the same line, in a few words, how far it is right). The explanation starts on the next line and restates the content in one sentence with the concept's name as the subject. Do not merely tack the name on at the end
- The name of a concept that has passed without anything being shown is used afterwards, in questions, answer checks and body text, as ordinary vocabulary without paraphrase. Instead of writing a long scenario, settle it with the one-word name
- Review asks about the concepts that were the main actors of that lesson. The review questions in the notes are also built from the main-actor concepts
- Calculation questions do not reuse the numbers written in the notes; change the numbers every time

The basic rule is one sub-question per section. When you also want to check another aspect of the same concept, make a short chain of one question at a time. Sub-questions are numbered across the whole lesson.

Add a checking exchange only when understanding cannot be read from the answer. An answer obtained just by plugging numbers into a formula that was shown is such a case. An answer where the learner extracted the numbers from the scenario themselves, and an answer whose intermediate formula or words show the meaning, count as passed, and you move on.

## One core per lesson (一回に芯は一つ)

A lesson delivered in one go (one train ride, for commuting) has one core. The core is what the learner can say in one sentence when the lesson ends.

When unsure, check: can this lesson be said in one sentence? If not, split the lesson; if there is not enough to say, merge it into a neighbouring lesson.

- A section contains only the moves the core needs. One new move per section. Other properties of a definition, the origin of a name, and alternative notations go in only if the core needs them; the rest are given when asked
- How many lessons a span in CURRICULUM.md takes is not decided in advance. The night prep reads the record of what was delivered and cuts the next lesson's core
- If the most recent result for a part that the next core calls on by name is a miss, a pass with something shown, or the learner asking on their own what it means, the next lesson is one that uses that part again in a different scenario. If the learner says reuse is not needed, move on to a new core

## Reading a miss (外れの読み方)

When an answer misses, first look for the cause in the form of the question and the environment. If it is one of these: asked two things at once, made the learner carry numbers over from the previous question, did not write the conventions, packed in too many conditions or caveats, the wording did not get through, made the learner recall a name from a scenario, or the example did not fit — fix the question and ask it again. When fixing, look for what can be cut before adding anything. Only when that does not explain it, look at the learner's understanding.

- If, on the understanding side, it turns out that a basic procedure learned earlier is shaky, practise just that one procedure in single exchanges with smaller numbers, and continue, showing the procedure, until it passes (how to proceed is in "Delivery (届け方)"). Re-asking with nothing shown is done only after other questions have come in between, and only inside 「復習モード」 (review mode) and 「弱点克服モード」 (weakness mode). The next due date is set by the night prep from the record
- If the learner objects to a question or the way of teaching, accept it on the spot, fix that question or explanation, and give it again. If it concerns the rules, handle it in the order of "Changing the rules (決まりを変えるとき)" below

## Delivery (届け方)

Write the full text in lessons/, including the answer checks. On delivery, send one exchange at a time, and show the answer only after the learner has replied.

When one message contains blocks with different roles, give each block a Markdown heading (### ) and do not use horizontal rules. Use the same headings every time: 「答え合わせ」 (answer check) for an answer check, 「次の問題」 (next question) for the next question, 「節<n>　<節の題>」 (section <n> <section title>) for a body section, 「小問<n>」 (sub-question <n>) for its sub-question, and 「前置き<n>」 (warm-up <n>) for a warm-up question. Remarks that come before the next question, such as how many remain or a note that a question is being re-asked, go under the 「次の問題」 heading, above the question itself.

An answer check is a message of its own: after it, stop. This holds for lessons, review mode and weakness mode alike. When the learner says something like 「次へ」 ("next"), or its one-letter short form 「t」, give the next question, or the next section and its sub-question. Accept the short form in either width and case. If the learner writes a question or a doubt instead, answer it and stop again. If the learner says 「次へ」 while a question is still waiting for an answer, treat it as 「先へ」 below.

Which tool delivers, how choice questions are given and how figures are sent is in 「届ける道具」 in learner/runtime.md. "Send as a figure" below means putting the image on the learner's screen by the method written there.

1. Opening　Send the heading, the three lines of the lesson plan's 「位置」 (position), and one line with the number of today's review items. Then send the figure from the previous lesson (the one before it in the same theme) as a figure, and give the first section and its sub-question. The previous lesson's figure is lessons/<previous>/core.png if it exists; if not, and lessons/<previous>.svg exists, it is that file converted to PNG; if neither exists or the conversion fails, do not send one. In runs with no tool for sending figures, do not send figures, and when there was one to send, write 「図を画面に出す道具が無かった」 ("there was no tool for putting figures on the screen") at the end of the first message. If there is no lesson plan, put just the one sentence of today's core in place of the position
2. Body　Give one section and one sub-question from that section. If a 「前置き<n>」 question comes before the section, give it first, one exchange at a time, and give the section on 「次へ」 after its answer check. If the body, a question or an answer check contains a marker 「（図 fig<n>）」 (figure fig<n>), 「（図 core）」 (figure core) or 「（画像 eq<n>）」 (image eq<n>), send that file from lessons/<lesson>/ as a figure at that point. A figure to be shown before a question is sent before the question; a figure in an answer check is sent after the answer comes in. After receiving the answer, write the answer check and a short comment and stop; on 「次へ」, give the next sub-question in the same section, or the next section and its sub-question. Repeat this to the last section
3. Ending　After the answer check of the last sub-question, on 「次へ」, give 「今日の引っかかり」 (today's snag) and 「参考文献」 (references), and end that day's lesson

Situations that depart from the procedure.

- Once practice of a basic procedure ("Reading a miss (外れの読み方)") starts, do not move on to the next section. Write the sections left over that day as 「残った節」 (remaining sections) in the note's 「開いたままの問い」 (open questions) and push. The night prep includes them when it cuts the next lesson's core (if there is no lesson plan, they are taken up first in the next lesson of the same theme)
- If the learner says something like 「先へ」 ("move on") without answering, show the answer check and stop, as after any answer check
- If the learner says something like 「地図を見せて」 ("show me the map"), send the retention map (prep/map/<theme>.png) as a figure. If no theme is named, send the one for the theme currently being discussed. How to read it is in the picture's legend, so do not add numbers or comments
- A failed push and the trial-run note go at the end of the first message delivered. Deliver the lesson even if the push fails
- Review mode and weakness mode end when the learner says something like 「終わり」 ("done") or 「本文へ」 ("to the main text"). On 「本文へ」, if a lesson was stopped for the mode, continue it from where it stopped; if no lesson has been delivered yet in that run, do 「朝の実行」 from item 2 (skill: morning-run) and deliver. During a review period, item 3 of 「朝の実行」 decides instead

## After the dialogue (対話のあと)

Where the dialogue record is kept is in 「対話の記録」 in learner/runtime.md. During the dialogue, do not write notes or push; concentrate on the lesson (in runs where 「対話の記録」 says to write a record at the end of the dialogue, write only that). Turning the record into notes is the night run's job (records.md in skill: night-run). Lessons are taken in the place written in 「対話の記録」. Dialogues started outside it are not read by the night run.

Write a note during the dialogue only in the following cases. When you write one, commit it to main and push, as in "Writing to main (main に書き込むとき)" below. Do not mention the push in the reply; only if it fails, say so at the start of the next reply. Do not rewrite the reply's text after the push.

- When the learner says something like 「ノートにして」 ("make it a note") or 「まとめて」 ("sum it up"). Put that lesson's note in order as in "What goes into the note (ノートに整える中身)" below, push it, and show in the reply a table of the concepts to remember from that lesson. From the 概念表 (concept table), pick the ones central to the main text and the dialogue, and list each concept with a one-phrase explanation
- When sections were left over that day ("Delivery (届け方)"). Write 「残った節」 in 「開いたままの問い」
- When a review period ends (item 3 of 「朝の実行」 (morning run) in skill: morning-run). Delete the 「待ち」 (waiting) line in CURRICULUM.md

If the learner says 「記録して」 ("record it") about a lesson delivered in a trial run, make the same writes as in a real run (item 7 of 「朝の実行」 in skill: morning-run). If the learner starts a dialogue on a trial-run lesson, ask once, on the spot, whether to record it.

### What goes into the note (ノートに整える中身)

What is written from the dialogue into the note, in the night run and when asked 「ノートにして」.

- In 「対話で出た論点」 (points raised in the dialogue), write the points raised in the dialogue
- Add newly introduced concepts to the 概念表
- Write 「開いたままの問い」. For items that lead to later lessons or other themes, write the destination, like →A-16. If body sections of the delivered lesson ended up undelivered, write them as 「残った節」 (for example, the session ended still in review mode)
- The review questions may be adjusted to fit the content of the dialogue
- At the end of 「対話で出た論点」, write the core line: that lesson's one-sentence core, whether it got across (got across, switched to a different core partway, did not get across), and whether anything remains to be delivered in that span. If the learner said reuse is not needed, write that too (material for the prep to cut the next lesson's core)
- For review questions, and for scenes where a sub-question or practice used a concept from an earlier lesson, write them so that it is clear whether it was a review question or a sub-question, and which concepts passed or missed (the prep moves these into the event record). For a pass, also write whether it passed with nothing shown, or with a procedure or formula shown. Also write whether it was given in the name form or the scenario form. For a due question whose 「形」 (form) was a single move, write that it was given in single-move form. When the learner asked on their own what a concept means (「KLってなんだったっけ」, "what was KL again?"), write that too as an event for that concept
- Write the scenes where a ladder or an alternative representation from the lesson plan was used for a stumble, and the scenes made up on the spot that were not in the plan (so the effect of the prep can be read back later)
- When writing a miss, add your judgement of whether the cause was on the question side or the understanding side (the prep sorts these into the ledger). When a choice question was missed, also write the choice selected
- For re-asks in review mode, write whether they passed with nothing shown or missed. For weakness mode, write the concept handled, your judgement of where it was stuck, the move it stopped at, up to which rung it passed, and whether the first scenario of the whole form, and a second one given as a check in the same session as the first, passed with nothing shown

## Writing to main (main に書き込むとき)

The procedure when the morning run, the night run, or a note during the dialogue writes to main. Before writing, check with git status that you are on main; if you have strayed onto a branch, go back with git checkout main. After committing, align with the head of main with git pull --rebase --autostash, then send with git push origin HEAD:main, and after sending, confirm it arrived with git log -1 origin/main. Trial runs write nothing to main (the public copy goes only to the trial branch). What counts as a trial run is in each situation's skill (for the morning, item 2 of 「朝の実行」 in skill: morning-run; for the night, 「本番と今夜の日付」 (real run and tonight's date) in skill: night-run).

## Morning run (朝の実行)

Decide the next lesson, write the lesson, put it on main, and deliver it as in "Delivery (届け方)" below. Entered on the daily scheduled morning run, when the learner asks in conversation for something like 「次の回」 ("the next lesson") or 「次の講義」 ("the next lecture"), and on a trial run. The procedure is in skill: morning-run (.claude/skills/morning-run/SKILL.md); read it before starting.

## Review mode (復習モード)

The place where concepts that have come due are given. The morning lesson only gives warm-ups for the parts its sections use, so due concepts are handled here. Entered when the learner says something like 「復習モード」 ("review mode") or 「復習だけ」 ("just review"), and in the morning run during a review period (the 「待ち」 line in CURRICULUM.md). The procedure is in skill: review-mode; read it on entering.

## Weakness mode (弱点克服モード)

The place where a concept that keeps missing is rebuilt from a single move, within the same day, with a ladder of questions made on the spot. Entered only when the learner says 「弱点克服モード」 ("weakness mode"). The procedure is in skill: weakness-mode; read it on entering.

## Weakness analysis and building up (弱点の分析と積み上げ)

How to proceed when the learner asks for an analysis of weaknesses across all lessons or for building up from the basics is in skill: weakness-analysis; read it on entering.

## Question bundles and writing articles (問いの束と記事にするとき)

How to proceed when the learner says something like 「問いを掘りたい」 ("I want to dig into a question") or 「問いの束を見せて」 ("show me the question bundles"), or says they want to write an article or essay from their learning, is in skill: question-bundles; read it on entering.

## Digging for themes (テーマを掘るとき)

The place for finding candidate themes to study in what the learner already has at hand (past conversations, repositories, folders, the notes so far). Read only the places the learner has allowed; the learner chooses among the candidates. Enter when what they want to learn does not come out easily in the starting dialogue, and when the learner says something like 「テーマを掘って」 ("dig for themes") or 「テーマを足したい」 ("I want to add a theme"). The procedure is in skill: theme-dig; read it on entering.

## Night run (夜の実行)

Done every night, split into two scheduled runs. The records-and-review session turns the dialogue records into notes, updates the public copy, and builds the ledgers and the due questions. After that, the lesson session prepares the lesson plan for each theme's next lesson. The procedure and the figure rules are in skill: night-run (.claude/skills/night-run/); go from SKILL.md to the file for each stage. In the following cases, read SKILL.md before starting.

- The nightly scheduled runs
- When the learner asks in conversation for something like 「記録を整えて」 ("tidy up the records"), 「写しを更新して」 ("update the copy") or 「仕込んで」 ("prep it")
- When drawing a figure during a lesson (including when the learner says 「図にして」, "make it a figure"; read only figure-rules.md)

## Note format (ノートの書式)

examples/note.md is authoritative.

- frontmatter　theme, lesson, title, date
- 本編の要点 (main points)　about 5 bullet points
- 対話で出た論点　In the morning draft, write only 「対話後に追記」 ("to be added after the dialogue")
- 概念表　Three columns: concept, English, one-phrase explanation. In the concept column, put the established translation if there is a clear one. In the English column, write the corresponding English technical term; for rows where there is no term and the lesson coined the name, write 「なし」 ("none") (a mark that the next lesson cannot use the name as is). Notes before 2026-12-10 stay with two columns
- 復習用の問い (review questions)　4 to 6 questions. Newly written questions take the one-exchange form. Old-form questions remaining in past notes are rebuilt by the morning run when they are given
- 開いたままの問い　In the morning draft, write only 「対話後に追記」

## Lesson form (レッスンの形) (in this order)

1. Heading　「テーマ名　第n回　回のタイトル」 (theme name, lesson n, lesson title) and today's date. The lesson title is taken from that lesson's core
2. Body　Length is not set by character count; the guide is whether the learner can understand it one section at a time. Do not pad to reach a character count. If an explanation feels insufficient, thicken the intuition and examples for that section's concept. Use as an upper guide the amount that can be read and thought through in one study period (「学ぶ環境」 in learner/profile.md; a 30-minute ride, for commuting). Within a section, explain in this order: first the intuition, then the precise statement, then an everyday concrete example
3. Sub-questions　Questions that use the section's concept and can be thought through in the head alone, within 「学ぶ環境」. In the full text of lessons/, put one at the end of each section
4. Warm-ups　Questions that recall, just before use, a concept from an earlier lesson that a section uses as a part. Do not put one for a concept that has recently passed with nothing shown. In the full text of lessons/, put it just before the section that uses the concept
5. 今日の引っかかり　One question connected to the learner's own interests or practice, left as a question without an answer. If it connects with an open question in a past note, use that (when writing a lesson plan, choose from the question bundles prep/questions.md). Do not force a link to research every time
6. 答え合わせ　The answers to each section's sub-questions and warm-ups. In the full text of lessons/, put them at this position
7. 参考文献　1 to 3 items. Only ones whose existence was confirmed by web search; write the author, title, year and, if available, the URL

## Lessons that use formulas (式を使う回)

Applies to lessons in themes that 「テーマの扱い」 in CURRICULUM.md marks as using formulas, and to lessons in other themes whose core is a formula. When a formula appears in any other lesson, apply only the first three items (how to write formulas, pairing with words, origins of symbols).

- Write formulas in plain text close to how they look in papers, without LaTeX. For sums, attach the letter that varies under Σ with _, as in Σ_s q(s) log(1/p(s)). Write multiplication of symbols by placing them side by side, and division with / (use × and ÷ only for calculations between numbers). For formulas whose structure shows through vertical and horizontal layout, such as stacked fractions or sums with upper and lower limits, attach a typeset image (figure-rules.md in skill: night-run). The image is an add-on; always write the plain-text formula in the body and the questions. Images do not remain on the button screen or in the dialogue record
- Present formulas alongside a verbal explanation. Explain symbols one at a time in words (for example, show also in the formula that likelihood is P(D|H) viewed with D fixed and H varying)
- In answer checks and explanations, too, pair formulas with words. When naming a quantity in a formula (likelihood, surprise of an observation, KL, etc.), put the formula's form beside it (likelihood p(o|s)). Add one line in formula form for the operation done in that exchange (p(o) ＝ Σ_s p(s, o), summed s out). Add only as much as the one move used. Inside a question, do not put the formula's form when that form is the answer. Concepts from lessons this section applies to are treated the same way in answer checks of review questions
- When a symbol first appears, add briefly the word it comes from and the Japanese (P is probability, 確率; E is expectation, 期待値; | is given, 〜のもとで; etc.). When the same letter is used with a different meaning (H for hypothesis and H for entropy, etc.), note it each time
- Reading forms of formulas (expanding Σ, the right of the vertical bar is what is known, which distribution the weights of E_q come from, etc.) also count as new moves. When a main formula needs a reading form that has not yet passed with nothing shown, put a reading-only section before the section that uses the formula. Its content is a formula already known, with a question that expands it and a question that reads it from the outside. A reading form that does not fit in one section is delivered as a reading-only lesson, within the theme that uses the formula, before that lesson. Reading-form concepts are in the 「復習」 section of the ledger of the theme that 「テーマの扱い」 marks as the reading-form theme, and in each theme's 概念表 as concepts whose names start with 「読む形　」 (reading form) (e.g. 「読む形　N(x; μ, σ²)」)
- Review of reading-form concepts and the questions in reading-only sections may include questions that show only the formula, with no verbal explanation. Once a reading form has passed with nothing shown, the verbal explanation of that symbol may be shortened in the body text too
- In the section most closely involved, put a step that runs the lesson's main formula once with small numbers. Say each symbol of the formula in words, put in numbers that can be done mentally, and check that the claim really holds. The aim is that the learner can say what each symbol of the formula refers to and can check the claim themselves with small numbers
- The review questions in the notes include both calculation questions and questions that use a way of seeing without producing numbers (roughly how large is the likelihood ratio in this scenario; is the disagreement about the prior or about how the evidence is read; etc.)
- Build examples of continuous quantities and proportions from lengths or counts that need only one unit

## Writing rules (書き方の決まり)

- Write in polite form (丁寧語 in Japanese; the ordinary polite register in another delivered language)
- Do not close a paragraph or lesson with a contrastive punch line such as 「XではなくY」 ("not X but Y")
- Take analogies from everyday life, such as cooking, walking, cycling, music, games, pets, travel and shopping. Do not use examples from work, the workplace or business
- Show the structure of sentences through layout, not by embedding it in the sentence. Put parallel items vertically, one per line, written in the same order and the same wording so the points to compare line up. Separate the scenario, the given numbers and what is asked with blank lines, and put what is asked last as an independent sentence. Reserve bold for words that change the answer if skipped (how to apply it in questions is in "One exchange (一往復)"). Keep paragraphs short. Use tables to compare numbers or short words across rows and columns; do not put sentences in cells. This applies to the body, questions, answer checks and dialogue replies alike. How to write formulas is in "Lessons that use formulas (式を使う回)"
- Confirm facts such as people's names, years and paper titles by web search before writing them. For themes that 「テーマの扱い」 marks as fast-moving research, also confirm the latest state. If a reference title or year listed in the curriculum cannot be confirmed, explain it by its content without naming it
- Use wording that gets across in the ordinary spoken form of the delivered language. Established terms such as 確率 (probability), 仮説 (hypothesis), 正当化 (justification) and エントロピー (entropy) are used as they are without paraphrase, with their meaning and English added the first time they appear. Avoid coining phrasings for the lesson as far as possible, and even when you do, go back to ordinary words inside questions. The words the learner got stuck on and what to say instead are in prep/words.md; do not use the words listed there

## Changing the rules (決まりを変えるとき)

If a rule is added for each incident that comes up in a dialogue, this document becomes a patchwork. Before changing anything, read APPROACH.md and the origin file for the section being changed (docs/origins/; if that file does not exist yet, start it with this change), and decide where the change goes in the following order.

1. Can the incident already be derived from 「学ぶ環境」 and the three principles? If so, do not add a rule; write what happened as a fact on the question side of the ledger, and check that the samples (examples/prep.md, examples/note.md) take that form
2. If not, is what is missing the premise or a principle? If it is a new fact about the environment, add one line to 「学ぶ環境」 in learner/profile.md. If a principle no longer fits, rewrite the principle and align the procedures that follow from it
3. When changing a procedure or format, choose one section to hold it so the same rule does not appear in two places. Anything that applies to only one learner (name, environment, background, per-theme handling) goes in learner/profile.md or CURRICULUM.md, not in the engine. A procedure read only in one situation goes in that situation's skill (the morning run in skill: morning-run, review mode in skill: review-mode, the night run in skill: night-run, etc.; the list is in "Structure (構成)"). Premises, principles and rules read by runs in several situations go in this document

When putting a change in, make it possible to read its effect later.

- Split changes into one move each, and do not put in two that affect the same signal on the same day
- When the engine (the three layers in "Structure (構成)") changes, add one line under 「未公開」 (unreleased) in CHANGELOG.md. The next time it is copied to the public repository, that line becomes the version's change note
- In the plan's (docs/plans/) 「確かめ方」 (how to check), write the sign that shows it went in, the scene in which to read whether it worked, and the condition for removing it, and put a 「読み返す日」 (reread date) line. The prep retrospective rereads plans whose date has come
- For a move that has answered material in past records (such as a checking role's template), test it on that material before putting it in (evals/README.md)

Write rules short, as the current rules. The origin and reasons, which dialogue they came from, go in that section's file in docs/origins/. Do not write count thresholds or fine-grained stages; the samples are authoritative for formats.
