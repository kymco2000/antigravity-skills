---
name: audio-to-srt
description: 音訊/影片轉乾淨 SRT 字幕（Groq Whisper，word-level 時間碼）。說「audio-to-srt」「轉 SRT 字幕」「Groq Whisper」「影片字幕」時載入。
---

# audio-to-srt 影片/音訊轉字幕技能指引

## 核心任務
將使用者的音訊或影片檔案，透過 Groq Whisper API 轉換成乾淨的 SRT 字幕檔案，並附帶精準的單字級（word-level）時間碼。

## 工作流程
1. **讀取檔案**：確認音訊/影片的檔案格式與存放路徑。
2. **呼叫 Groq Whisper**：
   - 透過 API 呼叫 Groq 託管的 Whisper 模型（如 `whisper-large-v3`），並請求帶有時間碼（timestamps）的轉譯結果。
3. **時間碼處理**：
   - 解析轉譯後的 JSON，轉換為標準的 SRT 格式（`00:00:00,000 --> 00:00:00,000`）。
   - 提供乾淨、斷句精準且時間碼對齊的字幕。
4. **輸出存檔**：將生成的 SRT 內容寫入指定檔案，並呈現給使用者。
