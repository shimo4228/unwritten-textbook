# 変更の記録

本体（tools/engine_files.txt の一覧のファイル）の変更を、版ごとに書きます。学習者の設定と記録の変更は書きません。

版の番号は 0.x.y です。x は、使っている人が自分の設定（learner/、CURRICULUM.md）や定期実行を直す必要がある変更で上げ、y は、取り込むだけで済む変更で上げます。直す必要があるときは、その版の「取り込むとき」に手順を書きます。

## 未公開

## 0.3.1　2026-12-22

- 実際の講義をブラウザで受けられるページを足した（demo/index.html、日本語と英語）。README の冒頭と「まず一回だけ試す」からつなぎ、「もっと知る」と examples/author/ は、フォルダではなく回の全文へ直接つなぐ形にした

## 0.3.0　2026-12-22

- 確かめ役の型（cold-read、read-through、solve-draft、solve、ladder）から学習者ごとの前提（読む場面、言語、知識、用語の例）を外し、<受ける人:…> の差し込みにした。値は learner/roles.md（見本は examples/roles.md）に置き、tools/roles.py が型に入れる。evals の道具も同じ値で型を作る。見本の値では、型の出す文は前と一字も変わらない
- 設定なしで講義を一回だけ試す入口を足した。Claude Code にプラグインとして入れ、skill: try を呼ぶ（.claude-plugin/、plugin/skills/try/）。問題と答え合わせの形は本体と同じで、記録は残さない
- README と GUIDE の始め方に、gh でテンプレートから非公開リポジトリを作る一行を足した
- skill: release の「公開に写す」に、写す前に公開側の履歴（前の版のタグより後）を読み、版でない commit があれば先に取り込む段を足した（写すと公開側だけの変更が上書きされ、消えるため）
- 復習モードと弱点克服モードの終わり方（「終わり」「本文へ」）を CLAUDE.md の「届け方」に一つにまとめ、二つの skill はそこを指す形にした。弱点克服モードも、止めた講義を止めた所から続ける
- 決まりの写しと古い指し先を直した: review-mode の入口は CLAUDE.md を指す、night-run/prep.md の読む節の置き方は「式を使う回」を指す、教案の見本は examples/prep.md、確かめ役の型の一覧に read-through.md、夜の実行の時刻と図の skill の名前を本体から外して learner/runtime.md へ、CLAUDE.md の構成に release-deny.txt
- もう当てはまるものが無い移行の文を二つ消した（morning-run の古い教案の「復習」節、due-questions の 12/11 より前の節）
- 道具のテストのうち確かめ役の型を作る二つを、learner/roles.md ではなく見本の値（examples/roles.md）で走らせるようにした（learner/ の無い公開の本体でも通る）
- GUIDE の「知っておくこと」から、検査する役の指示文に元の環境の言い回しが残っているという一文を外し、learner/roles.md で書くことに直した

取り込むとき

- examples/roles.md を learner/roles.md に写し、値を自分の「学ぶ環境」「届ける言語」とテーマに合わせて英語で書き替える。python3 tools/roles.py check が ok を出すまで直す（無いと、確かめ役の型に <受ける人:…> が空のまま残る）

## 0.2.2　2026-12-20

- 英語を先にした。README.md と GUIDE.md が英語、日本語は README.ja.md と GUIDE.ja.md（前の README.en.md と GUIDE.en.md は無くなった）

## 0.2.1　2026-12-20

- 仕組みの流れの図を、カバーと同じ決まり（紙の色、明朝、苔色、細い罫）で作り直した（assets/overview.ja.png、assets/overview.png。もとは assets/overview.html）。朝の箱に、答え合わせで止まることを入れた

## 0.2.0　2026-12-20

- 答え合わせのあとで止まり、学ぶ人が「次へ」（または頭文字一字、日本語なら t）と言ってから次の問題・次の節に進むようにした。鍵 phrase.next と phrase.next_short を足した
- README と GUIDE を、いまの考えに合わせて書き直した。LLM との対話で終わる「勉強した気」の続き（問題、答え合わせで止まる進め方、期日のある復習、弱点の固め直し）を引き受ける仕組みとして説明し、隙間の時間に、スマホでも PC でも、ノート無しで進められることを前に出した。比べる表に、問題の形と答え合わせのあとの行を足した
- README の冒頭にカバーの画像を置いた（assets/cover.ja.png、assets/cover.png。もとは assets/cover.html）。共有用の画像は assets/social-preview.ja.png と assets/social-preview.png
- CLAUDE.md の題を unwritten-textbook にし、冒頭の一文から通勤電車の言い回しを外した（決まりの中身は変えていない）
- CI で、道具のテストに加えて、本体に学習者の名前や私的な語が残っていないかの検査（python3 tools/engine.py check）を走らせるようにした

取り込むとき

- python3 tools/labels.py check を走らせ、知らせてくる二つの鍵（phrase.next、phrase.next_short）を、自分の言語で learner/labels.json に足す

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
