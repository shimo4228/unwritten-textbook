# 変更の記録

本体（tools/engine_files.txt の一覧のファイル）の変更を、版ごとに書きます。学習者の設定と記録の変更は書きません。

版の番号は 0.x.y です。x は、使っている人が自分の設定（learner/、CURRICULUM.md）や定期実行を直す必要がある変更で上げ、y は、取り込むだけで済む変更で上げます。直す必要があるときは、その版の「取り込むとき」に手順を書きます。

## 未公開

## 0.1.0　2026-12-19

はじめの公開の版です。

- 朝の講義、復習モード、弱点克服モード、弱点の分析、問いの束、夜の実行（記録、台帳、期日の問題、教案の仕込み、検査の役）の段取り
- 学習者の設定（learner/profile.md）と実行の環境（learner/runtime.md）を本体から分け、始め方の対話（skill: setup）で書く形
- 特定のエージェントの道具の名前を本体から外し、Claude Code のほかのエージェントでも読める形（AGENTS.md、.agents/skills）
- テーマを掘る段取り（skill: theme-dig）。許可を得た所を読み、テーマの候補を根拠と一緒に出す
- 決まり（CLAUDE.md、skill、検査の役の指示文、APPROACH.md、SCHEDULE.md、ひな形）を英語にし、届ける言語を設定にした（learner/profile.md の「届ける言語」。書かれていなければ日本語）。見出しと印は、本体が意味の鍵で持ち（tools/labels.json、tools/labels.py）、学ぶ人の言語での形は、始めるときにエージェントが learner/labels.json に作る。無ければ日本語の形
- 定期実行の置き方（SCHEDULE.md）
- README は、なぜ作ったかとどう動くかに絞り、使い方と背景は GUIDE.md（英語は GUIDE.en.md）に分けた
- 時間帯の設定（learner/profile.md の「時間帯」。道具は tools/settings.py で読む）
- 作者が実際に受けた回の本文とノート（examples/author/）
- 本体を公開へ写す道具と、新しい版を取り込む道具（tools/engine.py、skill: release）
