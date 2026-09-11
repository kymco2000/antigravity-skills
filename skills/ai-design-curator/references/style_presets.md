# 🎨 頂級視覺風格與美學預設 (Style Presets & Aesthetics)

本文件定義了「AI 設計策展人」在生成或審核網頁介面時，應遵循的**頂級視覺風格指南**。我們拒絕使用 AI 默認的平庸樣式，專注於精緻、具有靈魂的高級感視覺。

---

## 1. 瑞士極簡主義與現代排版 (Neo-Minimalism & Swiss Style)

*   **字型階層與對比 (Typography Contrast)**
    *   **標題字型**：推薦選用具備獨特個性的現代字型（如 `Outfit`、`Clash Display`、`Instrument Serif` 或 `Cabinet Grotesk`）。
    *   **內文字型**：選用易讀性極高的無襯線字型（如 `Inter`、`Plus Jakarta Sans` 或 `Satoshi`）。
    *   **比例關係**：主標題字體大小與內文字體大小應有極大的對比（例如 `h1` 使用 `4.5rem / 72px`，內文使用 `1rem / 16px`），營造大氣的留白與閱讀節奏。
*   **網格與間距 (Strict Grid & Whitespace)**
    *   使用極為嚴格的排版格線系統（如 12 欄格線或非對稱式的 2 欄排版）。
    *   **呼吸感（Whitespace）**：拒絕擁擠。頁面區塊之間的上下間距（Padding）應至少為 `8rem / 128px` 或以上，給予視覺足夠的空間呼吸。

---

## 2. 質感暗色調與玻璃擬態 (Sleek Dark Mode & Glassmorphic Details)

*   **背景色彩設定**
    *   禁止使用純黑 (`#000000`)。應選用有層次、帶有溫暖或冰冷底色的暗色（例如 `hsl(240 10% 3.9%)` 或 `#09090b`、`#030303`）。
*   **玻璃擬態邊框與陰影**
    *   **細緻邊框**：使用帶有透明度的白色細邊框線：`border: 1px solid rgba(255, 255, 255, 0.08)`。
    *   **背景模糊**：搭配 backdrop filter 創造毛玻璃質感：`backdrop-filter: blur(12px)`。
    *   **無重力陰影**：不要使用生硬粗糙的黑色投影。應使用超大模糊半徑、極低透明度的擴散陰影：`box-shadow: 0 30px 60px -15px rgba(0, 0, 0, 0.8)`。

---

## 3. 漸層與光源 spotlight (Curated Gradients & Glows)

*   **極光漸層 (Aurora Glows)**
    *   利用絕對定位的模糊圓形或徑向漸層（Radial Gradient），在背景角落製作出微弱的彩色霓虹光源（Opacity 控制在 5% - 15% 之間）。
*   **文字漸層 (Text Gradients)**
    *   標題可使用雙色微弱漸層，如從純白到淡灰色，或是高對比的漸層：
      `background: linear-gradient(to right, #FFFFFF, #A1A1AA); -webkit-background-clip: text;`
*   **懸停 Spotlight 效果**
    *   當滑鼠在卡片上滑動時，卡片的背景或邊框應顯示一個跟隨滑鼠的微弱光暈（Spotlight hover effect）。

---

## 4. 微動畫與互動細節 (Micro-interactions & Animations)

*   **過渡曲線 (Easing & Timing)**
    *   禁止使用 `transition: all 0.3s ease` 這種常見的 AI 默認轉場。
    *   應使用更精緻的貝氏曲線，營造「彈性、高級」的物理質感：
      `transition: all 0.5s cubic-bezier(0.16, 1, 0.3, 1)`（超平滑減速）。
*   **Hover 微調**
    *   按鈕或卡片在 Hover 時，不只改變顏色，應有微小的縮放 `scale: 1.02`、背景發光、或是文字水平微幅位移 2-4px。

---

## 🚫 嚴格禁止的「AI 平庸設計」特徵 (Anti-AI-Slop Redlines)

當進行對抗式審查時，若出現以下特徵，必須強制修改：
1.  **純色大色塊**：無層次、亮藍色（如 `#0000FF`）或亮綠色的實色背景按鈕。
2.  **生硬投影**：`box-shadow: 0 4px 6px rgba(0,0,0,0.3)` 這種沒有層次、太短太黑的卡片投影。
3.  **無意義插圖與佔位符**：使用普通的 AI 扁平插畫，或是直接用「Lorem Ipsum」等無意義亂數文字。所有文案必須符合品牌調性。
4.  **死板的排版**：所有卡片等寬等高、均勻對稱，沒有主次之分。設計師必須主動創造視覺焦點（Hero Section 中必須有一點是絕對搶眼的）。
