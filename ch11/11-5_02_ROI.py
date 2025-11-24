# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 11-5_02_ROI.py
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


# 2. 載入資料
df = pd.read_csv('ab_test_data_ads.csv')
df.columns


# ROI（投資報酬率）= (營收 - 廣告費) ÷ 廣告費 × 100%
df['ROI'] = ((df['revenue'] - df['ad_cost']) / df['ad_cost']) * 100

# 避免出現無限大或 NaN（例如 clicks 或 conversions 為 0）
df.replace([float('inf'), -float('inf')], pd.NA, inplace=True)
df.fillna(0, inplace=True)

#%%
# 分析 ROI 哪一版比較好

# 1. 計算 A 與 B 的 ROI 平均值
# 先看看 A 組和 B 組的 ROI 平均值哪個比較高，這是初步觀察
ROI = df.groupby('ab_version')['ROI'].mean()
print(ROI)
# 2. 用 T 檢定（t-test）比較兩組 ROI 是否有顯著差異
# 因為 ROI 是連續變數（不是比例），所以我們用 獨立樣本 t 檢定：
from scipy.stats import ttest_ind

roi_A = df[df['ab_version'] == 'A']['ROI']
roi_B = df[df['ab_version'] == 'B']['ROI']

t_stat, p_value = ttest_ind(roi_A, roi_B, equal_var=False)  # Welch's t-test

print("T 統計量:", round(t_stat, 2))
print("P 值:", round(p_value, 4))

# 建議圖表：
# 你可以用 長條圖 + 信賴區間 來呈現 ROI 差異：

sns.barplot(data=df, x='ab_version', y='ROI', ci=95)
plt.title('A vs B 的 ROI 比較（含 95% 信賴區間）')
plt.xlabel('A/B 組別')
plt.ylabel('ROI (%)')
plt.show()
