---
name: xlsx
description: 試算表 .xlsx/.csv 建立/讀取/清理/公式/圖表。說「xlsx」「Excel」「試算表」「CSV 處理」時載入。
---

# xlsx 技能指引 (Excel 試算表與 CSV 處理)

## 核心任務
協助使用者高效處理 Excel 試算表 (`.xlsx`) 與 CSV (`.csv`) 檔案，涵蓋資料的自動化建立、讀取、大數據清理、公式計算及圖表渲染。

## 技術與實作標準
1. **Python 工具鏈**：
   - 使用 `pandas` 處理大量資料分析與清理。
   - 使用 `openpyxl` 或 `xlsxwriter` 處理儲存格樣式（框線、背景色、字型）與 Excel 公式寫入。
   - 基本代碼範例：
     ```python
     import pandas as pd
     df = pd.read_csv('data.csv')
     df['New_Col'] = df['Col_A'] * 1.05 # 計算公式
     df.to_excel('output.xlsx', index=False)
     ```
2. **資料清理與轉換**：
   - 處理缺失值 (NaN)、重複資料剔除、文字格式化 (如日期統一、去空格)。
3. **樣式與圖表**：
   - 自動調整欄寬以防止文字被遮擋（Autofit columns）。
   - 設定儲存格格式（數值、百分比、貨幣）。
   - 在 Excel 檔案中插入折線圖或長條圖等圖表物件。
