# Latest project handoff

## 현재 상태와 다음 작업 · 2026-12-21 KST

- **재제작 완료 · 12월 21일 사용자 요청:** 전날 검토용 PPTX 9개를 원본과 구분해 휴지통으로 옮기고, 원본 10장은 변경하지 않았다. 원본으로 각 장을 새로 제작하고 같은 배율로 PowerPoint 실물 검수, 주요 텍스트 및 SVG 개별 편집·저장·재열기를 거친 뒤 다음 장에 착수했다. 최종 10장을 통합해 다시 열었고, 배경색 차이를 수정한 뒤 원본과 대조했던 개별 검수 렌더와 최종 10장의 시각 일치 및 텍스트 개체 182개·SVG 인스턴스 91개를 확인했다. 합친 파일의 SHA-256 `9114b3ffc9e83c29f837dd97e9bbcb8ba6572579b2aed90ef94609783c439db6`. 정확한 원본 글꼴·미세 텍스처는 확인 불가, 유사도 수치는 산정하지 않았다. 상세 위치와 장별 기록은 비공개 F1 작업 공간 및 기존 개인 노트에만 보관했고, 회사 자료나 링크를 저장소에 게시하지 않았다. 플러그인 운영 배포는 이 작업과 별개다.
- **공통 도식 검수:** 복제와 추천 제작 모두 캡처나 기호 대신 편집 가능한 SVG 기반 곡선·벡터를 우선한다. 같은 배율에서 화살표 끝점·접합 틈·겹침·테두리·그림자, 글자의 크기·굵기·자간·행간·여백을 각각 검수한다. 추천 모드에서는 기존 그림을 기계적으로 복제하지 않고 전달 목적에 맞는 새 도식을 만든다. 원본이 이미지인 경우 정확한 폰트는 추정과 구분한다.
- **복제 모드 장표별 통과 기준 (12월 21일 사용자 확정):** 한 장씩 원본을 분석하고 제작한 뒤, 실제 PowerPoint에서 저장본을 다시 열어 원본과 같은 배율로 나란히 또는 겹쳐 비교한다. 원문·숫자·라벨·아이콘 누락과 대체를 먼저 확인하고, 글꼴·크기·굵기·줄바꿈·자간·행간·여백, SVG 윤곽·크기·위치·색·선 굵기·화살표 접점과 잘림을 확인한다. 차이가 있으면 그 장에서 수정하고 다시 렌더링한 후 통과할 때만 다음 장으로 넘어간다. 불가피한 차이는 숨기거나 통과로 표시하지 않고 검토 대기로 남기며, 사용자가 넘기라고 하면 예외를 기록한다. 개체가 파일 안에 있다는 사실은 화면에 보이거나 따로 편집된다는 증거가 아니다. 최대한 동일하게 맞추되, 측정하지 않은 유사도를 99%·100%라고 단정하지 않는다.

- **시작 메뉴 계약:** 스킬·플러그인 양쪽에서 **복제 모드 → 양식 적용 모드 → 추천 모드** 순으로 제시한다. 명시적으로 지정한 모드는 중복 질문 없이 사용하되, 별도의 구성안·배포 승인 절차는 바꾸지 않는다. 이 항목은 합의한 메뉴 사양이며 현재 설치본에 적용했다는 뜻은 아니다.
- **다음 검증 · 설치본 자동 제작 경로:** 다음에 스킬·플러그인을 검증할 때 시작 메뉴가 합의한 세 모드 순서대로 나오고 사용자가 지정한 모드를 다시 묻지 않는지 확인한다. 합성 원본 한 장으로 실제 복제 진입→저장→PowerPoint 재열기·렌더→글자와 대표 SVG 개별 수정까지 시험한다. 완료한 AX 덱은 테스트 입력으로 쓰거나 다시 수정하지 않고, 운영 설치·배포·병합은 별도 범위다.
- **읽는 기준:** 이 검토 브랜치의 `LATEST.md`가 현재 검토 이력의 원본이다. 기본 브랜치의 예전 체크포인트, 외장 백업, 초안 PR은 최신 운영본을 증명하지 않는다. 이후 확인은 실제 브랜치·커밋, 실행 환경·버전, 결과물·검증 범위를 함께 대조한다.
- **과거 이력 · 12월 20일 10장 편집 시안(새 재제작으로 대체):** 별도 편집 환경에 10장을 재구성했다. 원본과 기존 검토본을 바꾸지 않았다. 이미지 원본에서는 정확한 글꼴명·포인트 값을 확인할 수 없어 F1 글꼴의 제목 폭을 비교했다. PPTX 내보내기와 F1 PowerPoint 제한된 보기에서 정상 열기를 확인했다. 패키지에서 총 446개 네이티브 도형, 전 장 글자 개체, Noto Sans KR 글꼴 지정, 전체 장표 이미지 및 원본 도구 워터마크 0개를 확인했다. 실제 편집·저장·재열기와 원본 픽셀 유사도 측정은 미검증이다. 비공개 결과물과 링크는 공개 저장소에 포함하지 않는다.
- **확인 완료 · 11월 보관본 분류:** 2026-11-08 보관본은 0.4.5 / `0d66249` 기반의 합성 검토 샘플이다. 최종 PPTX 2장에 네이티브 도형 24개, 표 3개, 차트 1개가 남아 있으나 실제 원본은 포함돼 있지 않고 원본 비교 기록은 일부만 있다. [사진 복제 검토 PR #11](https://github.com/FriendY0421/slide-master/pull/11)과 [연결 PR #12](https://github.com/FriendY0421/slide-master/pull/12)는 초안 근거이며 현재 운영 검증으로 간주하지 않는다.
- **① 복제 모드:** 시작 전에 원본 문구·수치, 글꼴 후보·크기·굵기·줄바꿈, 아이콘·선·좌표를 분석하고 확인 범위를 알린다. 원문 오류 가능성은 별도 검토 항목으로 두며 승인 없이 대체하지 않는다. 한 덱 안에서 제목 서식을 통일하고 본문·주석은 역할별로 통일한다. 원본 글꼴이 이미지에서 불명확하면 실측 폭을 기준으로 F1 설치 글꼴을 먼저 비교하고, 적합한 글꼴이 없을 때 승인된 글꼴 보관함 또는 삼성원 대체 적용을 검토한다. 글자는 네이티브 PowerPoint 텍스트로, 표·데이터 차트는 원래 편집 가능한 형태로 유지한다. 그림·장식선·화살표는 각각 선택할 수 있는 SVG 자산을 우선한다. SVG 안의 글이 윤곽으로만 들어 있으면 텍스트 직접 편집 가능이라고 표시하지 않는다.
- **② 양식 적용 모드:** 샘플 양식과 새 내용을 함께 받는다. 편집 가능한 틀을 복제한 뒤 새 텍스트·수치·적절한 그림만 맞춰 넣는다. 회사/본부가 준 양식을 제출 조건으로 보고 마스터·레이아웃·슬라이드 크기·지정 제목/머리글·필수 표 항목과 지정 위치를 먼저 식별해 유지한다. 기존 예시의 이름·실적·수치를 재사용하지 않고, 해당 조직의 확인된 원문·내용만 지정 칸에 넣는다. 제목/본문의 역할별 크기와 글꼴, 줄바꿈, 지정 도식·이미지 자리의 맞춤을 검수한다. 넘칠 때는 임의로 축소·문구 변경·양식 변경하지 않고 승인 가능한 조정안을 제시한다. 원본은 보존하고 편집 가능한 사본에서 작업한다.
- **③ 추천 모드:** 주제·대상·용도(보고/발표)를 먼저 확인하고 기존 템플릿 후보를 여러 개 추천한다. 선택한 템플릿에 맞춰 창의적으로 구성하되 기존 구성안 확인·제작 승인 절차를 지킨다. 보고용은 근거·비교·주석을 한눈에 확인할 수 있게, 발표용은 핵심 메시지·큰 글씨·단순 도식을 위주로 구성한다. 두 용도가 함께 필요하면 읽는 순서와 정보 밀도를 구분한다. 복제에서 확인한 분기·순환·단계·지표 표현을 내용에 맞는 장표에만 적용한다. 비교·흐름을 읽기 쉬워지게 만드는 경우에만 이미지와 아이콘을 쓰며, 수치가 없는 곳에는 임의로 그래프를 추가하지 않는다. 기존 아이콘을 우선 재사용하고 동일한 선 굵기·색을 맞춘다.
- **로컬 도구 검증:** 무료 Lucide SVG MCP 1.0.0을 고정해 로컬 프로토콜 연결, 목록, bell-dot 검색 및 유효 SVG 반환을 확인했다. 로컬 플러그인 목록 등록 파일을 만들었으나 Codex UI에서 설치·호출까지는 아직 검증하지 않았다. 서비스 계정·API 키·유료 생성은 사용하지 않았다.
- **과거 이력 · 1·2장 초도 복제 검수:** 1·2장 실물 비교 의견을 반영해 같은 크기로 렌더링한 원본·복제본을 한 장씩 대조한다. 제목·본문·주석별 글자 폭·높이·굵기·행간·줄바꿈·대비 및 도형 좌표·크기·테두리·그림자·이미지 윤곽을 기록한 뒤 다음 장으로 이동한다. 원문은 바꾸지 않고 맞지 않는 점은 별도 표시한다. 아이콘은 유사한 편집 가능 SVG를 우선 검토하고, 없으면 벡터로 재구성하여 삽입 전에 미리보기를 검토한다. 2장 유형별 글자 서식의 별도 시험본에서 텍스트 변경 없음까지 확인했다. 시각 검수·통합은 아직이며, 상세 장표 및 비공개 자료는 개인 기록에만 보관한다. 이 기록은 1·2장 초도 비교 당시의 상태다. 현재 재개 항목은 문서 상단을 따른다.
- **과거 이력 · 전날 10장 시안 작업(12월 21일 재제작으로 대체):** 4장 원형 화살표, 5장 곡선 분기, 9장 입체 계단 및 2·3장 대표 아이콘의 원본 유사도를 우선 개선한다. 원문·줄바꿈·글꼴 대체와 도형의 실제 편집·저장·재열기를 격리 사본에서 재검증한다. 복잡한 SVG는 확대 가능한 벡터인지와 PPT의 문구·연결선이 각각 수정 가능한지를 따로 판정한다. 4장 최신 시안을 적용할 때는 먼저 한 장짜리 사본에서 연도 텍스트와 연결선 하나를 각각 수정해 저장·재열기하고, 곡선 글자가 윤곽선으로만 남으면 그 부분은 텍스트 편집 불가로 기록한다. 현행 슬라이드 마스터 복제 경로의 실제 동작 조건은 별도 격리 시험으로 확인한다. 운영 배포·병합 및 원본 교체는 하지 않는다.

## Current review — visual polish and actual-size readability

- **Status (2026-12-19 KST):** Review source `c7869cf5359d52599165fddab8acbf84ea022328` was verified in an isolated Codex Cloud checkout. Existing F1 acceptances cover the one-slide structured export and the hidden/reordered copy described below. Multi-slide normal export and fixed/replica route acceptance remain open. Keep the two uncommitted F1 entries in place and use an isolated copy for any later run.
- **Cloud evidence (same review source):** The guarded exporter returned exit 1 for an empty project with no `template_selection.json` and wrote no output. The existing owned two-slide reference PPTX from the earlier composition work reopened in python-pptx and rendered via LibreOfficeDev 26.8.0.0.alpha0 to PDF and two visually inspected PNGs. Both pages had zero current/total text counters, three native tables and one native chart remained across the deck, and source SHA-256 stayed `5b3715bf4f9236948ebb3ee9d4f5ae1de833910bfca56c45f715a8de8a3b8510`. This checks the existing preservation sample only. No new numbered deck or fixed/replica export was produced.
- **Earlier composition work in this chat:** PR #14 source `e20ee74f83677839e85e59f06a725f61946c5b75` is preserved in the prior branch. Its later [0.4.10 release and PowerPoint round trip](https://github.com/FriendY0421/slide-master/blob/68b2ead9efd1f136b43adc64763f33bf2c077d91/docs/ppt-project/COMPOSITION_RELEASE_20261111.md) records the approved private release, two-slide visual review and successful editing, saving and reopening of native text, table, picture position and chart data. The owning record limits this to the synthetic fixture and records no new loaded-plugin generation test.
- **Additional review evidence (2026-12-19 KST):** Read-only F1 Python checks at SVG progress blob `a1866aab0918a9b3d031d4774c6c266ddc0323d8` passed six cases: the two-digit `12/12` update changed only the intended slot, a repeat was identical, and duplicate, nested, literal-lookalike and commented duplicate markers failed closed. No local files were written by these checks and no Actions, merge or release ran. This is not a substitute for multi-slide native PowerPoint verification.
- **Change:** [Design System V3 §9](../ppt-project/DESIGN_SYSTEM_V3.md#9-visual-polish-pass-readable-at-actual-viewing-size) distinguishes report and projection sizes, gives sparse slides one strong focal point, limits decorative imagery, requires true interior previews with the full catalog accessible, and adds actual PowerPoint and mobile-size review, including unexplained lower whitespace, left/right balance and lightweight editable diagrams. All preview, selection, font and permission gates remain.
- **Version / evidence:** Design and operational review at `a2cfad1b30ec9b984b55873f5c66334f9d7f4052`; opt-in auditor and synthetic regression fixture at `e3e491590d87e3f531a6e9f87328d30eaccf3e09`. The optional auditor also ran on a 10-slide editable test export in Windows, found declared undersized runs, and left the input unchanged (matching SHA-256 before and after). Python compile and the synthetic checks passed for explicit and default sizes, unresolved text, autofit, footer placeholders, table cells and aggregate-only output. The [synthetic comparison](../ppt-project/visual-polish-comparison.svg) was rendered and visually checked; no original deck, private asset or link is included.
- **New user requirement:** Show the current and total slide count by default (e.g. `6 / 10`) from the actual final visible slide order. Stored in [Design System V3](../ppt-project/DESIGN_SYSTEM_V3.md#slide-progress-current--total), commit `2bfa42ad8f4ed81ebaee5741da04a218b5080956`. The optional editable footer tool was added on this review branch (`c6f30a2bd6a33558bd0e3f4a8cec15e69c42ae79`). It created a private copy, replaced eight existing counter labels, used white on the dark closing page, and passed actual PowerPoint readback of all `1/10` through `10/10` labels. The original comparison file was unchanged; the tool is not yet automatically invoked by the default exporter. The hidden/reordered synthetic regression is now complete on the review branch: `b0db394151c773b13b805782d1b2eb926ac18bdd` adds an explicit slide-part/shape/label match, and `bb49b378e4918126b5294b2e3b281d22ae12742b` verifies a reordered dark close, a hidden slide, single editable `1/3` through `3/3`, preserved neighboring wording, rejected mismatches without output, repeat export, and unchanged source. The review fixture was reopened with python-pptx and on F1 in actual PowerPoint. PowerPoint readback confirmed exactly one `1/3`, `2/3`, and `3/3` in order, zero counters on the hidden slide, and a rendered white `2/3` on the moved dark slide. Review-branch authoring workflow now runs source progress sync before final preview and a nonwriting check before export (`335d72319f155b31f00e76d93f5a5db906e7a362`, workflow `6ac1d22440d3ae3b81eae10f80c8013e1faf08c3`). Explicit source text is filled in the same lexical order as export; a synthetic test passed reordering, missing-marker rejection before writes, and preservation of all other bytes. Existing deck and fixed-layout routes are excluded. The normal guarded production `svg_to_pptx.py` entry point passed on F1 using an isolated copy of the previously approved synthetic McKinsey / Executive Brief project. Its marked structured carrier flowed from `0/0` to `1/1` in the source, passed the nonwriting check and the native PPTX export, and reopened with exactly one editable `1/1`, no `0/0`, and a visibly clear bottom-right label in actual PowerPoint. The source SVG hash was unchanged. Test covers the structured slot on one approved layout; other catalogue layouts and default-branch activation are not claimed. No release change. If live desktop interaction truly requires unlocking, request that the owner unlock via the official Windows UI. Use approved noninteractive work first and never request the password.
- **New design choices:** [Twenty original diagram previews](../ppt-project/DIAGRAM_PATTERNS.md) cover workflow, execution, comparison, and structure. Users see the complete content outline and the recommended treatment first, then can choose the diagram, image, or no image on relevant pages before the approved plan is produced. The reference catalog is not a registered template or runtime Picker change. Catalog commit `3d875b7d4db746b8334a9e890fd62d473636e720`.
- **Story and reference library:** Presentation/decision, persuasion, empathy/training, and dense-report narrative structures and a rights-checked reference intake process are in [Design System V3 §10](../ppt-project/DESIGN_SYSTEM_V3.md#10-story-structure-by-audience-and-outcome), commit `befeba19d3cb4bbb0d8f01b29b63da4b8261511b`. An owner-only Drive library was created inside the existing project folder with a rendered diagram sample sheet, SVG, and a short linked reference guide. External examples were linked rather than copied. No private URL is recorded here.
- **Regression evidence:** The design checklist now explicitly checks rendered header contrast, footer/master-line collision, Korean PDF punctuation, and PDF hyperlinks. A corrected two-page source index rendered with supported punctuation and retained all ten link annotations. Checklist commit `0cff2bb953e69fc56931395000191369317fdd47`. These are release-review checks, not automatic gates.
- **Expanded reusable source set:** The searchable [situational index](../ppt-project/DIAGRAM_PATTERN_INDEX.md) adds 40 documented design candidates to 20 rendered in-house examples. Fifty original Lucide SVG icons were organized privately by flow, status, time, field/customer and reporting, with file-level source references and full upstream licence including the Feather notices. [Design System V3](../ppt-project/DESIGN_SYSTEM_V3.md) keeps one visual language and one through-line across slides. Public repo contains no private Drive location or company assets.
- **Current shared checklist / visual selection:** The existing [design source](../ppt-project/DESIGN_SYSTEM_V3.md) consolidates approval before production, selective and reusable previews, type/spacing and accessibility fundamentals, meaningful icon and emoji usage, editable diagrams, source rights, actual-output QA, and concise progress updates. Four original [diagram previews](../ppt-project/diagram-selection-examples.svg) (two previously discussed sequence treatments, an exception path, and a decision/conditions pattern) were rendered, visually reviewed, and indexed without registering any new production template. Design `dff015a813776a17406e2391f653a4a421d63062`, gallery `46f1d8c147e87c8ac3d1a3c241cd49b76e27aa12`, index `290f6f795eddc703be6ee22294ae8b3a9fc4f89c`. Existing Codex and Hermes references point at this same review source; no new Hermes session test for these exact amendments, no PPTX claim for the diagram examples, no default-branch promotion.
- **User feedback / flow revision:** In the private one-slide acceptance sample, the original step numbers and long connectors left the middle visually empty. A separate tested revision increased the step numbers from 22.5 to 33 pt, tightened stage centers and used two compact native PowerPoint chevron presets in a quieter color. Preserved all wording and the footer. Actual Windows PowerPoint rendering showed no clipping or overlap. The common design source records this as a situational rule for Aro, Codex and Hermes, not a mandatory chevron for every flow, and main remains unchanged. Design revision `30d370e4d5d2af8bb232dfedec8509527f688325`. Follow-up: the owner found the revision better but wanted more deliberate connectors. Three connector-only visual mockups were delivered for selection (A: light double chevrons, B: layered ribbon, C: pill arrow); unchanged numbers and labels control the comparison. A is recommended for executive briefs. Mockup reviewed as an image; no variant has been applied to the editable deck and no variant-specific PowerPoint test or rollout has occurred. Owner approved A and B as context-dependent candidates, not a global default or an instruction to revise this deck. To control cost and review time, show a compact comparison only for key visuals or requested design changes where the choice changes the message; prefer existing diagram previews and show only the affected region when sufficient. Do not render or generate alternates for routine pages. Keep the agreed content outline and existing production/selection approvals.
- **Hermes one-slide production acceptance passed on F1:** User explicitly approved the synthetic meeting-prep brief, McKinsey Strategy and Executive Brief. Hermes generated a structured native PPTX in an isolated directory, then exported a PowerPoint preview. Aro independently verified all approved strings, `1/1`, 12 text objects, native vector geometry and zero flattened image slides, reopened and visually checked it in Windows PowerPoint, and delivered the matching private Drive file. No live checkout, plugin or production target changed. Malgun Gothic was used for this test. The terminal completed once without duplicate submission. Main and Picker runtime remain unchanged.
- **Avoid repeating the test's failures:** For Windows batch handoffs use a short, single-argument message and an isolated UTF-8 request file with forward-slash paths, rather than feeding long space-separated text or unescaped Windows path literals. In the structured McKinsey export, an empty optional `source-slot` caused the exporter to find no native shape; retaining the native text carrier with a zero-width glyph preserved the slot without adding visible text. Keep the preview and reopen to verify it did not create visible punctuation. One-shot quiet mode is final-only, so report observable milestones (approved spec, SVG, PPTX, native render) on long runs rather than issuing a duplicate request.
- **Hermes first fresh-request check passed:** On Windows, a single non-sensitive one-shot named the agreed sources, recommended a three-step flow versus timeline/checklist, and said to confirm contents and visual choices before exporting. Its answer covered editable PowerPoint output, fonts, overlap/contrast, mobile-sized review, and current/total footer. The first command was rejected by the Windows launcher on argument parsing; a bounded single-token test worked, and quiet mode emitted only the final answer. No personal or company artifact was supplied, no PPTX was produced, and no account, provider, tool permission, or deployment changed. Next: compare actual outputs in separate files after approving the specific test design, and record reusable fixes here.
- **Private comparison completed:** An approved design-only comparison changed two slides in a copy. Original and the other slide parts were preserved, with unchanged wording. Actual PowerPoint on Windows reopened the ten-slide copy, exported both changed slides, and revealed a contrast and footer-overlap issue that was corrected and visually rechecked. The private PowerPoint and preview were delivered to the owner; no company assets or private links were added here.
- **Next / unverified:** Use the already-approved multi-slide synthetic source and its original template/preset and current storyline approval records in an isolated checkout. The Cloud checkout, review branch and shared task files did not contain that complete project. The independently documented mobile two-slide test remains with its separate trial. Replay `svg_progress.py` and `--check` in the existing workflow, then export through guarded `svg_to_pptx.py`. Reopen that exact output in F1 PowerPoint and verify one editable count per slide, distinct title/footer positions, dark-slide contrast and both fixed and exact-replica cases with no added or duplicate footer. This Cloud task had no verified F1 PowerPoint connection. The fixed/replica exclusion is stated in the authoring workflow; the independent route outputs have not been exercised here. Private-comparison feedback, fresh Hermes uptake and handset review are also open.

---

Updated checkpoint: 2026-08-30 22:30 KST

## NEWEST CHECKPOINT — SLIDE DESIGN SYSTEM V3 / RECOGNIZED-SOURCE QUALITY GATE

The real 20-slide Samsung future-strategy test exposed a host-flow bypass plus weak visual heuristics. New Slide Design V3 formalizes one-slide/one-assertion hierarchy, 28/34/40px typography, 1.35–1.50x body line spacing, 28–36px horizontal card padding, 1–3 primary regions, meaningful 35–60% visuals, asymmetric 60:40/65:35 composition, and long-deck rhythm rules.

A new `design_quality_gate.py` is wired into `verify_deck.py` to catch cramped multiline text, 6+ card walls, tiny/decorative imagery, dense center islands, and repeated dense layout signatures. External design references are authority-filtered: official Microsoft/Duarte/Presentation Zen first; GitHub references normally require >=1,000 stars, active maintenance, and presentation relevance.

Picker handoff values `NEXT_STATE=WAIT_STORYLINE_PREVIEW` / `GENERATION_ALLOWED=false` are now explicitly treated as generation blockers by the main workflow. The Apps SDK feature branch separately fixes the stale final Picker message that previously said to continue PPT production immediately.

Durable handoff: `docs/session-handoff/20260830_SLIDE_DESIGN_SYSTEM_V3.md`

Detailed history: `docs/ai-history/2026-08-30-slide-design-system-v3.md`

Implementation commit: `c23328ebe065edc2854148c72f2b2e5d09759cb1`

GitHub Actions were not used.

---

Updated checkpoint: 2026-08-30 22:14 KST

## NEWEST CHECKPOINT ? USER-EDITABLE STORYLINE + LAYOUT READABILITY V2

New FriendY PPT flow is now fail-closed at the slide-by-slide content preview: template + preset ? research ? full per-slide preview (title/core message/content points/visual/layout) ? user edits ? explicit approval ? generation. `storyline_approval.json` stores the approved snapshot/hash; new-deck init and gate-v3 export block without it, and `validate_spec.py` detects drift from the approved plan.

Typography/readability V2 raises standard recommendations to `text=28px`, `balanced=34px`, `presentation=40px`; card padding, line-height, content occupancy, and meaningful visual sizing are now explicit execution contracts. User-requested 20/30+ slide decks are supported when real content/evidence supports the count; filler is forbidden.

Durable handoff: `docs/session-handoff/20260830_STORYLINE_LAYOUT_READABILITY_V2.md`

Detailed history: `docs/ai-history/2026-08-30-storyline-layout-readability-v2.md`

Implementation commit: `fabf6b60afe99de9114ab8eecb718a4bdfe01438`

---

Updated checkpoint: 2026-08-30 21:22 KST

## NEWEST CHECKPOINT - PPT TYPOGRAPHY READABILITY MODERNIZED

Generated PPT text was judged too small overall. Generic PPT body baselines are now `text=28px`, `balanced=34px`, `presentation=40px`; standard non-mirror PPT body text has a 24px hard floor. Production presets now seed `delivery_purpose` + `body_px` + `modern_readable`, and overflow must be handled by copy reduction, page redistribution, or geometry reflow before shrinking type.

Static/runtime-config smoke passed, including a future-strategy preset test that rendered Executive Brief as `presentation | body 36px`. Mirror/source-faithful typography contracts remain explicit exceptions. The next real generated PPT is the visual acceptance; do not revert globally to 20/24/32px to solve a local overflow.

Durable handoff: `docs/session-handoff/20260830_PPT_TYPOGRAPHY_READABILITY.md`

Durable history: `docs/ai-history/2026-08-30-ppt-typography-readability-modernization.md`

GitHub Actions were not used.

---
Updated checkpoint: 2026-08-30 KST

## CROSS-BRANCH PICKER RUNTIME POINTER — READ BEFORE PICKER MODIFICATION

The current `main` workflow/catalog authority and the draft Apps SDK Picker runtime are intentionally split. Before any Picker startup/Tunnel/MCP/launcher modification, read `docs/session-handoff/20260830_PICKER_FEATURE_RUNTIME_POINTER.md` and the referenced feature-branch operational baseline at verified HEAD `2efa7c6338137ed0c788e6abe803e3ca1a6bb167`.

Do not repeat already-closed CSP/template/port/tunnel/startup-order/default-buffer diagnosis without fresh evidence. User-approved runtime remains two foreground CMD windows (Picker 3000 + Tunnel 8080) kept running/minimized during use. PR #6 remains Draft pending full PPT E2E acceptance.

---

## NEWEST CHECKPOINT - STANDARD PPT WORKFLOW LOCKED

User-approved canonical order is now: `request -> template picker -> explicit template id -> production preset picker -> explicit preset id -> lock template+preset -> latest evidence/research -> slide-by-slide storyline proposal -> explicit storyline approval -> production -> QA -> PPTX`. This order applies across ChatGPT/GPTS, FAH/Codex handoffs, and Developer-MCP fallback.

The fallback UI may change (App Block/GenUI vs Desktop Commander HTML), but the stage order must not. New selection records use gate v3 and require a production preset while gate v1/v2 remains readable for legacy/resume compatibility. GitHub Actions remain unused.

Durable history: `docs/ai-history/2026-08-30-standard-ppt-workflow.md`.

---

Updated checkpoint: 2026-08-30 KST

## NEWEST CHECKPOINT — DEVELOPER MCP FORBIDDEN FALLBACK

Direct `Slide Master Template Picker` invocation returned `FORBIDDEN: This conversation does not support developer MCPs`. This exact error is now classified as a ChatGPT host/product-surface limitation; do not restart CSP/image/Tunnel debugging for the same error without new lower-layer evidence.

Canonical flow is now conditional: supported host → Apps SDK picker; unsupported developer-MCP host + Desktop Commander available → `ops/windows/Open_SlideMasterPicker_Fallback.bat <purpose>` → self-contained GitHub-backed HTML picker → explicit selected id → picker evidence (`developer_mcp_forbidden`) → generation.

Recommendation-governance V2 is separated from the draft MCP app in this mainline change so MCP and HTML fallback share the same ranking logic. Current catalog: 21 selectable templates. Audits pass for strategy roadmap, future tech, and service improvement use cases. GitHub Actions were not used.

Durable history: `docs/ai-history/2026-08-30-developer-mcp-forbidden-fallback.md`

---

Updated checkpoint: 2026-08-27 KST

## NEWEST CHECKPOINT — COMPANY TEMPLATE LIFECYCLE VALIDATED

Company/user PPT/POTX/PDF/image/photo onboarding is now governed as `CANDIDATE → preview approval → ACTIVE`. Normal picker/recommendation inventory includes ACTIVE templates only; legacy entries without status remain ACTIVE for backward compatibility. Confidential company source files stay out of the public repository.

Validation: metadata passthrough PASS, ACTIVE/CANDIDATE filtering PASS, current catalog 11 total / 11 selectable / 0 inactive / shortlist 10, GitHub Actions not used.

Durable history: `docs/ai-history/2026-08-27-company-template-lifecycle.md`

---

Updated checkpoint: 2026-08-27 KST

## NEWEST CHECKPOINT — GPTS APP BLOCK PICKER FAIL-CLOSED

A real GPTS PPT request exposed a regression: it returned a prose template list instead of the approved interactive picker.

Current canonical rule: **App Block / GenUI first when available; never prose-first.**

Required flow:
`PPT request → artifact preparation if required → FAH → latest GitHub catalog → App Block/GenUI picker → real detail previews → user final selection → picker evidence → template_selection.json → generation/QA/PPTX`

Machine hardening:
- new `picker_surface_gate.py` records visible picker-surface evidence;
- recommendation flows require `record_template_choice_v2.py --picker-evidence`;
- direct user-specified templates use `--direct-template`;
- gate v1 remains valid for legacy/resume compatibility;
- non-primary picker surfaces require a fallback reason;
- FAH execution contract remains v1.0 / unchanged;
- GitHub Actions were not used.

Durable history: `docs/ai-history/2026-08-27-gpts-app-block-picker-fail-closed.md`

---

Updated checkpoint: 2026-08-25 17:13 KST

## NEWEST CHECKPOINT — INLINE INTERACTIVE HTML GALLERY CANONICAL

FriendY supplied the previously working `preview(1).html` and confirmed that this interaction model is the exact desired normal PPT template-selection experience.

The canonical ChatGPT selection surface is now:

**self-contained interactive HTML artifact rendered inside the current conversation**

Required user-visible flow:

`PPT request → artifact_handoff preparation if host-required → FAH WAIT_USER_ACTION → latest GitHub catalog → inline HTML gallery → card click → up to 6 real detail examples → 이 템플릿 선택 → selected id shown → user returns id in chat → template_selection.json → generation/QA/PPTX`

Durable rules:

- `artifact_handoff` is preparation only and never generation permission.
- `.claude/skills/ppt-master/scripts/template_gallery_inline_html.py` is the canonical primary picker for ChatGPT.
- Production gallery builds use `--source github`; every new PPT request refreshes from current `FriendY0421/slide-master` `main`.
- Deck/Layout discovery remains index-driven through `template_catalog.py`; no current ids/counts are hard-coded.
- New, updated, or removed registered templates automatically change the next generated gallery.
- The self-contained HTML embeds real registered SVG previews and package-local assets as data URIs; no localhost server is required.
- Recommended templates are shown separately but never auto-selected.
- The complete current registered library remains accessible.
- Large libraries use search + Deck/Layout filters + pagination; default is 12 cards/page.
- Card click opens an in-page dialog with up to 6 real registered examples from the exact workspace.
- The final UI action is `이 템플릿 선택`; the selected name/id is shown and returned to chat by the user.
- Only after that id returns may `record_template_choice_v2.py --confirmed` create evidence and `new_deck_init.py` proceed.
- External/local browser HTML (`template_gallery_unified.py`) is auxiliary last fallback only.
- Conversation-native static/visual two-stage display is secondary fallback only when the inline HTML artifact cannot render interactively.
- Markdown `<img>` lists and static PNGs are invalid substitutes for the approved gallery.

Durable history: `docs/ai-history/2026-08-25-inline-interactive-html-gallery-authority.md`

---

## PREVIOUS CHECKPOINT — INTERNAL CARD GALLERY PRIMARY

- ChatGPT internal card-style template gallery is the **primary and canonical** selection surface.
- External/local HTML/GUI gallery is **auxiliary fallback only** and must not become the normal first-choice path merely because it has richer click controls.
- Use HTML only when internal gallery rendering is unavailable/unreliable or a recovery case specifically requires it.
- Template Selection V2 E2E validation remains valid: unified Deck+Layout discovery, 10-candidate Stage 1, up to 6 detail previews, final confirmation, and downstream fail-closed gates are unchanged.
- Future template growth remains index-driven.

Durable history: `docs/ai-history/2026-08-25-internal-card-gallery-primary.md`

---

## PREVIOUS CHECKPOINT — TEMPLATE SELECTION V2 E2E VALIDATED

The scalable Template Selection V2 path has now been **executed end to end on HOME-PC**, not merely documented.

- local clone was clean and safely fast-forwarded to current `origin/main`;
- Python syntax checks passed for all new V2 runtime scripts;
- live unified catalog detected 11 currently registered templates from Deck + Layout indexes;
- Stage 1 generated exactly 10 candidates and every candidate had a real registered preview;
- Layout templates were verified as first-class selectable candidates;
- Stage-1-only selection could not create evidence without `--confirmed`;
- confirmed `layout:ai_ops` selection recorded the correct namespaced key and workspace;
- `new_deck_init.py` consumed that V2 selection record successfully;
- `template_gate.py validate` passed on the resulting project;
- unified HTML mode reported 11 registered / 10 shortlisted and started successfully;
- HTTP checks returned `200` for the gallery page, a Deck preview, and a Layout preview;
- the accepted FAH execution contract remains unchanged at runtime @45 / SHA `d8c24c26460cded0fe947df75b2e278488fd7641`;
- no GitHub Actions were used.

Durable history: `docs/ai-history/2026-08-25-template-selection-v2-e2e-validated.md`

Expected production flow remains:

`PPT request → FAH gate → index-driven Deck+Layout catalog → 10 real Stage-1 previews when available → tentative choice → up to 6 real detail previews → final confirmation → selection evidence → new_deck_init → template gate → generation/QA/PPTX`

---

## PREVIOUS CHECKPOINT — TEMPLATE SELECTION V2 SCALABLE

The prior chat-first/visual-render corrections identified the right UX goal but still left structural gaps: the picker remained Deck-only, `up to 10 recommendations` was confused with actually showing 10 candidates, a static PNG was incorrectly used as a substitute for clickable selection UI, selected-template detail review was not enforced, and Korean raster previews could break when the rendering host lacked Korean fonts.

V2 is now the canonical FriendY new-PPT template-selection architecture.

### Scalable catalog

- `.claude/skills/ppt-master/scripts/template_catalog.py` merges registered Deck and Layout indexes.
- Deck source: `.claude/skills/ppt-master/templates/decks/decks_index.json`
- Layout source: `.claude/skills/ppt-master/templates/layouts/layouts_index.json`
- No current template ids/counts are hard-coded into discovery logic.
- New Deck/Layout registrations automatically become discoverable through their normal index.
- Collision-safe keys use `deck:<id>` / `layout:<id>`.
- At this checkpoint the repository happened to contain 4 Decks + 7 Layouts = 11 registered selectable templates, but that count was informational only and is not encoded into V2 behavior.

### ChatGPT two-stage flow

1. `template_gallery_chat_manifest_v2.py` builds the live context-ranked catalog.
2. When 10+ registered templates exist, Stage 1 must visibly show 10 real registered candidates. Free Design is separate.
3. The Stage-1 choice is tentative only.
4. Stage 2 must show up to 6 real examples from the tentative template workspace.
5. Only after the user sees those examples and explicitly confirms may `record_template_choice_v2.py --confirmed` write selection evidence.
6. Then `new_deck_init.py`, `template_gate.py`, and guarded `svg_to_pptx.py` continue the normal fail-closed pipeline.

This previous conversational two-stage flow is now the **secondary fallback** when the canonical inline interactive HTML artifact cannot render.

### Clickable UI

- `.claude/skills/ppt-master/scripts/template_gallery_unified.py` remains the external/local browser picker for recovery/fallback.
- It uses the same unified Deck+Layout catalog, exposes the registered library, opens up to 6 real detail examples, and records final confirmation.
- A static image must never be described or treated as clickable UI.
- Legacy Deck-only HTML/chat V1 paths remain rollback/compatibility paths only and are not FriendY new-PPT execution authority.

### Korean preview safety

- Broken Korean glyphs are an invalid preview.
- Browser mode uses a Korean fallback font stack.
- For headless rasterization, Korean sample text may be used only when Korean font support is positively verified.
- Otherwise, use safe English sample tokens inside the actual template preview and keep Korean template names/explanations outside the image.

### Control-plane status

- `PPT_REQUEST_GUARD.md` and `workflows/template-selection.md` now point to the current selection authority.
- `AI_CONTEXT.md` records the current authority.
- The accepted `.fah/execution-contract.json` remains intentionally unchanged: v1.0 / blob SHA `d8c24c26460cded0fe947df75b2e278488fd7641` / FAH runtime @45 `CONTRACT_CURRENT`.
- GitHub Actions were not used.

Durable history: `docs/ai-history/2026-08-25-template-selection-v2-scalable.md`

---

## PREVIOUS CHECKPOINT — CHAT TEMPLATE VISUAL RENDER FAIL-CLOSED

The previous chat-first correction was directionally correct but still incomplete: a host could satisfy the policy in prose by listing template names/numbers without actually rendering the registered template visuals. That reproduced the user's original inconsistency.

The durable rule remains active:

- on ChatGPT and any conversational host capable of visual rendering, the template-selection prompt is **not considered displayed** unless actual registered previews are rendered for selectable templates presented to the user;
- template names/numbers alone are an explicit failure;
- prose descriptions alone are an explicit failure;
- asking for a choice before real previews appear is an explicit failure;
- approximated/recreated thumbnails are forbidden;
- selection evidence and downstream fail-closed guards remain mandatory.

This checkpoint is extended/superseded by the current inline interactive HTML authority where it conflicts.

---

## PREVIOUS CHECKPOINT — CHAT-INLINE TEMPLATE GALLERY HARDENED

A new PPT request correctly reached the FAH `TEMPLATE_SELECTION` gate but did not show the chooser inside ChatGPT. Investigation confirmed that FAH runtime @45 and the execution contract were healthy. The defect was the host-specific selection surface.

The durable intent remains active: ChatGPT uses the conversation as the first selection surface. The current implementation of that intent is the self-contained inline interactive HTML artifact.

---

## Current authority

- project: `SLIDE_MASTER`
- repository: `FriendY0421/slide-master`
- management type: `GITHUB_CONTEXT`
- capabilities: `GITHUB_MONITOR, DURABLE_AUTHORITY, EXECUTION_CONTRACT`
- execution contract: `.fah/execution-contract.json` v1.0
- contract blob SHA: `d8c24c26460cded0fe947df75b2e278488fd7641`
- FAH central runtime: `@45`
- deployment capability for Slide Master: none
- auto deploy: `N`
- canonical template catalog: `template_catalog.py`
- canonical ChatGPT interactive picker: `template_gallery_inline_html.py`
- canonical final recorder: `record_template_choice_v2.py`
- secondary conversational fallback: `template_gallery_chat_manifest_v2.py`
- auxiliary external/local browser fallback: `template_gallery_unified.py`

## GitHub Actions policy

GitHub Actions are default-off to conserve usage. They may be used only when the current user explicitly requests emergency deployment or explicitly requests GitHub Actions.

Implementation commit: `b0234dd281dd733a5bdbc05a3106e4ddf74df4eb`
