# 実行の環境 (run environment)

The engine (CLAUDE.md and the skills) does not write tool names. This document decides which tool takes on each function the engine refers to, in this learner's runs. CLAUDE.md loads this document and treats it as part of itself.

This template is for using Claude Code in a claude.ai project. Lessons and scheduled runs both run in the project's threads, and are taken in the Claude app on a smartphone. It is the form the original learner uses every day, and the engine is best checked in this form. Rewrite `<…>` with your own values.

- エージェント (agent)　Claude Code. Lessons and scheduled runs both run in the threads of the claude.ai project 「<プロジェクトの名前>」 (<project name>) (cloud runs)

## 届ける道具 (delivery tool)

- In runs inside a project thread, only post_message reaches the learner, so send one exchange at a time with post_message. There are no choice buttons, so number the choices of a choice question and list them (「一往復」 (one exchange)). To send as a figure, copy the file to /mnt/project-files/<フォルダの名前>/<回>/ and send it with attached_outputs. Attachments appear only at the end of a message, so cut the message where a figure marker is. Make one message up to the marker line with the figure attached, and give the rest in the next message
- In Claude Code sessions outside the project, give choice questions with choice buttons (AskUserQuestion), and to send as a figure use SendUserFile (display set to render)
- Copy the retention map to /mnt/project-files/<フォルダの名前>/map/<日付>/ and send it

## 対話の記録 (dialogue record)

- The dialogue record is the project's lesson thread itself. Lessons are taken in this project's threads
- 読み方 (how to read)　List the threads with activity after the time in logs/threads.txt with list_threads, and read the lesson dialogue threads with read_thread (full_bodies set to true, oldest_first)
- No record is written at the end of the dialogue

## 別の文脈とモデル (separate context and models)

- 別の文脈は subagent (a separate context is a subagent)
- 軽いモデル (the light model)　sonnet
- 一段上のモデル (the model one step up)　opus

## 調べる道具 (lookup tools)

- Web search is WebSearch, the tool for fetching web pages is WebFetch, and saved files are read with Read

## 定期実行 (scheduled runs)

Three are set up with the claude.ai project's scheduled runs (scheduled tasks). Times and instruction texts are as in SCHEDULE.md. Once they are set up, write the times here.

- 朝の講義 (morning lecture)　<every morning at HH:MM>
- 夜の実行　記録と復習 (night run: records and review)　<every night at HH:MM>
- 夜の実行　講義の仕込み (night run: lesson prep)　<one hour after that>
