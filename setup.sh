#!/bin/bash
# lecture-ppt-generator 설치 스크립트
# Usage: bash setup.sh

set -e
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

echo "=== lecture-ppt-generator 의존성 설치 ==="
echo ""

# 1. Node.js 확인
if ! command -v node &>/dev/null; then
  echo "❌ Node.js가 설치되어 있지 않습니다."
  echo "   https://nodejs.org/ 에서 설치해주세요."
  exit 1
fi
echo "✅ Node.js $(node -v)"

# 2. Python3 확인
if ! command -v python3 &>/dev/null; then
  echo "❌ Python3가 설치되어 있지 않습니다."
  exit 1
fi
echo "✅ Python3 $(python3 --version)"

# 3. npm 패키지 설치
echo ""
echo "📦 npm 패키지 설치 중..."
cd "$SCRIPT_DIR"
npm install --production
echo "✅ npm 패키지 설치 완료"

# 4. Playwright 브라우저 설치
echo ""
echo "🌐 Playwright Chromium 설치 중..."
npx playwright install chromium
echo "✅ Playwright Chromium 설치 완료"

# 5. Python 패키지 설치
echo ""
echo "🐍 Python 패키지 설치 중..."
pip3 install -r "$SCRIPT_DIR/requirements.txt"
echo "✅ Python 패키지 설치 완료"

# 6. 설치 확인
echo ""
echo "=== 설치 확인 ==="
node -e "require('pptxgenjs'); console.log('✅ pptxgenjs')"
node -e "require('playwright'); console.log('✅ playwright')"
node -e "require('sharp'); console.log('✅ sharp')"
python3 -c "import lxml; print('✅ lxml')"

echo ""
echo "=== 설치 완료! ==="
echo ""
echo "사용법:"
echo "  1. 아이콘 생성:  node scripts/generate-icons.js <workspace>/icons"
echo "  2. HTML 슬라이드 작성 (slides/ 폴더에)"
echo "  3. build-pptx.js 작성 후 실행:  NODE_PATH=$SCRIPT_DIR/node_modules node build-pptx.js"
echo "  4. CJK 보정:  python3 scripts/fix-cjk-overflow.py raw.pptx final.pptx"
echo "  5. 검증:  python3 scripts/thumbnail.py final.pptx thumbnails"
