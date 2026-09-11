---
name: soil-html-deck
description: YAML 驅動的 SOIL 互動 HTML 單檔網頁簡報。說「soil-html-deck」「SOIL 互動簡報」「HTML 簡報」時載入。
---

# soil-html-deck 技能指引 (YAML 驅動 HTML 簡報)

## 核心任務
將教學大綱與互動邏輯寫在 YAML 檔中，並透過此技能自動編譯或生成一個**單一 HTML 檔案的網頁簡報**。該網頁簡報需內建豐富的轉場動畫、響應式佈局以及即時的互動反饋元件。

## YAML 資料結構範例
```yaml
presentation:
  title: "我的教學簡報"
  theme: "dark"
  slides:
    - type: "title"
      title: "核心概念介紹"
      subtitle: "SOIL 互動講堂"
    - type: "visual-text"
      image: "assets/visual1.jpg"
      text: "這是滿版圖片配上極簡文字說明"
    - type: "quiz"
      question: "下列何者為 SOIL 的核心引擎之一？"
      options:
        - "概念引擎"
        - "蒸汽引擎"
      answer: 0
```

## 生成 HTML 簡報規範
1. **單檔整合（Single File HTML）**：所有的 CSS、JavaScript 與結構均打包在一個 HTML 檔案中，便於離線播放與傳播。
2. **現代化視覺設計**：使用簡潔優雅的 CSS 樣式、平滑的滾動或淡入淡出動畫。
3. **互動元件**：問答頁面需支援點擊選項後即時顯示對錯與說明，增加課堂互動。
