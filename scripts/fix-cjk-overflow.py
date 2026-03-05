#!/usr/bin/env python3
"""Fix CJK text overflow in PPTX by widening text boxes containing Korean/CJK text.

Root cause: html2pptx measures text widths using Chrome/Playwright, but PowerPoint
renders Korean glyphs ~13-20% wider. This script widens CJK text boxes by 20% and
ensures normAutofit is set as a safety net.

Usage: python3 fix-cjk-overflow.py <source.pptx> <output.pptx>
"""
import zipfile
import os
import re
import sys
from lxml import etree

NS_A = 'http://schemas.openxmlformats.org/drawingml/2006/main'
NS_P = 'http://schemas.openxmlformats.org/presentationml/2006/main'

# Slide dimensions in EMU (16:9 standard)
SLIDE_W = 9144000  # 10.0"
SLIDE_H = 5143500  # 5.625"

# CJK width expansion factor (13% overflow + 5% safety margin)
CJK_WIDTH_FACTOR = 1.20
CJK_HEIGHT_FACTOR = 1.15

# Regex to detect CJK characters (Korean Hangul + common CJK)
CJK_PATTERN = re.compile(r'[\u3000-\u9FFF\uAC00-\uD7AF\uF900-\uFAFF]')


def has_cjk_text(shape_el):
    """Check if a shape element contains CJK text."""
    for t_el in shape_el.iter(f'{{{NS_A}}}t'):
        if t_el.text and CJK_PATTERN.search(t_el.text):
            return True
    return False


def get_text_content(shape_el):
    """Extract all text from a shape."""
    texts = []
    for t_el in shape_el.iter(f'{{{NS_A}}}t'):
        if t_el.text:
            texts.append(t_el.text)
    return ' '.join(texts)


def get_alignment(shape_el):
    """Detect text alignment (left/center/right) from paragraph properties."""
    for pPr in shape_el.iter(f'{{{NS_A}}}pPr'):
        algn = pPr.get('algn', '')
        if algn == 'ctr':
            return 'center'
        elif algn == 'r':
            return 'right'
    return 'left'


def fix_slide_xml(xml_bytes):
    """Parse slide XML and widen text boxes containing CJK text."""
    tree = etree.fromstring(xml_bytes)
    modified = 0

    for sp in tree.iter(f'{{{NS_P}}}sp'):
        if not has_cjk_text(sp):
            continue

        spPr = sp.find(f'{{{NS_P}}}spPr')
        if spPr is None:
            continue
        xfrm = spPr.find(f'{{{NS_A}}}xfrm')
        if xfrm is None:
            continue

        off = xfrm.find(f'{{{NS_A}}}off')
        ext = xfrm.find(f'{{{NS_A}}}ext')
        if off is None or ext is None:
            continue

        x = int(off.get('x', '0'))
        y = int(off.get('y', '0'))
        cx = int(ext.get('cx', '0'))
        cy = int(ext.get('cy', '0'))

        if cx == 0:
            continue

        text = get_text_content(sp)
        align = get_alignment(sp)

        new_cx = int(cx * CJK_WIDTH_FACTOR)
        width_increase = new_cx - cx
        new_cy = int(cy * CJK_HEIGHT_FACTOR)

        if align == 'center':
            new_x = x - width_increase // 2
        elif align == 'right':
            new_x = x - width_increase
        else:
            new_x = x

        new_y = y

        if new_x < 0:
            new_x = 0
        if new_x + new_cx > SLIDE_W:
            new_x = max(0, SLIDE_W - new_cx)
            if new_x + new_cx > SLIDE_W:
                new_cx = SLIDE_W - new_x

        if new_y + new_cy > SLIDE_H:
            new_cy = SLIDE_H - new_y

        off.set('x', str(new_x))
        off.set('y', str(new_y))
        ext.set('cx', str(new_cx))
        ext.set('cy', str(new_cy))

        txBody = sp.find(f'{{{NS_P}}}txBody')
        if txBody is not None:
            bodyPr = txBody.find(f'{{{NS_A}}}bodyPr')
            if bodyPr is not None:
                existing_norm = bodyPr.find(f'{{{NS_A}}}normAutofit')
                existing_sp = bodyPr.find(f'{{{NS_A}}}spAutoFit')
                existing_no = bodyPr.find(f'{{{NS_A}}}noAutofit')
                if existing_no is not None:
                    bodyPr.remove(existing_no)
                if existing_norm is None and existing_sp is None:
                    etree.SubElement(bodyPr, f'{{{NS_A}}}normAutofit')

        modified += 1
        print(f"    Widened: '{text[:30]}...' ({cx}->{new_cx} EMU, {align})")

    return etree.tostring(tree, xml_declaration=True, encoding='UTF-8', standalone=True), modified


def main():
    if len(sys.argv) < 3:
        print("Usage: python3 fix-cjk-overflow.py <source.pptx> <output.pptx>")
        sys.exit(1)

    src = sys.argv[1]
    dst = sys.argv[2]

    print(f"Source: {src}")
    print(f"Output: {dst}")
    print(f"CJK width factor: {CJK_WIDTH_FACTOR}x")
    print(f"CJK height factor: {CJK_HEIGHT_FACTOR}x")
    print()

    total_modified = 0

    with zipfile.ZipFile(src, 'r') as zin:
        with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                data = zin.read(item.filename)

                if (item.filename.startswith('ppt/slides/slide') and
                    item.filename.endswith('.xml')):
                    print(f"  Processing: {item.filename}")
                    try:
                        new_data, count = fix_slide_xml(data)
                        zout.writestr(item, new_data)
                        total_modified += count
                    except Exception as e:
                        print(f"    Error: {e}")
                        zout.writestr(item, data)
                elif (item.filename.startswith('ppt/notesSlides/') and
                      item.filename.endswith('.xml')):
                    try:
                        tree = etree.fromstring(data)
                        for bodyPr in tree.iter(f'{{{NS_A}}}bodyPr'):
                            existing = bodyPr.find(f'{{{NS_A}}}normAutofit')
                            existing_sp = bodyPr.find(f'{{{NS_A}}}spAutoFit')
                            if existing is None and existing_sp is None:
                                existing_no = bodyPr.find(f'{{{NS_A}}}noAutofit')
                                if existing_no is not None:
                                    bodyPr.remove(existing_no)
                                etree.SubElement(bodyPr, f'{{{NS_A}}}normAutofit')
                        new_data = etree.tostring(tree, xml_declaration=True, encoding='UTF-8', standalone=True)
                        zout.writestr(item, new_data)
                    except Exception as e:
                        zout.writestr(item, data)
                else:
                    zout.writestr(item, data)

    print(f"\nDone! Widened {total_modified} CJK text shapes.")
    print(f"Output: {dst}")
    print(f"Size: {os.path.getsize(dst)} bytes")


if __name__ == '__main__':
    main()
