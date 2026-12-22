# カリキュラム (curriculum)

The learner may freely rewrite the spans, their order and the themes.

Each line is a span, and how many lessons one span takes is not decided in advance. For a finished span, the night prep changes the line so that it starts with 「- 済　」 (done). Themes are given letters A, B, C. A lesson's file name (A-01, etc.) is determined by this letter and which lesson of the theme it is.

A term (期) is a group of themes run in parallel. The morning run delivers the next lesson of whichever theme in the current term was last delivered longest ago.

- If a line starting with 「待ち」 (waiting) is placed directly under a term's heading, that term does not start and becomes a review period
- If a line starting with 「休み」 (resting) is placed directly under a theme's heading, that theme is not chosen

Write the spans, goals and theme names in your own language. The headings, the line-leading keys and the words above (「- 済　」「待ち」「休み」) are shown here in their Japanese forms; write them in the forms of learner/labels.json (for English: "## Term 1", "### Theme A <name>", "- Done: ", "On hold", "Paused"). The tools read those forms.

## テーマの扱い (theme handling)

Handling that differs by theme. The engine (CLAUDE.md, the skills, the tools) does not name themes; it reads this section. The wording at the head of each line is read by the engine and the tools, so use the form in learner/labels.json as it is. Write themes by letter, separated by 「、」 when there are several. Delete any line that applies to no theme.

- 式を使うテーマ　<letter> (themes that use formulas: apply all of 「式を使う回」 (lessons that use formulas) in CLAUDE.md)
- 計算の土台のテーマ　<letter> (the calculation-foundation theme: the procedures that underlie lessons that build up formulas are bundled at the head of the understanding side of this theme's ledger as 「戻る先の土台」 (the foundation to go back to))
- 読む形のテーマ　<letter> (the reading-form theme: handles the reading forms of formulas. Its concepts have no name form)
- 研究の進みが速いテーマ　<letter> (fast-moving research themes: confirm the latest state before writing)
- 論文本体まで読むテーマ　<letter> (themes where the papers themselves are read: do not stop at surveys; read the body of the papers before writing)

## 第1期 (term 1)

### テーマA <name of the theme>

Goal: <what you want to be able to do when you finish this theme>.

- <name of the span>　<what it covers. Give names and years of sources only if they have been confirmed>
- <name of the span>　<what it covers>

### テーマB <name of the theme>

Goal: <…>.

- <name of the span>　<what it covers>

## 候補（期とテーマはまだ決めていない） (candidates: term and theme not decided yet)

- <things you want to learn later. Add them when they come to mind>
