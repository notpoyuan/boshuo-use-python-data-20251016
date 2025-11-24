# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 11-3_02_cpc_cost.py
作者: PoYuan Cheng
==================================================
"""

# 1. 匯入套件
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 設定中文字型（以 Windows 的「微軟正黑體」為例）
plt.rcParams['font.family'] = 'Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False  # 避免負號顯示錯誤
# 設定整體字體大小
plt.rcParams.update({
    'font.size': 14,        # 基本字體大小
    'axes.titlesize': 18,   # 標題字體大小
    'axes.labelsize': 16,   # x 和 y 軸標籤字體大小
    'xtick.labelsize': 14,  # x 軸刻度字體
    'ytick.labelsize': 14   # y 軸刻度字體
})

# 1. 載入資料
df = pd.read_csv('example_data.csv', encoding='big5')
df.columns

# 完整範例：比較不同平台的 CPC 與 CPA（以平台顏色區分）

# 假設 df 已經有 CPC 和 CPA 的計算欄位
df['CPC'] = df['ad_cost'] / df['clicks']
df['CPA'] = df['ad_cost'] / df['conversions']
# （記得處理除以 0 的情況）
# 避免出現無限大或 NaN（例如 clicks 或 conversions 為 0）
df.replace([float('inf'), -float('inf')], pd.NA, inplace=True)
df.fillna(0, inplace=True)

# 建立散點圖：x 軸為 CPC，y 軸為 CPA，用 platform 當色彩分類
plt.figure(figsize=(8, 6))
sns.scatterplot(data=df, x='CPC', y='CPA', hue='platform', style='platform', s=100)

# 圖表細節
plt.title('廣告成本效率分析：CPC vs CPA（依平台）', fontsize=14)
plt.xlabel('每次點擊成本（CPC）', fontsize=12)
plt.ylabel('每次轉換成本（CPA）', fontsize=12)
plt.legend(title='平台', title_fontsize=10)
plt.grid(True)
plt.tight_layout()
plt.show()




