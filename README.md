# 🚀 AntiGravity 全套專業技能包 (AntiGravity Skills Package)

專為 **Google AntiGravity / AI Agent** 設計的模組化技能擴充庫。涵蓋 **公共工程與營建管理、土木研究、教學與簡報、多媒體與設計、文書排版、日常生活助理及專案工作流** 等 50+ 款強大技能。

---

## ⚡ 一鍵安裝指令 (One-Line Installer)

其他使用者不需要手動下載或複製檔案，只需在終端機執行對應的一行指令即可全自動安裝完成！

### 🪟 Windows (PowerShell)
開啟 **PowerShell**，貼上以下指令並按 Enter：
```powershell
irm https://raw.githubusercontent.com/kymco2000/antigravity-skills/main/install.ps1 | iex
```

### 🍎 macOS / 🐧 Linux (Bash)
開啟 **Terminal**，貼上以下指令並按 Enter：
```bash
curl -fsSL https://raw.githubusercontent.com/kymco2000/antigravity-skills/main/install.sh | bash
```

> **提示**：安裝完成後，只需重新啟動 AntiGravity 或開啟新對話即可直接使用所有技能！

---

## 📦 技能目錄一覽 (Skills Catalogue)

### 1. 專案工作流與核心環境
- **startup**：開工接續助手（檢查 Git 狀態、讀取 `agents.md` 與 `handoff.md` 無縫接續）。
- **shutdown**：收工同步助手（更新進度、自動 Git Commit/Push、同步 Obsidian）。
- **project-init**：專案初始化（建立 L1 本地、L2 GitHub、L3 Obsidian 三層架構）。
- **antigravity-workflow**：開工／收工／專案初始化標準工作流程。
- **antigravity-guide**：系統指南、快捷鍵、CLI 與架構快速參考手冊。
- **agy-customizations**：技能、規則、MCP 客製化擴充指引。

### 2. 工具與 MCP 平台整合
- **antigravity-obsidian**：連接 Obsidian MCP 進行知識庫讀寫。
- **antigravity-notebooklm**：連接 Google NotebookLM 進行文檔研究與問答。
- **antigravity-github**：連接 GitHub CLI 進行倉庫與 PR 管理。
- **antigravity-firebase**：連接 Firebase MCP 進行雲端專案管理。

### 3. 公共工程、土木與營建管理
- **[rebar-drawing-takeoff](skills/rebar-drawing-takeoff/SKILL.md)**：鋼筋原圖解析、施工部位簡圖、逐支檢料與加工訂料表；附[可直接使用的指令](skills/rebar-drawing-takeoff/references/task-prompt.md)，區分圖算與確認加工數據。
- **公共工程專案經理 (PCM)**：公共工程全生命週期（規劃、設計、招標、施工、驗收）管理顧問。
- **公共工程抽查驗智能助理**：三級品管抽查驗流程比對與檢驗紀錄自動化產出。
- **公共工程施工照片分析與檢驗專家**：施工照片辨識、工程品質判讀與自主檢查表數據生成。
- **公共工程計畫書與簡報查核專家**：各項計畫書審查與查核簡報校對。
- **專業施工日誌助理**：標準化且無遺漏填寫每日施工日誌。
- **supervision-plan-writer**：監造計畫書、材料送審表 (5.2.1)、檢試驗總表 (5.3) 與流程圖製作。
- **autocad-dxf**：AutoCAD DXF 圖面自動化修圖、數據提取與 PDF 施工圖面審查。
- **計畫高手**：公共工程與國防計畫投標編寫、簡報準備與答詢查核。
- **nuk-cee-cm-assistant**：高雄大學土木營管與理工名詞白話解析。
- **nuk-cee-first-aid-kit**：非本科生土木基礎學科急救包（力學白話、工數公式拆解）。
- **nuk-cee-grad-assistant**：高大土木環工所研究生研究、Meeting 報告與論文寫作助手。
- **stem-term-explainer**：理工、力學、演算法與公共工程專業名詞白話拆解。

### 4. 文書、論文與排版
- **docx**：Word 文件建立、讀取、公文、表格與追蹤修訂。
- **pptx**：PowerPoint 簡報建立與投影片自動化生成。
- **pdf**：PDF 讀取、合併、分割、浮水印與 OCR 文字辨識。
- **xlsx**：Excel / CSV 試算表建立、清理、函數公式與圖表。
- **word-page-formatter**：Word 論文排版專家（分節符號、雙面列印多重頁碼管理）。
- **word-thesis-expert**：Word 論文進階排版（樣式管理、首行縮排與文獻格式）。

### 5. 簡報建構與教學工作流
- **soil-teaching-deck**：李俊儀教授 SOIL 六引擎教學簡報製作。
- **soil-html-deck**：YAML 驅動的 SOIL 互動 HTML 單檔網頁簡報。
- **soil-image-deck**：SOIL 全圖式教學簡報。
- **yaml-image-deck**：YAML 設計系統驅動的一致性全圖簡報。
- **html-slide-builder**：Reveal.js 互動 HTML 簡報製作與 GitHub Pages 部署。
- **lesson-prep**：國高中備課包自動化。
- **teaching-cockpit**：黑板粉筆風「教學駕駛艙」互動平台。
- **teaching-minigames**：形成性評量小遊戲製作（HTML + QR Code）。
- **comic-4panel**：一頁式直向四格「水豚」教學漫畫製作。
- **chart-maker**：科展與教學數據互動圖表 (HTML + SVG)。

### 6. 多媒體、視覺設計與語音合成
- **AI 設計策展人 (ai-design-curator)**：以策展人思維產出具備靈魂的視覺與介面。
- **資深極簡主義視覺創意總監**：LOGO、商標與圖示極簡設計。
- **資訊圖表設計師與插畫家**：可愛手繪風格資訊圖卡生成。
- **antigravity-draw / draw**：AI 繪圖提示詞生成與調用 OpenAI `gpt-image-2` 生圖。
- **generative_ui**：行內即時渲染互動式 HTML 元件與圖表。
- **seedance**：ByteDance Seedance 影視級影片生成。
- **audio-to-srt**：音訊與影片轉乾淨 SRT 字幕（Groq Whisper）。
- **speak**：Edge-TTS 台灣中文語音行內即時朗讀。
- **voice-clone**：VoxCPM2 聲音克隆語音合成。

### 7. 顧問、法律、生活與其他實用工具
- **法律緊急應變與決策專家**：法律糾紛、違約、索賠、契約審查與緊急狀況應變方案。
- **時勢觀察家**：每日新聞輿情、聲量分析與簡報整理。
- **專業對話機器人指令架構師**：System Instructions / Prompt 設計與優化。
- **job-search-assistant**：恆春半島職缺搜尋與即時通知。
- **超級小幫手**：生活雜事、行程規劃、交通安排助手。
- **witty-praise-generator**：幽默反差讚美語錄生成器。

---

## 🛠️ 手動安裝 (Git Clone)

如果您習慣使用 Git：
```bash
git clone https://github.com/kymco2000/antigravity-skills.git
# 將 skills 目錄複製到您的技能目錄：
# Windows: %USERPROFILE%\.gemini\config\skills
# macOS/Linux: ~/.gemini/config/skills
```

---

## 📄 License
MIT License
