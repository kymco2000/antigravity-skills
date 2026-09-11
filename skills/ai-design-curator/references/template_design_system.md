# 📖 專案設計系統模板 (design.md Template)

這是「AI 設計策展人」為專案建立唯一真理源（Single Source of Truth）時的範本。當開始新專案或介面開發時，應引導使用者或自行填充此模板，並儲存在專案根目錄下的 `design.md`。

---

```markdown
# 🎨 專案視覺與設計系統 (Design System) - [專案名稱]

## 1. 核心風格與品牌概念 (Aesthetic Concept)
*   **視覺風格描述**：[例如：現代極簡、高對比暗色調、瑞士排版風格]
*   **設計情緒板關鍵字**：[例如：極致、乾淨、未來感、高貴、流暢]

---

## 2. 設計標記 (Design Tokens)

### 🎨 色彩系統 (Color Tokens)
*   **背景 (Background)**：
    *   主背景 (Primary)：`#09090b` (hsl(240 10% 3.9%))
    *   次背景 (Secondary)：`#18181b` (hsl(240 5.9% 10%))
    *   卡片背景 (Card)：`rgba(24, 24, 27, 0.65)` (帶模糊與細邊框)
*   **前景與文字 (Foreground / Typography Colors)**：
    *   標題與強調文字 (Primary Text)：`#fafafa`
    *   內文描述 (Secondary Text)：`#a1a1aa`
    *   微弱提示文字 (Muted Text)：`#71717a`
*   **主色與強調色 (Accent / Brand Colors)**：
    *   主色 (Accent)：`#e4e4e7`
    *   亮點色 (Highlight)：`#f43f5e` (極細節處使用)
    *   邊框色 (Border)：`rgba(255, 255, 255, 0.08)`

### ✍️ 字型系統 (Typography & Scales)
*   **字型載入 (Font Imports)**：
    ```html
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=Outfit:wght@400;600;800&display=swap" rel="stylesheet">
    ```
*   **字型設定**：
    *   標題 (Heading)：`'Outfit', sans-serif`
    *   內文 (Body)：`'Inter', sans-serif`
*   **字重與大小層級 (Font Scales)**：
    *   `Display/Hero`：`4.5rem (72px)` / Bold (800) / 行高 1.1 / 字距 -0.02em
    *   `h1 (Page Title)`：`3rem (48px)` / Bold (800) / 行高 1.2
    *   `h2 (Section)`：`2rem (32px)` / SemiBold (600) / 行高 1.3
    *   `h3 (Card Title)`：`1.25rem (20px)` / SemiBold (500)
    *   `body`：`1rem (16px)` / Regular (400) / 行高 1.6 / 文字色彩 Secondary

### 📏 間距系統 (Spacing Scale - 8px Base Grid)
*   `xs` (extra small): `4px` (0.25rem)
*   `sm` (small): `8px` (0.5rem)
*   `md` (medium): `16px` (1rem)
*   `lg` (large): `24px` (1.5rem)
*   `xl` (extra large): `32px` (2rem)
*   `xxl` (huge): `64px` (4rem)
*   `section-gap`: `128px` (8rem) - 區塊間強留白

### 📐 邊框與圓角 (Borders & Corner Radii)
*   `radius-sm`: `6px`
*   `radius-md`: `12px` (卡片、大型按鈕預設)
*   `radius-lg`: `24px` (特殊對焦區塊)
*   `border-width`: `1px`

---

## 3. 元件規範與 UI 設計原則 (Component Patterns)

### 🔘 按鈕規範 (Buttons)
*   **主按鈕 (Primary Button)**：
    *   背景與邊框：細微亮色漸層，Hover 時產生微弱光暈
    *   過渡動畫：`transition: all 0.5s cubic-bezier(0.16, 1, 0.3, 1)`
    *   Hover 效果：`scale: 1.02`，擴散陰影增加
*   **次按鈕 (Secondary Button)**：
    *   背景與邊框：透明背景，細微的灰色邊框

### 🎴 卡片規範 (Cards)
*   背景為 `rgba(24, 24, 27, 0.65)` 搭配 `backdrop-filter: blur(12px)`
*   邊框為 `1px solid rgba(255, 255, 255, 0.08)`
*   Hover 時，邊框顏色漸變為 `rgba(255, 255, 255, 0.2)`，且卡片微微上浮（`transform: translateY(-4px)`）

---

## 🚫 否定約束 (Negative Constraints)
1.  **禁止使用純黑色 (`#000`)** 作為大面積背景，改用具深度的炭灰或深海藍色。
2.  **禁止使用瀏覽器預設的 Focus 藍色外框**，所有 Focus 狀態必須設計精緻的呼吸發光效果。
3.  **禁止在任何地方使用大於 0.3 的不透明投影**，陰影必須超淡、超模糊、極具層次。
4.  **禁止使用系統默認字體**，所有專案必須明確載入上述 Google Fonts。
```
