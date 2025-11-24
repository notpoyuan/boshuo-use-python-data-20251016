# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 11-5_03_CRT.py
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


#%%
# 轉換率差異只是運氣？還是真有影響？

# 步驟一：計算每組的轉換人數與未轉換人數
from scipy.stats import chi2_contingency

# 假設你已經有 df（含 ab_version、impressions、conversions）

# 計算每組轉換與未轉換人數
ab_summary = df.groupby('ab_version').agg({
    'impressions': 'sum',
    'conversions': 'sum'
}).reset_index()

# 加入未轉換人數（曝光數 - 轉換數）
ab_summary['non_conversions'] = ab_summary['impressions'] - ab_summary['conversions']

print(ab_summary)

# 步驟二：進行卡方檢定
# 準備列聯表（2x2）
contingency = ab_summary[['conversions', 'non_conversions']].values

# 做卡方檢定
chi2, p, dof, expected = chi2_contingency(contingency)

print("卡方統計量:", round(chi2, 2))
print("P 值:", round(p, 4))

if p < 0.05:
    print("轉換率有顯著差異，可能不是運氣造成的！")
else:
    print("沒有顯著差異，轉換率差距可能只是運氣。")


# （選擇性）補上視覺化：

# 計算轉換率
ab_summary['conversion_rate'] = ab_summary['conversions'] / ab_summary['impressions'] * 100

# 畫圖
sns.barplot(data=ab_summary, x='ab_version', y='conversion_rate', palette='Set2')
plt.title('A/B 版本的轉換率比較')
plt.ylabel('Conversion Rate (%)')
plt.xlabel('AB Version')
plt.ylim(0, ab_summary['conversion_rate'].max() + 5)
plt.show()
