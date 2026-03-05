# Light Theme Design System for Lecture PPT

## Color Palette

| Role | Color | Usage |
|------|-------|-------|
| Background (main) | `#f5f5f5` | Content slide background |
| Background (title) | `#f0f0f0` | Title/cover slide background |
| Nav bar | `#3d4550` | Dark charcoal top navigation |
| Primary text | `#333333` | Headings, titles |
| Secondary text | `#444444` | Body text |
| Tertiary text | `#555555` / `#666666` | Descriptions, captions |
| Muted text | `#888888` / `#999999` | Subtitles, hints |
| Accent | `#00BCD4` | Section titles, badges, highlights |
| Card bg | `#f0fafa` | Light teal cards |
| Card border | `#b2ebf2` | Teal card borders |
| Dark card bg | `#3d4550` | Dark accent cards |
| Table header | `#E8E8E8` | Light gray table headers |
| Table odd row | `#FFFFFF` | White |
| Table even row | `#F8F8F8` | Very light gray |
| Alert/red | `#CC3333` | Warning states (patent expiry) |
| White | `#FFFFFF` | Nav bar text, dark card text |
| Presenter text | `#bbbbbb` | Presenter area placeholder |

## Typography (web-safe only)

| Element | Font | Size | Weight | Color |
|---------|------|------|--------|-------|
| Section title | Arial | 22pt | 900 (black) | `#00BCD4` |
| Slide title | Arial | 13-16pt | bold | `#333333` |
| Body text | Arial | 10-11pt | normal | `#444444` / `#555555` |
| Card title | Arial | 11pt | bold | `#00BCD4` |
| Card description | Arial | 8-9pt | normal | `#777777` |
| Nav bar text | Arial | 9pt | normal | white |
| Badge/button text | Arial | 9pt | bold | white |
| Presenter | Arial | 9pt | normal | `#bbbbbb` |

## Layout Rules

### Slide dimensions
- Width: 720pt, Height: 405pt (16:9)
- Content padding: 0 28pt (sides)

### Navigation bar (slides 3-10)
```css
.nav {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 8pt 24pt;
  background: #3d4550;
  border-radius: 8pt;
  margin: 8pt 16pt 0 16pt;
}
```
- Left: section name, Right: course name
- White text on dark charcoal background
- Rounded corners with margin from edges

### Section header
```css
.section-header {
  display: flex;
  align-items: center;
  gap: 10pt;
  margin: 14pt 0 10pt 0;
}
```
- Icon (32pt) + teal section title (22pt, bold 900)

### Cards
```css
/* Light teal card */
.card { background: #f0fafa; border: 1pt solid #b2ebf2; border-radius: 10pt; }

/* Dark accent card */
.card-dark { background: #3d4550; border-radius: 8pt; }
```

### Presenter area
- Position: absolute, right: 20pt, bottom: 20pt
- Just text "발표자 영역" in `#bbbbbb`

## Slide Type Templates

1. **Title/Cover** (slide 1): Light gray bg, centered title with teal bar accent, decorative image
2. **Learning Guide** (slide 2): Dark charcoal bg, two white card panels side by side
3. **Concept** (slides 3, 5): Nav bar + section header + definition + 2 cards
4. **Timeline** (slide 4): Nav bar + horizontal 3-step timeline with arrows
5. **Process Flow** (slide 6): Nav bar + flow diagram with grid
6. **Card Summary** (slide 7): Nav bar + light cards + dark accent card
7. **Table** (slide 8): Nav bar + placeholder div for PptxGenJS table
8. **Overlay/Point** (slide 9): Nav bar + centered overlay card with emphasis
9. **Process Diagram** (slide 10): Nav bar + horizontal step process with arrows

## html2pptx Validation Rules

- All text MUST be inside `<p>`, `<h1>`-`<h6>`, `<ul>`, `<ol>` tags
- `<div>` elements must NOT contain unwrapped text (wrap in `<p>`)
- Background properties only on `<div>`, not on `<p>` or text elements
- Use `class="placeholder"` for areas that will hold PptxGenJS charts/tables
