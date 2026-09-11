#!/usr/bin/env bash
# Usage: curl -fsSL https://raw.githubusercontent.com/kymco2000/antigravity-skills/main/install.sh | bash

set -e

echo "=================================================="
echo "   🚀 AntiGravity 全套技能包 (Skills) 一鍵安裝器   "
echo "=================================================="

TARGET_DIR="$HOME/.gemini/config/skills"
mkdir -p "$TARGET_DIR"

TEMP_DIR=$(mktemp -d)
ZIP_FILE="$TEMP_DIR/skills.zip"

echo "[1/2] 正在下載最新技能包..."
curl -fsSL "https://github.com/kymco2000/antigravity-skills/archive/refs/heads/main.zip" -o "$ZIP_FILE"

echo "[2/2] 正在解壓縮並安裝技能..."
unzip -q -o "$ZIP_FILE" -d "$TEMP_DIR"
cp -rf "$TEMP_DIR/antigravity-skills-main/skills/"* "$TARGET_DIR/"

rm -rf "$TEMP_DIR"

INSTALLED_COUNT=$(ls -d "$TARGET_DIR"/*/ 2>/dev/null | wc -l)
echo "=================================================="
echo "  🎉 安裝成功！共已安裝 $INSTALLED_COUNT 個技能模組。"
echo "  ✨ 請重新啟動 AntiGravity 即可生效！"
echo "=================================================="