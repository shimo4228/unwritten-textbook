# 変更の記録

本体（tools/engine_files.txt の一覧のファイル）の変更を、版ごとに書きます。学習者の設定と記録の変更は書きません。

版の番号は 0.x.y です。x は、使っている人が自分の設定（learner/、CURRICULUM.md）や定期実行を直す必要がある変更で上げ、y は、取り込むだけで済む変更で上げます。直す必要があるときは、その版の「取り込むとき」に手順を書きます。

Each version has a short English summary under "In English". Steps you must take yourself are under "When updating". Your agent can tell you the rest in your language.

## 未公開

## 0.3.6　2026-12-25

- README のカバーと共有用の画像の朱の丸を、真円で、太く始まって細く終わる形に替えた（もとは assets/cover.html）

In English

- The red circle on the README cover and the sharing image is now a plain circle that starts heavier at the bottom and thins to its end. Nothing else changes

## 0.3.5　2026-12-25

- README のカバーと共有用の画像の朱の丸を、真下から書き始める、円相のような一筆に替えた（もとは assets/cover.html）

In English

- The red circle on the README cover and the sharing image is now a single brush stroke in the manner of an enso, begun at the bottom. Nothing else changes

## 0.3.4　2026-12-23

- README のカバーと共有用の画像を、講義の画面の表紙と同じ、開いた教科書の絵に替えた（もとは assets/cover.html）

In English

- The README cover and the sharing image now show an open textbook, half written and half blank, the same picture as the cover of the author's lesson screen. Nothing else changes

## 0.3.3　2026-12-23

- 核の一文を「関心が分野をまたぐ人に、自分ひとりのための講座が毎朝届く」に替え、README の「なぜ作ったか」をこの考えから書き直した。GUIDE、体験ページ、カバーと共有用の画像、プラグインの説明、テーマを掘る手順の前置きもそろえ、文中の名前を Unwritten Textbook にした（リポジトリの名前とコマンドはそのまま）

In English

- The project now says who it is for in one line: "For curiosity that crosses fields, a course written for you alone arrives every morning." "Why it exists" in the README is rewritten from that idea, and the guide, the demo page, the covers and the plugin description follow it
- In running text the name is now Unwritten Textbook. The repository name and the commands are unchanged
- The rules and procedures work as before

## 0.3.2　2026-12-22

- 始め方を二段に分けた（skill: setup）。三つだけ聞いて、残りは既定の値で書き、すぐ最初の講義を届ける。ほかの質問と定期実行は講義のあとに回し、途中で終えても、もう一度「はじめる」と言えば続きから始まる。学ぶ環境に合わせて緩める決まりは、本体を直さずに learner/profile.md に書く
- お試しの講義（skill: try）の終わりに、自分の講座へ貼れるまとめを渡す。プラグインの無いエージェントにも、アドレスを渡せば届けられる形にした
- python3 tools/engine.py update だけで、公開された新しい版を取り込めるようにした。このリポジトリで直した本体のファイルがあれば、何も書かずに止まって並べる（上書きは --overwrite）
- engine.py check の伏せる語の検査を HTML にも広げた。本体を公開しない人のリポジトリでは、この検査をしない（名前が本体の語と重なって CI が落ちていた）
- 講座のリポジトリでは、記録だけの push で CI を走らせない
- SCHEDULE.md に、定期実行を置かない使い方、休み方とやめ方、claude.ai のプロジェクトでの手順を足した。朝の指示文に「Write to main」を足し、夜の実行は寝る時刻に関わらず22時以降に置くと書いた
- README と GUIDE の始め方を書き直し、費用、答えの行き先、止め方を始める前に読めるようにした。英語の GUIDE の合図の言葉を英語にした
- 英語で読める講義の全文とノートを一つ置いた（examples/author/en/）
- 見本の説明を直した（見出しは learner/labels.json の形で書く）。tools/labels.py init は learner/ が無くても動く。夜の実行の前の最初の講義では、復習の件数の行と、出す図の無いときの断りを出さない
- README の例を、かばんの問題の書き写しから、講義の画面の画像三枚（始まり、答え合わせ、次の日に戻ってきた問題）に替えた。体験ページの三問目、カバー、共有用の画像も、きのこの問題に替えた。画像は assets/shoot.js で撮り直せる。GUIDE の見本の問題も替えた
- 手で頼んだ夜の仕事が昼でもその日の日付で動くようにし、「仕込んで」は台帳と期日の問題を先に済ませる順にした。台帳の行の形と、prep/review.md が無いときの作り方を書いた
- 日本語の GUIDE に、スマホで受ける手順と休み方を足した。英語の地図の凡例の重なりを直した

In English

- Setup now asks three things and goes straight to the first lesson. The remaining settings and the scheduled runs come after it
- The trial lesson ends with a summary you can paste into your own course, and works in any assistant that can open its address
- `python3 tools/engine.py update` fetches the new version by itself, and stops before overwriting rules you changed
- SCHEDULE.md covers working without scheduled runs, pausing, stopping, and the steps for a claude.ai project
- The README shows a real lesson on the lesson screen instead of a transcript, and the demo's third question and the covers changed with it
- "Tidy up the records" and "prep it" work at any hour, and in the right order
- Every phrase in the English GUIDE is in English, and one full lesson with its note can be read in English

When updating (this once)

- Your version still has the old update command. Clone https://github.com/shimo4228/unwritten-textbook outside your repository and run `python3 tools/engine.py update <path to the clone>`. From the next version on, the path is not needed
- If you set up the morning run yourself with the prompt in SCHEDULE.md, add "Write to main." to it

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

In English: who the checking roles read in place of is now a setting. A trial lesson with no setup was added.

When updating

- Copy examples/roles.md to learner/roles.md, and rewrite the values in English to fit your learning environment, language and themes. Repeat until `python3 tools/roles.py check` prints ok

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

In English: a lesson now stops after each answer check until you say "next".

When updating

- Run `python3 tools/labels.py check`, and add the two keys it reports (phrase.next and phrase.next_short) to learner/labels.json in your language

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
