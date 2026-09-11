---
name: yaml-image-deck
description: YAML 設計系統驅動的一致性全圖簡報，可批次鎖風格。說「yaml-image-deck」「YAML 全圖簡報」「一致性簡報」時載入。
---

# yaml-image-deck 技能指引 (YAML 一致性全圖簡報)

## 核心任務
使用一個 YAML 設定檔來定義整個簡報的「設計系統」與「單頁內容」。透過批次處理生圖 Prompt，將視覺風格鎖定在同一美學調性中（例如：扁平插畫風、賽博朋克風、水彩手繪風），生成一組視覺高度一致的全圖簡報。

## 設計系統設定範例 (YAML)
```yaml
design_system:
  theme_style: "minimalist flat vector illustration, pastel color palette"
  colors:
    primary: "#4A90E2"
    background: "#F4F7F6"
  aspect_ratio: "16:9"
  negative_prompt: "realistic, 3d render, photo, text, low quality"

slides:
  - id: slide_1
    concept: "種子發芽"
    overlay_text: "生命起點"
  - id: slide_2
    concept: "樹木成長"
    overlay_text: "茁壯與突破"
```

## 風格鎖定與批次生成工作流
1. **讀取設計規範**：讀取 `design_system` 中定義的視覺描述、配色與負面提示詞。
2. **建構組合型 Prompt**：
   - 針對每一頁投影片，將 `concept` 與 `theme_style` 結合成完整的 Prompt。
   - 格式：`[concept], [theme_style], aspect ratio [16:9], clean background, ready for overlay text...`
3. **批次生圖與匯出**：
   - 批次呼叫生圖工具生成對應的投影片背景圖。
   - 透過簡報生成引擎（如 `soil-html-deck` 或 Python pptx）將文字渲染在設定的位置，產出一套視覺風格和排版極具整體感的全圖投影片。
