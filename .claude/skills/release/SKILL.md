---
name: release
description: The procedure for copying the engine to the public repository, and for pulling in a new version of the published engine. Read when the learner says something like 「本体を公開に写して」「リリースして」「版を出して」「本体を更新して」「新しい版を取り込んで」.
origin: shimo4228
---

# Copying the engine to the public repository, pulling in a new version (本体を公開に写す、新しい版を取り込む)

"Structure (構成)", "Changing the rules (決まりを変えるとき)" and "Writing to main (main に書き込むとき)" refer to the sections of those names in CLAUDE.md.

The engine is the set of files that is the same for every learner (the list in tools/engine_files.txt). This skill has two directions. One is for the person growing the engine, who copies it to the public repository as a version at each milestone. The other is for a person using the published engine, who pulls a new version into their own repository. Both use the tool tools/engine.py, and neither touches the learner's settings (learner/, CURRICULUM.md) or records (notes/, lessons/, prep/, logs/, docs/).

Not done inside the night run or the morning run. Done only when the learner asks.

## Copying to the public repository (公開に写す)

1. Read what changed. Using git log and git diff, list the changes to the engine files since the previous version's tag (a name like v0.1.0), and check them against the lines under 「未公開」 (unreleased) in CHANGELOG.md. Add any change not in those lines
2. Decide the version number. If there is a change that requires users to fix their own settings or scheduled runs (the format of files in learner/, the lines of 「テーマの扱い」 (theme handling) in CURRICULUM.md, the prompts, the way tools are called), raise x; if not, raise y (at the top of CHANGELOG.md). When fixes are required, write the steps in that version's section as 「取り込むとき」 (when pulling in)
3. Rewrite VERSION, and move the lines under 「未公開」 in CHANGELOG.md into a section 「## <版>　<日付>」 (## <version> <date>) (leave the 「未公開」 heading in place, empty). If anywhere in the README writes the version number, update it to match
4. Run python3 -m unittest discover -s tools -p "test_*.py". If it does not pass, stop here and fix it
5. Run python3 tools/engine.py check. If words to be masked remain, move those lines from the engine to learner/ or CURRICULUM.md, or change the wording. If you find a new proper name, add it to learner/public-copy-names.txt or learner/release-deny.txt
6. Commit and push everything so far as in "Writing to main (main に書き込むとき)"
7. Read the destination's history since the previous version: git log v<previous version>..HEAD in the public repository's working tree (「本体の公開」 under 「置き場所」 in learner/profile.md; clone it if there is none). If there are commits other than version commits (titles that are not 「v<版>」), pull them into this repository first, in the same direction as 3–4 of "Pulling in a new version (新しい版を取り込む)", add a line under 「未公開」 in CHANGELOG.md, and redo from 1. Export overwrites the destination's engine files and deletes the ones not in this repository's list, so a change made only there would be lost
8. Run python3 tools/engine.py export <the public repository's working tree>. The public repository is in 「本体の公開」 (publishing the engine) under 「置き場所」 (locations) in learner/profile.md. If there is no working tree, clone it
9. Read every one of the 「変わったファイル」 (changed files) that the tool outputs at the end. The tool checks only the words in the lists, so check here by eye that none of the learner's personal matters, quotations from dialogues, or talk of research not yet published has got into the engine. If any has, do not commit in the destination; fix the source and redo from 5
10. Show the learner the changes (that version's section in CHANGELOG.md) and the result of reading in 9, and ask whether it may be released. Publishing cannot be undone, so wait for the reply
11. In the destination, commit with the title 「v<版>」 (v<version>), add a tag of the same name, and push main and the tag. Create a GitHub release with that version's section of CHANGELOG.md as its body
12. Add a tag of the same name to this repository too and push it (it becomes the starting point of 1 and 7 the next time a copy is made)

## Pulling in a new version (新しい版を取り込む)

1. Clone the published engine outside this repository, or pull it if it is already there
2. In the published engine's CHANGELOG.md, read the sections for versions after the current VERSION. If there is a 「取り込むとき」, show those steps to the learner
3. Run python3 tools/engine.py update <the published engine's working tree>
4. Read git diff. If rules you changed through your own "Changing the rules (決まりを変えるとき)" (those with origins written in docs/origins/) have been overwritten, decide with the learner whether to put that change in again on top of the new version, or to switch to the new version's rule
5. Do the steps in 「取り込むとき」
6. Run python3 -m unittest discover -s tools -p "test_*.py", and if it passes, commit and push as in "Writing to main (main に書き込むとき)"
