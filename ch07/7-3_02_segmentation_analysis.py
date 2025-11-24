# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 7-3_02_segmentation_analysis.py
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

# Step 1：載入與檢查資料
# 讀取上一階段完成的資料檔案
rfm_df = pd.read_csv('rfm_customer_segmentation.csv')

# 顯示前 5 筆資料，快速預覽欄位與內容
print(rfm_df.head())

# 顯示前 5 筆資料，快速預覽欄位與內容
print(rfm_df.dtypes)


# ===== 圖表 1：顧客分群占比（圓餅圖） =====
group_counts = rfm_df['customer_type'].value_counts()
plt.figure(figsize=(6, 6))
plt.pie(group_counts, labels=group_counts.index, autopct='%1.1f%%', startangle=140)
plt.title("顧客分群占比（圓餅圖）", fontsize=18)
plt.axis('equal')
plt.tight_layout()
plt.show()

# ===== 圖表 2：各群組平均 R/F/M（長條圖）=====
# 由於Monetary數值通常遠大於R、F，若直接比較容易造成比例失真。以下是用長條圖直接繪製平均R/F/M指標
rfm_avg = rfm_df.groupby('customer_type')[['recency', 'frequency', 'monetary']].mean()
rfm_avg = rfm_avg.reset_index().melt(id_vars='customer_type', var_name='指標', value_name='平均值')
plt.figure(figsize=(10, 6))
sns.barplot(data=rfm_avg, x='指標', y='平均值', hue='customer_type')

# 調整標題、x 軸、y 軸字型大小
plt.title("各顧客群的 R/F/M 平均比較", fontsize=18)  # 增大標題字型
plt.xticks(fontsize=16)  # 調整 x 軸字型
plt.yticks(fontsize=16)  # 調整 y 軸字型
plt.tight_layout()
plt.show()

#%%

# 由於 monetary（金額）通常遠大於 recency（天數）與 frequency（次數），
# 會導致圖中 recency 和 frequency 幾乎貼在底部，看不出差異，也無法比較各群組的相對特性。
# 建議將 R/F/M 轉為相對值（標準化）
# 這樣可以放在同一張圖比較「趨勢」，例如各群的高低特徵：

# Step 1：標準化（min-max）
# 對每個 customer_type（顧客類型）分群，計算 recency、frequency、monetary 的平均值
rfm_avg_scaled = rfm_df.groupby('customer_type')[['recency', 'frequency', 'monetary']].mean()

# 將平均值進行 min-max 標準化，使所有值轉換到 0~1 範圍，便於比較不同指標的相對大小
rfm_avg_scaled = (rfm_avg_scaled - rfm_avg_scaled.min()) / (rfm_avg_scaled.max() - rfm_avg_scaled.min())

# Step 2：整理資料
# Step 2：整理資料格式（長格式）
# 將每一群的 recency / frequency / monetary 標準化值轉為「長格式」，方便繪圖使用
rfm_avg_scaled = rfm_avg_scaled.reset_index().melt(
    id_vars='customer_type',           # 保留顧客分群名稱
    var_name='指標',                   # 原本的欄位名稱變成「指標」（recency、frequency、monetary）
    value_name='標準化值'               # 數值變成對應的標準化值
)

# 觀察各數值
print(rfm_avg_scaled)

# Step 3：畫圖
plt.figure(figsize=(10, 6))
sns.barplot(data=rfm_avg_scaled, x='指標', y='標準化值', hue='customer_type')
plt.title("各顧客群 R/F/M 平均值（標準化後）", fontsize=18)

# 將圖例放到右側（圖外）
plt.legend(title='顧客類型', bbox_to_anchor=(1.05, 1), loc='upper left', borderaxespad=0., fontsize=14)
plt.xticks(fontsize=16)  # 調整 x 軸字型
plt.yticks(fontsize=16)  # 調整 y 軸字型
plt.tight_layout()
plt.show()

#%%
# ===== 圖表 3：群體平均消費金額與總貢獻 =====
summary = rfm_df.groupby('customer_type').agg(
    平均消費金額=('monetary', 'mean'),
    顧客數量=('customer_id', 'count'),
    總貢獻=('monetary', 'sum')
).reset_index()

plt.figure(figsize=(10, 5))
sns.barplot(data=summary, x='customer_type', y='總貢獻')
plt.title("各群體總貢獻金額", fontsize=18)
plt.xticks(rotation=30, fontsize=16)
plt.yticks(fontsize=16)  # 調整 y 軸字型
plt.tight_layout()
plt.show()

# ===== 圖表 4：月別活動趨勢圖 =====
np.random.seed(1)
rfm_df['month'] = np.random.choice(pd.date_range('2025-01-01', '2025-10-01', freq='MS'), size=len(rfm_df))
monthly = rfm_df.groupby([rfm_df['month'].dt.to_period('M'), 'customer_type']).size().unstack(fill_value=0)
monthly.index = monthly.index.to_timestamp()

monthly.plot(figsize=(12, 6), marker='o')
plt.title("各顧客群的月別活動趨勢", fontsize=18)
plt.xlabel("月份", fontsize=16)
plt.ylabel("購買人次", fontsize=16)
plt.tight_layout()
plt.show()

