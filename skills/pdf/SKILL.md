---
name: pdf
description: PDF 讀取/合併/分割/浮水印/表單/OCR。說「pdf」「PDF 處理」「合併 PDF」「PDF 轉文字」時載入。
---

# pdf 技能指引 (PDF 檔案處理)

## 核心任務
提供全方位的 PDF 檔案自動化處理方案，包括文件文本解析、PDF 的合併與拆分、新增防偽浮水印、自動填寫互動式表單以及將掃描檔進行 OCR 文字辨識。

## 技術與實作標準
1. **Python 整合套件**：
   - 使用 `PyPDF2` 或 `pypdf` 進行合併、分割及新增水印。
   - 使用 `pdfplumber` 或 `PyMuPDF` (fitz) 進行高精度的文本與表格擷取。
   - 使用 `easyocr` 或 `pytesseract` 進行圖像/掃描版 PDF 的 OCR 辨識。
2. **基本操作範例（合併與分割）**：
   - 合併：
     ```python
     from pypdf import PdfMerger
     merger = PdfMerger()
     merger.append("file1.pdf")
     merger.append("file2.pdf")
     merger.write("merged.pdf")
     merger.close()
     ```
3. **浮水印與安全防護**：
   - 透過疊加圖層方式將半透明浮水印（如 "Confidential"、"僅供某某審查使用"）寫入所有頁面。
4. **互動式表單與 OCR**：
   - 讀取 PDF 中的 form fields 並填入資料。
   - 將 PDF 頁面轉為圖像後，使用 OCR 提取非結構化圖像中的文字資訊。
