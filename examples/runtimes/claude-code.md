# 実行の環境 (run environment)

The engine (CLAUDE.md and the skills) does not write tool names. This document decides which tool takes on each function the engine refers to, in this learner's runs. CLAUDE.md loads this document and treats it as part of itself.

This template is for using Claude Code without a project (web, desktop and smartphone apps, terminal sessions, and cloud scheduled runs). 「届ける道具」 (delivery tool) is the form the original learner used until 2026-12-12. The form in which 「対話の記録」 (dialogue record) is written at the end of the dialogue has not yet been run for long. Rewrite `<…>` with your own values.

- エージェント (agent)　Claude Code. Lessons are taken in a session opened by a scheduled run or in a session the learner opened themselves

## 届ける道具 (delivery tool)

- Send one exchange at a time, as an ordinary reply
- Give choice questions with choice buttons (AskUserQuestion). In runs where they cannot be used, number the choices and list them (「一往復」 (one exchange))
- To send as a figure, use SendUserFile (display set to render). In runs without it, do not send figures

## 対話の記録 (dialogue record)

- There is no tool for reading threads, so the session of the lesson dialogue writes the record itself
- 書くとき (when to write)　When that day's share has all been given, when the learner says something like 「終わり」 ("the end") or 「ここまで」 ("that's it for now"), and when moving to a different lesson. The learner may close the screen without saying anything, so also add to it about every five answer checks
- 書く先 (where to write)　logs/sessions/<日付>-<時刻>-<回かモードの名前>.md. Push as in 「main に書き込むとき」 (writing to main) in CLAUDE.md
- 書く中身 (what to write)　The learner's messages, all of them, in their exact words. Our questions and answer checks, only as short as needed to show which concept was given in which form (scenario, name, calculation, single move) and what was shown. Enough for 「ノートに整える中身」 (what goes into the note) in CLAUDE.md to pick up is sufficient
- 読み方 (how to read)　The night run reads the files in logs/sessions/ written after the time in logs/threads.txt. Files that have been read are not deleted

## 別の文脈とモデル (separate context and models)

- 別の文脈は subagent (a separate context is a subagent)
- 軽いモデル (the light model)　sonnet
- 一段上のモデル (the model one step up)　opus

## 調べる道具 (lookup tools)

- Web search is WebSearch, the tool for fetching web pages is WebFetch, and saved files are read with Read

## 定期実行 (scheduled runs)

Three are set up with Claude Code's cloud scheduled runs (claude.ai/code/routines, or /schedule). Times and instruction texts are as in SCHEDULE.md. Once they are set up, write the times here.

- 朝の講義 (morning lecture)　<every morning at HH:MM>
- 夜の実行　記録と復習 (night run: records and review)　<every night at HH:MM>
- 夜の実行　講義の仕込み (night run: lesson prep)　<one hour after that>
