---
name: speak
description: Edge-TTS 台灣中文語音行內播放（「唸給我聽」用這個）。說「speak」「唸給我聽」「Edge-TTS」「台灣中文語音」時載入。
---

# speak 語音播放技能指引 (Edge-TTS)

## 核心任務
使用 Edge-TTS 生成台灣中文（繁體中文）語音，並在行內進行播放。

## 技術指南
1. **語音選擇**：預設使用台灣中文語音（如 `zh-TW-HsiaoChenNeural` 或 `zh-TW-YunJheNeural`）。
2. **語音生成**：
   - 當使用者說「唸給我聽」或要求播放內容時，將指定文本透過 Edge-TTS CLI 或 Python 腳本生成為音訊檔案。
   - 常規指令：`edge-tts --voice zh-TW-HsiaoChenNeural --text "欲播放的文字" --write-media output.mp3`
3. **行內播放**：
   - 生成音訊後，提供播放音訊的方式，或者在對話中插入 HTML 音訊標籤 `<audio src="..." controls></audio>` 進行行內播放。
