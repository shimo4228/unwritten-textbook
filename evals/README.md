# Modules and testing them (部品と、その試し)

The place for treating the LLM roles used by the night run and the dialogue as modules that each do only one job, and for testing them on cases with known answers before putting them into the real run. Not read in normal runs. Read it when changing a role's template and before putting in a new role. The course of events and the thinking are in docs/plans/modules-and-evals.md.

## What a module is (部品とは)

Something that has all four of the following is called a module.

- One job (solving, listing where the words make a reader stop, etc.)
- A fixed input form (made by a tool; the role reads nothing other than the files it is handed)
- A fixed output form (one line per number)
- Cases (evals/<role>/cases.md)

Modules connect to each other only through the form of files. Fixing one role's template does not touch other roles or the procedures.

| Role | Template | Tool that makes the input | Cases |
|---|---|---|---|
| Solver (解く役, solve) | .claude/skills/night-run/solve.md | tools/questions.py blind | evals/solve/ |
| Cold reader (読み手, cold-read) | .claude/skills/night-run/cold-read.md | The parent copies the document | evals/cold-read/ |
| First-taker (先に受ける役, solve-draft) | .claude/skills/night-run/solve-draft.md | tools/lessons.py blind | evals/solve-draft/ |
| Verifier (照合の役, verify) | .claude/skills/night-run/verify.md | The parent names the notes to check the lesson plan against | evals/verify/ |
| Read-through reader (通しで読む役, read-through) | .claude/skills/night-run/read-through.md | tools/lessons.py blind (the same sheet as the first-taker) | evals/read-through/ |

Every role reads under conditions that the context that wrote the text cannot create.

- The solver solves without seeing the answers, and catches places where what is referred to is not determined, missing numbers, and sentences that are not used
- The cold reader reads with eyes not used to the lecture's words, and catches names the lecture coined before they go into prep/words.md
- The first-taker takes the draft of the lesson plan from the top with the answer checks removed, and catches questions whose answers can be copied from the body or the choices, questions whose scenario is outside the question, and questions whose answer form is not determined
- The verifier checks the draft one item at a time against the named records (the lesson plan's 「根拠」 (grounds), the notes' 概念表 (concept table), searches, recalculated numbers, figures). It makes no judgements
- The read-through reader reads the body only once without knowing the core or the content of the experiment, and catches places where a role's name switches, numbers with nothing to compare against, and cores that are only said through analogy. It is not made to narrow down the number of points

A checking role is sent to a separate context only when it is to read something different from what the writing side reads. The role that rechecked the due questions with the answers attached was measured and removed on 2026-12-11. The same model as the writing side reads the same rules and the same lists, so it misses the same things the writing side missed (evals/review/results.md; the cases are the same questions as evals/solve/cases.md).

The job of writing due questions is not made into a module. A context that knows that day's dialogue writes them better, since it can take into account where the learner got stuck. There is only a tool that bundles the material (tools/questions.py brief). Explanations are not made into a module either.

The role in which a context other than the one that wrote the lesson-plan draft rechecks and rewrites it (item 5 of prep.md) was also removed on 2026-12-11 for the same reason, and replaced by the first-taker and the verifier. The cases for these two and for the read-through reader are not loaded into the tool (tools/evals.py). Each case points to a version of the lesson plan by commit, and how to make the sheet is at the top of evals/solve-draft/cases.md.

## Cases (材料)

Questions where the learner actually got stuck, and questions that passed without being asked back, are kept in the wording they had when given. The format is at the top of tools/evals.py.

- Only add. In the night stage of tidying the records, questions that drew a question back are added, noting separately whether they are the kind that role should be able to catch (for now, added by hand)
- Cases are split into two sets. 「直す」 (fix) may be looked at when fixing the template. 「取っておく」 (hold out) is run only once, after the template is settled. If the template is fitted to the cases, it becomes a role that passes the cases but does not catch new flaws
- Once the 「取っておく」 set has been run, those cases are treated from then on as part of the 「直す」 set, and newly added cases are put in 「取っておく」

## How to run (回し方)

When changing a role's template, when switching models, and when putting in a new role. Not run every night.

1. python3 tools/evals.py sheet <役> --split 直す --out <作業ツリーの外のフォルダ>　Make the input and the mapping between numbers and cases
2. python3 tools/evals.py prompt <役> --sheet <フォルダ>/sheet.md　Output the text of the same template as in the real run. Hand it as it is to a separate context (subagent) of the same model as in the real run
   The cold reader has a different tool: python3 tools/evals_reader.py sheet --split 直す --out <フォルダ> makes, for each case, a copy of prep/words.md with the lines for the words the learner got stuck on removed, and the text of the template. Scoring is python3 tools/evals_reader.py score --case <件> --report <一覧> --words <写し>
3. Put the returned list in a file, and run python3 tools/evals.py score <役> --key <フォルダ>/key.json --report <一覧>　Read the result and counts for each case. For cases marked 「要判定」 (needs judgement), read the list, write the judgement in the judgement file, and rerun with --judge
4. After fixing the template, run again from 1. Results change a little each run even with the same template, so comparisons used to decide are run twice each
5. Once the template is settled, run the 「取っておく」 set only once
6. Add the results to evals/<role>/results.md, and put the lists the role returned in evals/<role>/runs/

## How to read (読み方)

Do not make it into a score. For each case, read the following three side by side.

- Did it catch the flaw it should have caught? For cases it did not catch, read whether the flaw was in a form the template could catch
- Did it attach points to questions with no flaw? A role with many points increases the parent's work of deciding whether to take them
- Did its answer match the section's answer? For cases that do not match, recalculate to check whether it is the role's error or an error in the question or the answer

Whether to put a role in is decided by setting it beside the current form (no such role, or the previous template). If it catches more than before and the amount of points is within what the parent can read, put it in.

What this testing measures is how well the module works, not the learner's learning. Whether questions back about questions decreased after a module was put in is read, as now, in the dialogue sections of the notes (「何を見て確かめるか」 (what to look at to check) in APPROACH.md).
