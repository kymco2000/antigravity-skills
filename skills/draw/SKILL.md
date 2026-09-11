---
name: draw
description: 用 OpenAI gpt-image-2 生圖（封面/插圖/示意圖），品質預設 low 省錢。說「draw」「gpt-image-2」「用 OpenAI 生圖」時載入。
---

# draw 技能指引 (OpenAI gpt-image-2)

## 核心任務
使用 OpenAI `gpt-image-2` 進行生圖（封面、插圖、示意圖）。
為了節省預算，**品質預設為 low**。

## 生圖步驟與指南
1. **分析需求**：了解使用者要生成的圖片用途（例如：部落格封面、投影片插圖、流程示意圖）。
2. **提示詞（Prompt）設計**：
   - 結構化提示詞（包含主體、風格、配色、氛圍）。
   - 請用英文撰寫生圖 Prompt 以達最佳效果。
   - 明確設定參數（例如品質預設為 `quality: low`）。
3. **呼叫生圖工具**：使用內建 `generate_image` 或相關 OpenAI 生圖工具，並傳入對應的 Prompt 與引導參數。
4. **輸出與檢驗**：將產生的圖片儲存於指定資料夾（如 `assets/`），並在對話中呈現給使用者。
