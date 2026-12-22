# Figure rules (図の決まり)

Apply to figures for lessons (figures made in the prep, and figures drawn during a lesson).

- A figure is a tool for explanation. For the parts of the body text's explanation that get across faster when shown as a picture (which part of a formula is what, what expands into where, a comparison of two things, a flow, the size of quantities), make a figure shown at that spot. Do not fix one per section. A section may have any number of figures, or none. Do not make figures that only restate the body text, or decorative figures
- One figure shows one thing. Draw only what that explanation needs. If a single figure that sums up the whole helps the explanation, make that too as one figure
- Write the body text and questions so they work without the figures. Figures do not remain on the button screen or in the dialogue record
- Do not draw the answer to a question in a figure that appears before that question. A figure shown in the answer check may be made separately
- Choose the shapes, colours and aspect ratio each time to fit what that figure is meant to show. There is no fixed style
- It must be readable on a phone screen held upright. Width 1200px; height depends on the content (up to about 1600px as a guide). Even the smallest text is 36px or larger. Margins of 60px at the left and right edges
- Give colours meaning (p is blue, q is orange, and so on). Within one lesson, use the same colour for the same thing. Do not make colour the only way to tell things apart; add names or line styles too. When unsure, use a white background, #1A1A1A for text and lines, and take colours from #0072B2 (blue), #E69F00 (orange), #009E73 (green) and #D55E00 (vermilion) (a set that is easy to tell apart even for people who see colour differently)
- The typeface is Noto Sans CJK JP. Formulas may be set with matplotlib's mathtext, and a figure that adds marks or annotations to a formula may be drawn entirely in matplotlib
- Take the words and numbers in a figure from the body text (in the prep, the lesson plan's draft). Do not add people's names, years or numerical values that are not there. The writing rules also apply to the text inside figures
- Figures made in the prep go in prep/<lesson>/fig<n>.png (n is the order in which they appear in the body text), with the source file (.svg or .py) under the same name next to it. In the draft, write 「（図 fig<n>）」 (figure fig<n>) at the spot where the figure is shown. If there is one figure that shows the lesson's core best, name it core.png and write 「（図 core）」 (figure core) (it is shown as the previous lesson's figure at the start of the next lesson)
- For know-how on drawing, read the agent's skill for drawing figures if 「届ける道具」 or 「調べる道具」 in learner/runtime.md names one. For size and text rules, this document takes precedence
- The retention maps (prep/map/) are drawn by tools/retention_map.py, not by hand. The tool holds their colours and sizes

## Making PNGs (PNG にする)

Convert from SVG with rsvg-convert, or with cairosvg if that is not available. If there is no Japanese font, install Noto CJK before converting. Weight 500 needs Noto Sans CJK JP Medium, so check with fc-list and add it if it is missing (fonts-noto-cjk-extra on Debian-based systems). If it cannot be added, the text is drawn in Regular; go ahead as is and write it in the final report. Open every resulting PNG with Read, and if there is garbled or missing text, overflow or overlap, fix it and redraw

## Formula images (式の画像)

Formulas that get an image under "Lessons that use formulas (式を使う回)" (formulas whose structure shows through vertical and horizontal layout) are rendered to PNG with matplotlib's mathtext during the prep and put in prep/<lesson>/eq<n>.png (n is the order in which they appear in the body text). In the lesson plan's draft, write 「（画像 eq<n>）」 (image eq<n>) right after the plain-text form of that formula. Export it at a size where the formula reads across the full width of the screen. Open it with Read and check that the letters under Σ, the upper and lower limits, and the fractions are typeset. When adding marks to a formula to show how to read it, make a figure (fig<n>) rather than a formula image
