# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 11-5_01_ctr_ztest.py
作者: PoYuan Cheng
==================================================
"""

# 1. 匯入套件
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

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


from statsmodels.stats.proportion import proportions_ztest
import numpy as np

# 整理點擊數與曝光數
clicks_A = df[df['ab_version'] == 'A']['clicks'].sum()
clicks_B = df[df['ab_version'] == 'B']['clicks'].sum()

impr_A = df[df['ab_version'] == 'A']['impressions'].sum()
impr_B = df[df['ab_version'] == 'B']['impressions'].sum()

# 做 Z-test
count = np.array([clicks_A, clicks_B])
nobs = np.array([impr_A, impr_B])

z_stat, p_val = proportions_ztest(count, nobs)

print(f"Z 統計量: {z_stat:.2f}")
print(f"P 值: {p_val:.4f}")

# 解釋結果
if p_val < 0.05:
    print("A 與 B 的 CTR 有顯著差異")
else:
    print("A 與 B 的 CTR 沒有顯著差異")

# 可視化輔助（長條圖）
df_ctr = df.groupby('ab_version')[['clicks', 'impressions']].sum().reset_index()
df_ctr['CTR'] = df_ctr['clicks'] / df_ctr['impressions'] * 100

sns.barplot(data=df_ctr, x='ab_version', y='CTR', palette='Set2')
plt.title('A/B 各版本 CTR 比較')
plt.ylabel('CTR (%)')
plt.show()


