# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 11-3_01_ad_platform.py
作者: PoYuan Cheng
==================================================
"""

# 1. 匯入套件
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings("ignore")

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




# 情境一：比較平台吸引力

# 用 CTR（點擊率）來看
# 問題：哪個平台的廣告比較吸睛、比較會讓人點進來？

# Step 1：先計算 CTR（點擊率）欄位
df['CTR'] = (df['clicks'] / df['impressions']) * 100

# Step 2：依平台 groupby，計算平均 CTR
df_ctr = df.groupby('platform')['CTR'].mean().reset_index()

# Step 3：視覺化 — 繪製長條圖
plt.figure(figsize=(6, 4))
sns.barplot(data=df_ctr, x='platform', y='CTR', palette='Set2')
plt.title('各廣告平台平均點擊率（CTR）比較', fontsize=14)
plt.ylabel('CTR (%)')
plt.xlabel('平台')
plt.ylim(0, df_ctr['CTR'].max() * 1.2)  # 留一些空間
plt.tight_layout()
plt.show()




# Step 2：依平台 groupby，計算平均 CTR
df_ctr = df.groupby(['platform', 'audience_type'])['CTR'].mean().reset_index()
# Step 3：視覺化 — 繪製長條圖
plt.figure(figsize=(6, 4))
sns.barplot(data=df_ctr, x='platform', y='CTR', palette='Set2', hue='audience_type')
plt.title('各廣告平台平均點擊率（CTR）比較', fontsize=14)
plt.ylabel('CTR (%)')
plt.xlabel('平台')
plt.ylim(0, df_ctr['CTR'].max() * 1.2)  # 留一些空間

# 把圖例放到圖表右側外面
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left', borderaxespad=0)
plt.tight_layout()
plt.show()
