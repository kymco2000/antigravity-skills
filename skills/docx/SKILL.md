---
name: docx
description: Word 文件建立/讀取/編輯（報告、公文、表格、追蹤修訂）。說「docx」「Word 編輯」「產生 Word」「編輯公文」時載入。
---

# docx 技能指引 (Word 文件處理)

## 核心任務
協助使用者進行 Microsoft Word (`.docx`) 格式文件的建立、解析與內容編輯（適用於撰寫正式報告、政府公文、合約表格以及執行版本修訂）。

## 技術與實作標準
1. **Python 整合**：
   - 預設使用 Python `python-docx` 庫進行腳本化操作。
   - 基本代碼範例：
     ```python
     from docx import Document
     doc = Document()
     doc.add_heading('標題', 0)
     doc.add_paragraph('內文段落...')
     doc.save('output.docx')
     ```
2. **格式與樣式設定**：
   - 針對公文或正式報告，設定正確的字型、行距、邊距與對齊方式。
   - 支援插入表格，並設定儲存格寬度、框線與底色。
3. **修訂與表格解析**：
   - 解析既有 Word 檔，提取段落文字或特定表格資料。
   - 實現文字的查找與替換（Find & Replace）。
