# Slide Design System V3 — Professional Readability & Composition

Updated: 2026-08-30 KST
Status: CURRENT for new Slide Master PPTs on `main`

## 1. Authority and evidence policy

This design system uses only widely validated references. External GitHub projects are eligible only when they are actively maintained, presentation-relevant, and have at least 1,000 GitHub stars. One-off demo repos and small personal AI-PPT experiments are excluded from design authority.

Accepted reference set at this checkpoint:
- Microsoft PowerPoint Support — official readability/accessibility guidance.
- Duarte — long-running professional presentation design and storytelling practice; one-idea-per-slide and Glance Test principles.
- Presentation Zen / Garr Reynolds — simplicity, rule of thirds, Contrast/Repetition/Alignment/Proximity.
- Presentation Process — verified YouTube channel, 25+ years practitioner experience, 1,000+ videos / 40M+ views, global corporate-training use.
- `hakimel/reveal.js` — 72k+ stars, mature presentation framework.
- `slidevjs/slidev` — 46k+ stars, actively maintained presentation ecosystem.
- `marp-team/marp` — 11k+ stars, verified presentation ecosystem.
- `gitbrent/PptxGenJS` — 6k+ stars, mature programmatic PPTX generator.

GitHub references inform engineering stability, layout/theming architecture, and reusable-slide structure. They do **not** override Microsoft/Duarte/Presentation Zen on human readability or visual communication.

## 2. Core communication formula

Every content slide must pass this equation:

`ONE SLIDE = ONE ASSERTION + ONE FOCAL VISUAL + SUPPORTING EVIDENCE`

- If a slide has two independent assertions, split it.
- Content-slide titles should state the so-what whenever possible; label-only titles are reserved for navigation/section roles.
- A viewer should understand the slide's direction from the title + dominant visual before reading detail copy.
- Decorative elements that do not support the assertion are removed.
## 3. Typography formula

For a 1280×720 PPT canvas, the normal new-deck defaults are:

| Purpose | Body | PowerPoint equivalent | Typical use |
|---|---:|---:|---|
| `text` | 28px | 21pt | read-close leave-behind |
| `balanced` | 34px | 25.5pt | business review / mixed use |
| `presentation` | 40px | 30pt | room projection / keynote |

- 24px / 18pt is a hard emergency floor for non-mirror PPT body text, not the normal target.
- Page title: about `1.55–1.8 × body`; subtitle/lead: `1.15–1.35 × body`.
- Body line height: `1.35–1.50 × font size`; title line height: `1.08–1.18 ×`.
- Card title → body gap: 16–24px. Related paragraph/bullet groups: 12–20px.
- For projected slides, treat Microsoft's “font below 30pt may be difficult” guidance as a strong reason to prefer the `presentation` profile rather than shrinking copy.
- The accessibility “6×7” convention is an upper-density warning, not a target: avoid more than ~6–7 meaningful text lines on a projected slide unless the page is explicitly a read-close/table page.

## 4. Composition formula

Use a 12-column mental grid and the rule of thirds as guides, not rigid templates.

Normal content-page geometry:
- Outer safe margin: 56–72px horizontal, 40–56px vertical.
- Primary block gap: 24–36px.
- Text card padding: 28–36px horizontal, 20–30px vertical.
- Prefer asymmetric weight such as 60:40 or 65:35 for text+visual pages. Use 50:50 only for true comparisons.
- A meaningful image/chart should usually occupy about 35–60% of the usable content area. Tiny decorative thumbnails are discouraged.
- Normal `dense`/business pages should visually use about 68–88% of the safe content zone. `breathing` pages may intentionally use less when the whitespace amplifies one focal idea.

## 5. Card and hierarchy formula

- Prefer 1–3 primary content regions per slide.
- 4 peer cards are allowed only when the four-way comparison itself is the message.
- 5+ equal rounded cards on a normal slide are a redesign signal: regroup, convert to process/table/diagram, or split the slide.
- A card is not a default wrapper for every sentence. Use naked text, dividers, bands, diagrams, imagery, and whitespace to vary rhythm.
- Use one dominant color role, one accent, and neutral support colors. Not every label should be accented.
- Use contrast, repetition, alignment, and proximity consistently: related items sit closer; unrelated groups get visibly larger separation; aligned edges form deliberate reading paths.
## 6. Rhythm and long-deck formula

A professional 20–30 slide deck should not look like one layout duplicated many times.

- Do not repeat the same card-grid signature for 3 consecutive content slides without a content-driven reason.
- Across a long deck, alternate evidence modes: hero statement, text+visual, comparison, process, data/chart, diagram, case/example, summary.
- `page_rhythm` remains narrative-driven: `anchor`, `dense`, and `breathing` are selected by the story, not by a fixed quota.
- User-requested 20/30+ slide counts are valid. Expand by splitting genuine ideas, evidence, examples, phases, cases, FAQs, and appendices — never by filler or repeated wording.
- If evidence cannot support the requested count, disclose that in the slide-by-slide preview before generation.

## 7. Mandatory pre-generation preview

After template + production preset lock and any needed research, show the full slide plan in chat **before authoring/export**.

Each row must contain:
`slide number | title | core message | key content | visual/layout plan`

Select visuals in two steps within the existing approval flow. The first full preview shows what every page says and one recommended visual treatment. After the user agrees with the content, show actual thumbnails or references for the pages where a choice matters, drawing from the [20 diagram examples](DIAGRAM_PATTERNS.md) and the approved template. Offer a clearly recommended option and at most one or two distinct alternatives, including a well-matched photo or no image when appropriate. Let “use the recommendations” confirm them in one reply; record resolved choices in the final approved plan before producing the deck.

The user may modify, delete, add, reorder, or change the requested slide count. After any modification, show the updated full plan again. Only the explicitly approved current version may generate `storyline_approval.json` and permit PPT production.

### 운영 체크리스트 (아로 · 코덱스 · 헤르메스 공통)

| 단계 | 놓치지 않을 기준 |
| --- | --- |
| 구성 먼저 | 목적·청중과 쪽별 제목·핵심 문구·추천 시각 자료·글꼴을 먼저 제시. 고정 회사 양식, 원문과 수치, 발표용과 배포용을 구분. |
| 선택은 중요한 곳만 | 메시지나 인상이 달라지는 장만 실제 미리보기 1–3개. 기존 SVG·갤러리를 먼저 쓰고 부분 비교로 충분하면 그 부분만 보여준다. 각 디자인은 기본값으로 고정하지 않는다. 내용과 최종 구성 승인 후에만 새 PPT 제작. |
| 기본기부터 | 한 장의 핵심, 읽는 순서, 정렬·행간·상하좌우 여백·대비·글꼴 통일을 먼저 맞춘다. 글이 적은 장은 번호와 핵심 문구를 키우고 묶음의 위치로 균형을 잡는다. 밀도가 필요한 회사 보고는 정보를 버리거나 임의로 재배치하지 않는다. |
| 시각 자료 선택 | 차이가 드러나는 비교, 순서도, 예외·복귀, 증거 차트 등에는 편집형 도식을 적극 사용한다. 사진은 맥락이나 증거가 될 때, 아이콘·이모지는 의미를 빨리 읽히게 할 때만 쓴다. 같은 의미·색·선 굵기를 유지하고 기호만으로 뜻을 전달하지 않는다. |
| 참고와 축적 | Microsoft 공식 기본기·접근성 지침과 공개 우수 사례를 비교해 읽히는 원칙을 추린다. 유튜브나 GitHub 인기도만으로 채택하지 않는다. 외부 사용 조건이 불명확하면 링크만 보관하고, 기존 자료 보관함에 쓰임·미리보기·출처·사용 조건을 누적한다. |
| 끝까지 검수 | 실제 내보낸 PPT를 다시 열어 편집성, 전체 문맥, 페이지 번호, 잘림·겹침·대비를 확인. 공용 자료는 읽기 순서·그림 설명도 확인하고, 모바일/PDF는 깨짐과 링크를 별도 확인한다. 기존 GitHub 인계 한 곳에 검증 근거와 미검증 범위를 남긴다. 작업이 길어도 중요한 결과나 막힘만 짧게 채팅으로 전달한다. |

[Microsoft PowerPoint 기본 작업](https://support.microsoft.com/en-us/powerpoint/basic-tasks-for-creating-a-powerpoint-presentation) · [읽기 편한 발표자료 지침](https://support.microsoft.com/en-us/powerpoint/tips-for-creating-and-delivering-an-effective-presentation) · [상황별 도식 미리보기](diagram-selection-examples.svg)

## 8. QA acceptance

The final deck must pass both machine and visual checks:
- typography/spec-lock consistency;
- text fit and overlap checks;
- design-quality heuristics for card overload, cramped line spacing, dead-space imbalance, and repeated layouts;
- PPTX contact-sheet scan for converted-pixel reality;
- no silent reduction below approved typography to solve overflow.

When a visual defect remains, fix the owning layout/content source rather than cosmetically shrinking everything.

## 9. Visual polish pass: readable at actual viewing size

These checks extend V3; they do not replace company/mirror constraints, change the chosen master, or bypass the preview and approval gates. Preserve approved wording, facts, and figures. Structural changes such as splitting slides or moving material to notes need the normal review if they alter the approved plan.

- **Size by delivery.** In standard widescreen PowerPoint, start around 21–25 pt for read-close reports and 28–30 pt for projected body text, using the corresponding V3 source profiles. Treat 18 pt as the existing emergency floor for essential words and labels in new, non-mirror work, not as a target. Footnotes and source lines may be smaller only if they remain readable in the intended format; never reclassify an essential label as a footnote. Check effective PowerPoint text-run sizes (including inherited sizes and autofit), rather than assuming SVG pixel sizes translate unchanged in every slide size.
- **Make low-density slides feel intentional.** Scale up the main statement or key number one step, and use a stronger weight locally instead of bolding the whole page. Anchor the focal block to the common title or content grid. A single generous column or one strong typographic block can fill the frame optically without extra cards. Avoid a small island of equal-sized elements. Review open space around the focal block rather than forcing a percentage on sparse slides.
- **Check the lower edge and both sides explicitly.** Frame the title, content, and footer bands separately. Within the usable content band, compare top/bottom and left/right margins at actual viewing size. If a few lines huddle at the top or the body is stranded on one side, first enlarge the focal type, move or resize the whole content group on the grid, adjust spacing between related groups, or distribute content between two meaningful regions. Do not stretch individual line spacing to fill a void. Intentional asymmetry is fine when the opposite side has a counterweight or a clear reading path; do not force equal margins or fill all white space. Flag unexplained empty bottom bands or lopsided compositions during the rendered review.
- **Use lightweight diagrams to organize content.** For a genuine sequence or comparison, prefer aligned editable labels, a timeline or short connector path, and a single accent; group supporting text close to the step or data it describes. Avoid repeating heavy outlines, gradient effects, or decorative photos to fill blank space. Check connector alignment, label readability, section breathing room, and left-to-right/top-to-bottom reading order.
- **Sparse numbered flows.** Where the steps are the focus, enlarge the number and its badge together so the number remains easy to scan from a distance. Keep stage centers optically compact within the page grid, with room for labels. Replace a long, thin line that competes for attention with a short, unobtrusive editable preset chevron in a softer supporting color when the meaning is simple progression. Keep the connecting mark quieter than the numbers and text; don't add decoration simply to fill gaps. Use real labelled connectors instead when branches or exceptions need explaining. Recheck actual PowerPoint rendering of number alignment, spacing, editable objects and distinct footer count.
- **Type family and emphasis.** Use one approved family consistently per deck, with roughly three roles: bold title, semibold emphasis, regular body. Use the approved brand face where required; otherwise present a suitable approved alternative if appropriate. Never silently substitute a missing selected font.
- **Use visuals as evidence, not decoration.** Choose a photo when the real situation or object matters, an editable flow when relationships or steps matter, and an editable chart when comparison or change matters. If a short statement alone communicates the point, omit the visual rather than filling space. Do not copy source imagery or visual assets merely because a reference is public.
- **Check which slides would benefit from a diagram by default.** Consider one when the content has sequence, causality, comparison, ownership, or milestones; choose a process, paired contrast, clear grouping, or timeline accordingly. Use a relevant photograph when the real scene or object itself matters. A presentation should normally have one dominant exhibit on a given slide; a detailed report may group several well-labelled exhibits. No imposed diagram or image quota, and no decoration to occupy space. Preserve editable labels/connectors when supported.
- **Gallery and review UI.** Clearly label the ranked recommendations as a shortlist and provide access to the current full catalog. Show an actual interior preview (content, process, comparison, or data as appropriate), not just the cover. Keep visual style selection separate from delivery preset. Follow the existing fallback when the real picker cannot render.
- **Two scales of QA.** Reopen/export the actual PPTX and inspect the contact sheet for hierarchy/rhythm, then inspect at least the title, a sparse page, and a dense page at normal audience viewing size, including a mobile-sized view without zoom. Check that the point is discoverable at a glance, labels are readable, visuals are meaningful, and font rules were not silently defeated to fit content. A PowerPoint render is not proof that the physical phone was tested. If the presenter or recipient must confirm legibility, mark that separately. Keep editable text, chart, table and geometric objects where the authoring route supports them.
- **Shared use.** ChatGPT, Codex and Hermes use this same approved source rather than separate threshold lists. Different hosts may render and present previews differently. Do not claim that another host has picked up a change or can reproduce it without a fresh test.

Reference examples, used for principles rather than copied assets: [Microsoft PowerPoint accessibility](https://support.microsoft.com/en-us/accessibility/powerpoint/make-your-powerpoint-presentations-accessible-to-people-with-disabilities) (type and white space); [Duarte slide-design examples](https://www.duarte.com/blog/perfect-your-slide-design/) (contrast and fewer decorative elements); [UK Government Digital Service presentation examples](https://gds.blog.gov.uk/2016/04/07/giving-clear-presentations/) (big text and an image only when it explains the point); [Samsung Electronics public 4Q 2025 IR presentation](https://www.samsung.com/global/ir/reports-disclosures/public-disclosure-view.84545/) (key figures separately from supporting detail); [Presentation Process flow makeover](https://www.presentation-process.com/business-presentation-slide-makeover-flow-diagram/) (a flow when steps are the point); [PptxGenJS](https://github.com/gitbrent/PptxGenJS) (editable-object engineering reference only; no new dependency or converter).

### Operational review and implementation references

- Use the [synthetic before/after examples](visual-polish-comparison.svg) to calibrate the difference between “larger content with a clear focus” and simply adding objects. This is a teaching preview, not a registered template, actual slide selection, or PowerPoint rendering.
- [Slidev layouts](https://sli.dev/guide/layout) demonstrate explicit layout roles rather than one wrapper for every page. In the Slide Master plan, identify the interior role that best presents each point, and show that actual registered interior preview before confirming a visual design.
- [reveal.js Overview Mode](https://revealjs.com/overview/) demonstrates reviewing the entire sequence at once. Use the existing final all-slide contact sheet for rhythm and missing or repeated layouts; inspect individual pages separately at the likely viewer scale. These are two distinct checks; do not import the presentation framework.
- [PptxGenJS chart examples](https://gitbrent.github.io/PptxGenJS/docs/api-charts/) illustrate structured chart authoring. Keep Slide Master's existing native PPTX converter and prefer editable charts, tables and connector shapes over flattened screenshots. Do not adopt a new library or copy upstream examples into a company deck.
- Optional post-export triage: run `python .claude/skills/ppt-master/scripts/pptx_visual_readability_audit.py FILE.pptx --target 21` for a report or use `--target 28` for projection. It only reports counts and potential exceptions (including declared sub-18 pt text, unresolvable sizes and autofit); it does not extract text, mutate the deck, or pass/fail the design. Check important words, custom footnotes, actual ordering and charts directly in PowerPoint. It is not wired into production or a replacement for visual QA.

### Slide progress: current / total

Default for every slide in a new presentation, including cover, section and closing slides: show an unobtrusive, legible `current/total` marker in a consistent footer slot (normally bottom-right), for example `6/10`. Use ordinary digits with no zero padding; the slot must still fit three-digit slide counts, or use a compatible master footer placement. The marker counts visible slides in their final presentation order, including visible appendices; hidden slides outside that sequence do not change the displayed total. Do not depend on a manually typed total from the approved outline. After additions, deletions, hiding, or reordering, regenerate from the final sequence, then verify the first and last slide and all counts in the actual reopened/exported deck. Keep the marker editable and separate from decorative footer lines. If an expressly fixed company or exact-copy layout prohibits a marker, flag the exception before changing that layout or omitting the marker.

## 10. Story structure by audience and outcome

Decide what the audience should understand, feel, or do after the last page. Use that one through-line to test every slide. Start with the shortest structure that serves the goal rather than using one opening for every audience.

| Purpose | Recommended sequence | Appropriate evidence |
|---|---|---|
| Executive decision | Requested decision → why now → evidence and options → recommendation, risks and owner/date | A numeric exhibit or honest comparison with a concrete ask |
| Persuasion | Shared current reality → better possible state → contrast and proof → feasible first action | Show current and proposed service separately; don't imply proof before a pilot |
| Empathy or training | Familiar situation → point of friction → better response → practice or takeaway | A documented example or a clearly labelled hypothetical scenario |
| Detailed report | Summary → scope/method → findings → exceptions and next actions → detail or appendix | Preserve required facts, exact values, source, and dates; dense company pages are not automatically errors |

Write slide titles as meaningful sentences where practical; the focal exhibit should demonstrate that sentence. Use different page densities deliberately: create a pause before the pivotal contrast or decision and a detailed page when the reader actually needs it. Related lines should sit closer than unrelated groups. The V3 body line-height range is a starting point, not a universal law; preserve fixed forms, avoid squeezing text to fit, and check the exported slide on the intended display. Avoid clipping and arbitrary horizontal stretch. A well-composed infographic may inspire composition and lighting, but do not flatten editable text, editable diagrams, tables or figures into a full-slide image by default. Photo-only elements can remain separate editable image objects; the layout preview is not the delivered authoring source.

Primary references: [Duarte on current reality versus possibility](https://www.duarte.com/blog/ultimate-guide-to-contrast/), [TED's through-line and storytelling guide](https://masterclass.ted.com/course-overview), [Penn State assertion–evidence](https://www.assertion-evidence.com/), and [Microsoft PowerPoint accessibility](https://support.microsoft.com/en-us/accessibility/powerpoint/make-your-powerpoint-presentations-accessible-to-people-with-disabilities).

### Reference asset intake

Keep canonical workflow and visual selection instructions here. A user's private reference library may store mutable or larger assets without adding them to the public repository. Maintain one index of the source URL, author, date checked, licence or permission, attribution text, category and pending/approved status. Prefer links for publicly viewable examples with unconfirmed reuse rights. Copy only self-authored/authorized materials or assets whose reuse terms are confirmed for the intended use; keep attribution intact and distinguish embedded third-party media. Do not move or expose private company originals. Check for duplicates before adding. Existing approval, consent, and PowerPoint visual review remain in force.

### Regression checklist from actual output review

- Check each section/header band in the exported PowerPoint image, not just the authored color values. A master fill may survive a local recolor; verify legible foreground/background contrast after reopening.
- Check footers at normal scale and at a mobile-sized render. Labels, source text and the current/total marker must not touch or cross master/footer rules. Verify an actual first/last count once numbering is enabled.
- For Korean PDFs, render the pages with the final font and inspect punctuation as well as Hangul. If the font lacks a glyph, use a supported equivalent (or an approved embedded font) and verify the exported file and its link annotations, not only the source text.
- Record each material failure, its fix and evidence in the existing project handoff. Add a small reproducible fixture or targeted verification when practical. A rerender is required after changes; document manual, mobile and other-host checks separately instead of claiming a blanket pass.

### Consistent visual language across the whole deck

Keep one narrative thread and a repeatable visual grammar: the same icon, word, color and step number must mean the same thing every time. Set type, spacing, reading order, contrast and alignment before adding devices such as a callout, arrow or emoji. For business slides, use one line-icon family and one functional accent; do not mix filled and outlined families just to decorate. For instructional slides, hand/pointer gestures may highlight a tap or point, and numbered circles can guide sequence. Use a number or a verb as well, not an emoji, shape, or color alone. Do not assume finger gestures translate consistently across cultures. Check the actual exported font and glyphs. Review the contact sheet and titles in order for continuity before examining individual slides. The [expanded situation index](DIAGRAM_PATTERN_INDEX.md) helps shortlist; use one or two relevant alternatives, not the entire collection for every choice. [Lucide](https://lucide.dev/license) is a useful consistent outline family; keep the upstream ISC and applicable Feather MIT notices. [PowerPoint's Insert Icons](https://support.microsoft.com/en-us/powerpoint/insert-icons-in-microsoft-365) is an in-app alternative and is not a source to bulk-copy into a shared library.
