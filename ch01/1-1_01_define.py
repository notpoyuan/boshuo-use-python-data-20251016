# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 1-1_01_define.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd

# 建立範例資料
data = {
    'customer_id': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'total_amount': [1200, 300, 450, 800, 1500, 200, 600, 950, 400, 700],
    'num_orders': [3, 1, 2, 4, 5, 1, 2, 3, 1, 2]
}

df = pd.DataFrame(data)

#%%
# Step 1：釐清問題與定義目標
# 在分析之前，首要任務是搞清楚「我們要解決的到底是什麼問題？」
# 檢視欄位與資料
print(df.head())
print(df.info())

#%%
# Step 2：確認目標
# 確定問題後，要設定明確、可衡量的目標（KPI）。

# 計算顧客單次平均消費金額
df['avg_purchase'] = df['total_amount'] / df['num_orders']

# 篩選高價值顧客群
high_value_customers = df[df['avg_purchase'] > 300]
print(high_value_customers)
print(high_value_customers.describe())


#%%
# Step 3：擬定分析計畫
# 明確目標後，接下來要設計分析計畫，包括資料來源、分析方法與預期結果。
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# 選擇分析欄位
X = df[['avg_purchase', 'num_orders']]

# 標準化
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# K-Means 分群
kmeans = KMeans(n_clusters=3, random_state=42)
#新增顧客分群欄位 cluster
df['cluster'] = kmeans.fit_predict(X_scaled)
print(df)

#%%
# Step 4：資料處理與分析
# 這是分析的核心階段，包括資料清理、轉換、探索與模型建立。
import seaborn as sns
import matplotlib.pyplot as plt

# 箱型圖檢視各群平均消費
sns.boxplot(x='cluster', y='avg_purchase', data=df)
plt.show()

# 分群特徵摘要
group_summary = df.groupby('cluster')[['avg_purchase', 'num_orders']].mean()
print(group_summary)
