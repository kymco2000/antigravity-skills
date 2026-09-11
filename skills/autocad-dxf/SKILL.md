---
name: autocad-dxf
description: AutoCAD DXF 檔案自動化修圖與數據提取，以及 PDF 施工圖面審查。說「CAD」「AutoCAD」「DXF」「CAD 修圖」「提取坐標」「修改圖紙」「PDF 審查」「看圖」時載入。
---

# AutoCAD DXF 與施工圖面自動化/審查技能指引

## 核心任務
提供全方位的 CAD (DXF) 檔案程式化處理、PDF 施工圖面智能審查，以及開源/免費看圖與改圖方案。在沒有 AutoCAD 授權的環境下，依然能精確修正圖紙、提取數據並進行工程放樣覆核。

---

## 技術與實作標準

### 一、 PDF 施工圖面審查與抓錯 (方式 A)
當使用者提供 PDF 圖紙時，應採取以下步驟進行「抓錯、分析與回報」：
1.  **檔案類型辨識**：使用 Python `PyMuPDF` (fitz) 或 `pdfplumber` 檢查 PDF 是向量圖檔還是掃描圖片檔。
2.  **關鍵檢驗點清單 (Checklist)**：
    *   **座標值幾何檢算**：比對「起訖點座標」與「道路/工程長度」是否閉合（利用兩點距離公式 \(d = \sqrt{\Delta X^2 + \Delta Y^2}\) 驗算，抓出座標輸入的打字錯誤）。
    *   **里程範圍與設計長度**：檢算各區段里程之長度加總，是否與設計標註的總長度 `L` 一致。
    *   **工程名詞錯字檢索**：抓出圖面上常見的工程或圖例錯字（例如：「特珠人孔」應為「特殊人孔」、「噴濃溝」應為「噴凝溝」）。
    *   **大樣圖與平面圖比對**：確認大樣圖（如管溝切面）的尺寸、數量與平面圖的標註是否相符。
3.  **產出審查報告**：建立 Markdown 格式的審查報告，以表格呈現「位置」、「錯誤內容」、「邏輯矛盾分析」、「嚴重程度」與「修正建議」。

### 二、 Python `ezdxf` 自動化修圖 (方式 B)
針對 DXF 檔案，使用 Python 進行無圖形介面（Headless）的修改：
*   **批次替換文字 (TEXT/MTEXT)**：
    ```python
    import ezdxf
    
    def replace_text_in_dxf(dxf_path, old_text, new_text, output_path):
        doc = ezdxf.readfile(dxf_path)
        msp = doc.modelspace()
        for entity in msp.query('TEXT MTEXT'):
            if old_text in entity.dxf.text:
                entity.dxf.text = entity.dxf.text.replace(old_text, new_text)
        doc.saveas(output_path)
    ```
*   **提取放樣點座標至 CSV**：
    ```python
    import csv
    
    def export_coordinates(msp, layer_filter, csv_path):
        entities = msp.query(f'CIRCLE[layer=="{layer_filter}"]')
        with open(csv_path, 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.writer(f)
            writer.writerow(['編號', 'X (橫座標)', 'Y (縱座標)', 'Z/高程'])
            for i, ent in enumerate(entities):
                x, y, z = ent.dxf.center
                writer.writerow([i+1, round(x, 3), round(y, 3), round(z, 3)])
    ```

### 三、 免 AutoCAD 的替代工具方案
當本機未安裝 AutoCAD，或需要輕量化協作時，依情境推薦並安裝以下工具：
1.  **LibreCAD (本機 2D CAD 編輯器)**：
    *   **特點**：開源、免費、輕量（約 30MB），支援繁體中文及 standard DXF 編輯。
    *   **安裝指令**：`winget install --id LibreCAD.LibreCAD --silent --accept-package-agreements --accept-source-agreements`
2.  **Autodesk Viewer (網頁免安裝看圖)**：
    *   **特點**：官方線上免安裝瀏覽器，支援測量、紅線標註與版本對比。

---

## 安全性與最佳實踐
1.  **修改前強制備份**：修改任何 DXF 檔案前，必須執行 `shutil.copy` 備份原始檔案。
2.  **圖層隔離原則**：AI 自動新增或更正的幾何與標註，一律放置於名為 `AI_REVISION` 或 `AI_MARKING` 的新建圖層中，並設為顯眼顏色（如紅色 `color=1`），便於使用者在 CAD 中一鍵管理。
