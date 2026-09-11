---
name: html-slide-builder
description: 教材轉 Reveal.js 互動 HTML 簡報並部署 GitHub Pages（含 Firebase 互動）。說「html-slide-builder」「Reveal.js 簡報」「部署簡報」時載入。
---

# html-slide-builder 技能指引 (Reveal.js 互動簡報與部署)

## 核心任務
將使用者的教材、大綱或 Markdown 文字，編譯成基於 **Reveal.js** 的網頁互動簡報，並且支援串接 Firebase 以實現課堂即時投票/點名互動，最終自動部署至 GitHub Pages 上。

## 技術架構與整合
1. **Reveal.js 核心**：
   - 投影片使用 HTML/Markdown 撰寫，利用 Reveal.js 提供鍵盤控制、平滑滾動、雙向導航（縱向與橫向簡報）等現代化特效。
2. **Firebase 實時互動**：
   - 在簡報中嵌入簡單的 JavaScript 代碼，串接 Firebase Realtime Database 或 Firestore。
   - 實現功能：當講師切換到特定問答頁面時，學生端可以掃碼並在手機上即時投票，投影片大螢幕會動態更新統計圖表。
3. **自動部署 (GitHub Pages)**：
   - 使用 Git 指令或 GitHub Actions 將靜態網頁與 Reveal.js 依賴項推送到 `gh-pages` 分支，生成公開的簡報網址。

## 執行工作流
1. **教材結構化**：將教材改寫為 Markdown 結構的分頁格式。
2. **生成 HTML 簡報網頁**：套用 Reveal.js 的範本，嵌入必要的 JS/CSS 套件。
3. **互動程式碼注入**：根據需要，寫入 Firebase 初始化配置與互動邏輯。
4. **Git 推送與部署**：執行 Git 流程將專案推送到使用者的 GitHub Repo 中，完成部署。
