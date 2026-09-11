---
name: seedance
description: 用 ByteDance Seedance 生寫實/電影感影片片段、B-roll、圖生影片。說「seedance」「ByteDance Seedance」「生成影片」「圖生影片」時載入。
---

# seedance 影片生成技能指引

## 核心任務
引導並協助使用者透過 ByteDance Seedance 模型生成寫實、電影質感的影片片段、B-roll 或是執行圖生影片（Image-to-Video）。

## 工作流程
1. **分析場景**：確認影片是從文字生成（Text-to-Video）還是從既有圖片生成（Image-to-Video）。
2. **設計電影感提示詞**：
   - 強調電影級鏡頭運動（如 Pan, Tilt, Zoom, Crane, Dolly）。
   - 定義寫實光影（如 Golden hour, Volumetric lighting, Cinematic lighting, 8k resolution）。
   - 細緻描述主體運動與表情。
3. **B-roll 生成**：
   - 設計輔助敘事、無對白的空鏡頭（B-roll）提示詞，以豐富影片剪輯層次。
4. **執行與整合**：
   - 呼叫系統內建的影片生成/生圖工具（若有配備 Seedance MCP 則優先使用其工具），或者為使用者生成最符合 Seedance 規格的 API/提示詞參數，以便使用者在外部平台或透過指令碼執行。
