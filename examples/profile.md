# 学習者の設定 (the learner's settings)

CLAUDE.md loads this document and treats it as part of itself. When the engine (CLAUDE.md, the skills, the tools) says "the learner", it means the person written here. 「学ぶ環境」 (learning environment) is the premise from which the engine's three principles come. When the engine is copied to the public repository, this folder is not copied.

The contents of this template are an example of someone who studies on a commuter train with only a smartphone. Rewrite them to describe yourself in the dialogue of skill: setup.

The contents are written in the learner's own language. The section headings and the line-leading keys (such as 「- 名前　」 and 「- 時間帯　」) are shown here in their Japanese forms; write them in the forms of learner/labels.json (for English: "## Learner", "- Time zone　Europe/Berlin"). The tools read those forms. The English in parentheses and inside the placeholders is only a gloss.

## 学習者 (the learner)

- 名前　<name: the name you want to be called by>. This name is used when addressing you and when writing in the notes and ledgers
- 時間帯　<time zone: the time zone where you live, e.g. Asia/Tokyo, Europe/Berlin. Dates and "today" are counted in this time zone>
- 届ける言語　<delivered language: the language lessons, questions and notes are written in, e.g. 日本語, English, Deutsch. If this line is absent, Japanese>

## 学ぶ環境 (learning environment)

The conditions under which the learner reads lessons and answers questions. The body text, questions and delivery are all made so that they work within these conditions. If the conditions change, rewrite this section. If the engine's rules stop fitting these conditions, fix them in the order of 「決まりを変えるとき」 (changing the rules) in CLAUDE.md.

- On a commuter train, using only a smartphone. The ride is about 30 minutes. No paper or notes, and going back to an earlier screen takes effort
- The screen is small, and reading is skimming in a swaying carriage. When parallel items are strung together with commas in one sentence, the eyes slide over them, and the mind needed for the problem is taken up by reading
- Few numbers and premises can be held in the head at once. Having to remember the numbers from the previous question, or answering two things at once, is by itself a cause of misses
- Replies are typed with a thumb. Symbols are hard to type, and a vertical bar comes back as / or a full-width ｜
- On the choice-button screen, the text written before it cannot be seen
- Concepts from several themes are handled in parallel, so similar lists get mixed up easily
- Several lessons may move forward in one day
- Long questions are tiring just to read, even when the answer is right. Whether a question passed does not show alone whether it is a good question

What you find out while using it (where you misread, what tires you) is added here one line at a time.

## 学習者について（例や問いを選ぶための背景） (about the learner: background for choosing examples and questions)

- <What you are interested in and what you practise. Examples and 「今日の引っかかり」 (today's snag) are chosen from here>
- <Fields you have already studied deeply and need no introductory explanation for>
- <Things you feel weak at and places where you tend to stumble, as far as you know yourself>
- <Subjects you do not want used in examples, if any (e.g. you want to avoid talk about work)>

## 置き場所 (locations)

If a line is not written, that function is not used.

- 公開用の写し　<public copy: if you publish the notes and body texts with names masked, that public repository. Names to mask are in learner/public-copy-names.txt, and lines to omit from the copy are in learner/public-copy-omit.txt>
- 写しから外す話　Specific matters of health, family, money and relationships<, and any other matters you want left out of the copy>
- 記事にするとき　<when writing articles: where drafts are kept and the procedure, when writing articles from your learning>
- 本体の公開　<publishing the engine: if you grow the engine (rules and tools) yourself and publish it, that public repository. Leave it unwritten if you only use the published engine>
