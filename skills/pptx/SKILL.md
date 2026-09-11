---
name: pptx
description: PowerPoint 簡報建立/讀取/編輯（本次做的那份 10 頁簡報就用它）。說「pptx」「PowerPoint」「簡報編輯」「產生 PPT」時載入。
---

# pptx 技能指引 (PowerPoint 簡報處理)

## 核心任務
協助使用者自動化建立、讀取及編輯 Microsoft PowerPoint (`.pptx`) 簡報檔案。支持自訂排版設計、大綱生成、及大量資料批次套表生成投影片。

## 技術與實作標準
1. **Python 整合**：
   - 預設使用 Python `python-pptx` 庫進行投影片的自動生成與編輯。
   - 基本代碼範例：
     ```python
     from pptx import Presentation
     prs = Presentation()
     slide = prs.slides.add_slide(prs.slide_layouts[0]) # 標題投影片
     slide.shapes.title.text = "簡報標題"
     prs.save("output.pptx")
     ```
2. **多頁簡報生成 (例如 10 頁簡報)**：
   - 從文字大綱、Markdown 結構自動循環生成各頁投影片。
   - 定義並調整文字方塊的位置、字體大小、顏色以及投影片的背景色。
3. **既有投影片解析**：
   - 讀取既有投影片以擷取其中的文字、圖片、或替換特定的預留字元。
