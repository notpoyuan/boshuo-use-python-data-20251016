# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 7-5_01_cluster_validity.py
作者: PoYuan Cheng
==================================================
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np


# 設定中文字體
plt.rcParams['font.family'] = 'Microsoft JhengHei'  # 微軟正黑體
plt.rcParams['axes.unicode_minus'] = False          # 正常顯示負號

# 2. 載入資料（這裡假設你已經有 RFM
# 讀取上一階段完成的資料檔案
df = pd.read_csv('rfm_kmeans_segmented_customers.csv', encoding='utf-8-sig')

# 顯示前 5 筆資料，快速預覽欄位與內容
print(df.head())


# === Step 2. 計算分群營收貢獻表 ===
summary = (
    df.groupby('cluster_name')
      .agg(
          顧客數量=('customer_id', 'count'),
          平均消費=('monetary', 'mean'),
          總貢獻金額=('monetary', 'sum')
      )
      .reset_index()
)
summary['占比'] = summary['總貢獻金額'] / summary['總貢獻金額'].sum()

# === Step 3. 顯示統計表 ===
summary_display = summary.copy()
summary_display['平均消費'] = summary_display['平均消費'].map(lambda x: f"${x:,.0f}")
summary_display['總貢獻金額'] = summary_display['總貢獻金額'].map(lambda x: f"${x:,.0f}")
summary_display['占比'] = (summary['占比'] * 100).round(1).astype(str) + '%'
print(summary_display)

# === Step 4. 視覺化 ===

## (1) 營收占比圓餅圖
plt.figure(figsize=(6,6))
plt.pie(summary['總貢獻金額'], labels=summary['cluster_name'], autopct='%1.1f%%', startangle=90)
plt.title('各客群營收貢獻比例')
plt.show()

## (2) RFM 平均雷達圖
rfm_means = df.groupby('cluster_name')[['recency', 'frequency', 'monetary']].mean()

# 正規化（讓數值可比較）
rfm_norm = (rfm_means - rfm_means.min()) / (rfm_means.max() - rfm_means.min())

# 建立雷達圖角度
categories = rfm_norm.columns
N = len(categories)
angles = np.linspace(0, 2 * np.pi, N, endpoint=False).tolist()
angles += angles[:1]  # 關閉雷達圈

# 繪圖
plt.figure(figsize=(7,7))
for i, row in rfm_norm.iterrows():
    values = row.tolist()
    values += values[:1]
    plt.polar(angles, values, label=i)
    plt.fill(angles, values, alpha=0.1)

plt.xticks(angles[:-1], categories)
plt.title('各客群 RFM 平均特性雷達圖', size=14)
plt.legend(loc='upper right', bbox_to_anchor=(1.3, 1.1))
plt.show()
