# 実行の環境 (run environment)

The engine (CLAUDE.md and the skills) does not write tool names. This document decides which tool takes on each function the engine refers to, in this learner's runs. After reading AGENTS.md (the same document as CLAUDE.md), read this document too.

This template is for use with agents other than Claude Code (Codex, Cursor, Gemini CLI, etc.). The engine is only Markdown and Python, so it should work, but the original learner has only run it with Claude Code. Add what you find out by running it to this document. Rewrite `<…>` with your own agent's tools, and for functions that do not exist, write 「無い」 ("none"). The engine proceeds in a form that does not use functions that do not exist.

- エージェント (agent)　<name, and where it runs (cloud, a local app, a terminal)>

## 届ける道具 (delivery tool)

- Send one exchange at a time, as an ordinary reply
- 選ぶ問い (choice questions)　<the name of the tool that shows choice buttons, if there is one. If not, 「無い。番号を振って並べる」 ("none; number the choices and list them")>
- 図として送る (send as a figure)　<the name of the tool that puts an image on the screen, and how to use it, if there is one. If not, 「無い。図は送らない」 ("none; do not send figures")>

## 対話の記録 (dialogue record)

- <If the agent has a tool for reading past dialogues, how to read with it. If it does not, use the form below>
- The session of the lesson dialogue writes the record itself
- 書くとき (when to write)　When that day's share has all been given, when the learner says something like 「終わり」 ("the end") or 「ここまで」 ("that's it for now"), and when moving to a different lesson. The learner may close the screen without saying anything, so also add to it about every five answer checks
- 書く先 (where to write)　logs/sessions/<日付>-<時刻>-<回かモードの名前>.md. Push as in 「main に書き込むとき」 (writing to main) in CLAUDE.md
- 書く中身 (what to write)　The learner's messages, all of them, in their exact words. Our questions and answer checks, only as short as needed to show which concept was given in which form (scenario, name, calculation, single move) and what was shown
- 読み方 (how to read)　The night run reads the files in logs/sessions/ written after the time in logs/threads.txt

## 別の文脈とモデル (separate context and models)

- 別の文脈 (separate context)　<the name of the function that corresponds to a subagent. If none, 「無い。親が、その役の型のとおりに一つずつ行う」 ("none; the parent does each one itself, following that role's template")>
- 軽いモデル (the light model)　<a fast, cheap model used for the checking roles>
- 一段上のモデル (the model one step up)　<the model used to check and update existing lesson plans>

The checking roles (the solver, the cold reader, etc.) are meaningful because they read with eyes that do not know the answers or the lecture's words. With agents that cannot split work into a separate context, this checking becomes weaker.

## 調べる道具 (lookup tools)

- <the names of the web search tool and the tool for fetching web pages. If none, 「無い」 ("none"). Without them, people's names, years and sources cannot be confirmed, so the body text explains by content without writing them>

## 定期実行 (scheduled runs)

<which mechanism they were set up with>. Times, instruction texts and how to set them up for each agent are in SCHEDULE.md.

- 朝の講義 (morning lecture)　<every morning at HH:MM. There is also a way of using it without setting this one up (SCHEDULE.md)>
- 夜の実行　記録と復習 (night run: records and review)　<every night at HH:MM>
- 夜の実行　講義の仕込み (night run: lesson prep)　<one hour after that>
