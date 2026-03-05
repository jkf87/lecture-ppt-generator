# Storyboard Format Reference

## Expected Input Format

The storyboard markdown follows this structure:

```markdown
# 스토리보드 + 대본: [과목명] - [강의 제목]

> **과목**: [과목명] ([주차])
> **강의 제목**: [제목]
> **총 슬라이드**: [N]장
> **예상 강의 시간**: 약 [M]분

---

## 슬라이드 N | 섹션: [섹션명]

| 항목 | 내용 |
|------|------|
| **슬라이드 제목** | [제목] |
| **슬라이드 유형** | [표지/목차/개념설명/다이어그램/표/포인트요약 등] |
| **레이아웃 지시** | [레이아웃 설명] |
| **텍스트 콘텐츠** | [콘텐츠 상세] |
| **시각 요소 지시** | [아이콘/이미지/스타일 지시] |
| **애니메이션/빌드 노트** | [빌드 순서] |
| **강사 대본** | [발표 스크립트] |
| **영상 편집 노트** | [편집 지시] |
```

## Parsing Guide

### Key fields to extract per slide:
1. **슬라이드 제목**: Main heading for the slide
2. **슬라이드 유형**: Determines HTML template pattern
3. **텍스트 콘텐츠**: All text content including card titles, descriptions, labels
4. **시각 요소 지시**: Which icons to use, layout hints
5. **강사 대본**: Goes into PowerPoint speaker notes

### Slide type → HTML pattern mapping:

| 슬라이드 유형 | HTML Pattern | Notes |
|-------------|-------------|-------|
| 표지 | Title slide | No nav bar, decorative image |
| 목차/학습목표 | Two-panel | Dark bg, white cards |
| 개념 설명 | Concept cards | Nav + section + cards |
| 다이어그램 (타임라인) | Timeline | Horizontal steps + arrows |
| 다이어그램 (프로세스) | Process flow | Flow with grid |
| 포인트 요약 (카드형) | Card summary | Light + dark cards |
| 표 | Table placeholder | PptxGenJS table in build script |
| 포인트 요약 (오버레이) | Overlay point | Centered emphasis card |

### Section mapping for nav bar:
- Extract section name from `## 슬라이드 N | 섹션: [섹션명]`
- Nav bar shows: left = section-specific label, right = course name

## Output Structure

```
workspace/
├── slides/
│   ├── slide01.html  (title)
│   ├── slide02.html  (learning guide)
│   └── slideNN.html  (content slides)
├── icons/
│   └── *.png         (generated icons)
├── build-pptx.js     (conversion + tables + speaker notes)
└── output.pptx       (final file)
```
