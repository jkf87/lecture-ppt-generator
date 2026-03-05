# HTML Slide Patterns for html2pptx

## Common Base Structure

Every content slide (3-10) follows this base:

```html
<!DOCTYPE html><html><head><style>
html { background: #f5f5f5; }
body { width: 720pt; height: 405pt; margin: 0; padding: 0; font-family: Arial, sans-serif;
       display: flex; flex-direction: column; background: #f5f5f5; position: relative; }
.nav { display: flex; justify-content: space-between; align-items: center;
       padding: 8pt 24pt; background: #3d4550; border-radius: 8pt; margin: 8pt 16pt 0 16pt; }
.nav p { font-size: 9pt; color: white; margin: 0; }
.content-area { flex: 1; padding: 0 28pt; }
.section-header { display: flex; align-items: center; gap: 10pt; margin: 14pt 0 10pt 0; }
.section-title { font-size: 22pt; font-weight: 900; color: #00BCD4; margin: 0; }
.presenter { position: absolute; right: 20pt; bottom: 20pt; }
.presenter p { font-size: 9pt; color: #bbbbbb; margin: 0; }
</style></head><body>
<div class="nav">
  <p>섹션명</p>
  <p>과목명</p>
</div>
<div class="content-area">
  <div class="section-header">
    <img src="../icons/flask.png" style="width:32pt;height:32pt;">
    <h2 class="section-title">섹션 타이틀</h2>
  </div>
  <!-- Slide-specific content here -->
</div>
<div class="presenter"><p>발표자 영역</p></div>
</body></html>
```

## Pattern: Title Slide

```html
html { background: #f0f0f0; }
body { ... background: #f0f0f0; overflow: hidden; }
/* No nav bar. Centered layout with decorative image. */
<div class="top-bar">
  <p class="logo">대학명</p>
  <p class="course">ENGLISH COURSE NAME</p>
</div>
<div class="main">
  <p class="subtitle">과목명</p>
  <h1 class="title-text"><span class="bar">|</span> 제목</h1>
  <p class="prof"><strong>교수명</strong> 교수</p>
</div>
<img class="deco-img" src="../icons/pills-large.png">
```

## Pattern: Two-Panel (Learning Guide)

```html
html { background: #3d4550; }
body { ... background: #3d4550; }
/* Dark background with two white card panels */
<div class="content">
  <div class="panel">
    <p class="panel-title">패널 제목</p>
    <div class="item">
      <div class="num"><p>1</p></div>  <!-- Number MUST be in <p> tag -->
      <p class="item-text">항목 텍스트</p>
    </div>
  </div>
</div>
```

**CRITICAL**: Numbers inside `.num` divs must be wrapped in `<p>` tags.

## Pattern: Concept Cards

```html
<div class="cards">
  <div class="card">
    <img src="../icons/icon.png">
    <p class="card-title">카드 제목</p>
    <p class="card-desc">카드 설명</p>
  </div>
</div>
```

Card styles: `background: #f0fafa; border: 1pt solid #b2ebf2; border-radius: 10pt;`

## Pattern: Timeline / Process Flow

```html
<div class="timeline">
  <div class="step">
    <div class="step-circle"><img src="../icons/icon.png"></div>
    <p class="step-label">단계 레이블</p>
  </div>
  <div class="arrow"><img src="../icons/arrow-r.png"></div>
  <!-- More steps... -->
</div>
```

## Pattern: Table Placeholder

```html
<div id="table-id" class="placeholder"
     style="width: 430pt; height: 200pt; background: #e8e8e8; border-radius: 6pt;">
</div>
```

Tables are rendered via PptxGenJS in build-pptx.js, not in HTML.

## Pattern: Overlay / Point Card

```html
<div class="overlay">
  <div class="overlay-text">
    <div class="point-badge-wrap"><p class="point-badge">Point</p></div>
    <p class="overlay-desc">설명 텍스트 <strong>강조</strong></p>
  </div>
  <img class="overlay-icon" src="../icons/shield.png">
</div>
```

Badge wrap: `display: inline-block; background: #00BCD4; border-radius: 6pt; padding: 4pt 14pt;`
Badge text: `font-size: 10pt; font-weight: bold; color: white; margin: 0;`
Overlay: `background: rgba(255,255,255,0.95); border: 2pt solid #00BCD4; border-radius: 12pt;`

**CRITICAL**: Badge background MUST be on a `<div>` wrapper, not directly on `<p>`.

## Pattern: Dark Accent Card (within content)

```html
<div class="card-dark">
  <p class="card-dark-title">제목</p>
  <p class="card-dark-desc">설명</p>
  <p class="card-dark-accent">» 강조 텍스트</p>
</div>
```

## Pattern: Badge / Button

```html
<div class="btn"><p>버튼 텍스트</p></div>
<!-- or -->
<div class="flow-badge"><p>배지 텍스트</p></div>
```

Background: `#00BCD4`, text: white, rounded corners.

## Pattern: Comparison (Two-Column)

```html
<div class="compare">
  <div class="col">
    <div class="col-header col-header-a"><p>항목 A</p></div>
    <div class="col-body">
      <div class="col-item"><p class="bullet">▸</p><p class="col-text">내용</p></div>
    </div>
  </div>
  <div class="col">
    <div class="col-header col-header-b"><p>항목 B</p></div>
    <div class="col-body">
      <div class="col-item"><p class="bullet">▸</p><p class="col-text">내용</p></div>
    </div>
  </div>
</div>
```

Header A: `background: #00BCD4;` Header B: `background: #3d4550;`

## Validation Gotchas

1. **No bare text in divs**: `<div class="num">1</div>` → `<div class="num"><p>1</p></div>`
2. **No background/border on text elements**: Move `background`, `border` from `<p>` to a wrapper `<div>`
3. **Use `<p>` for all visible text**: Even short labels need wrapping
4. **Icons as `<img>` with inline size**: `<img src="..." style="width:32pt;height:32pt;">`
5. **No margin on `<span>`**: Inline `<span>` elements must not have `margin-left`/`margin-right`. Use padding or move spacing into surrounding text.
6. **No bullet symbols in `<p>`**: Don't use `• `, `- `, `* ` in `<p>` text. Use `<ul><li>` instead.
7. **No `border-bottom` on `<p>`**: Panel title underlines must use a separate `<div>` border or omit the border.
8. **Badge/button backgrounds**: Always wrap colored badge `<p>` in a `<div>` that carries the `background` and `border-radius`.
