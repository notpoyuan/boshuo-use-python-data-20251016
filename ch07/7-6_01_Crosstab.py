# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 7-6_01_Crosstab.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import numpy as np
from datetime import datetime
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1：載入與檢查資料
# 讀取上一階段完成的資料檔案
df = pd.read_csv('RFM_data.csv')

df['order_date'] = pd.to_datetime(df['order_date'])
rfm = pd.read_csv('rfm_kmeans_segmented_customers.csv')


#%%


# 假設：
# rfm   →  RFM分析結果 (含Cluster欄位)
# df    →  原始交易資料

df_merged = df.merge(rfm[['customer_id', 'cluster']], on='customer_id', how='left')
print(df_merged)


# 分群 × 購買通路
# 分群 × 通路 次數表
channel_cluster_ct = pd.crosstab(df_merged['channel'], df_merged['cluster'])
print(channel_cluster_ct)


# 各通路內各群體的比例
channel_cluster_ratio = pd.crosstab(df_merged['channel'], 
                                    df_merged['cluster'], 
                                    normalize='index')  # 以列為基準做比例
print(channel_cluster_ratio)


# 二、分群 × 通路（熱力圖）
import seaborn as sns
import matplotlib.pyplot as plt

plt.figure(figsize=(6,4))
sns.heatmap(channel_cluster_ratio, annot=True, cmap="YlGnBu", fmt=".2f")
plt.title("分群 × 購買通路 比例熱力圖")
plt.xlabel("Cluster（分群編號）")
plt.ylabel("購買通路")
plt.show()

# 三、分群 × 商品品類（Crosstab）

# 同樣方式也可看不同群體購買的商品類別分布：

product_cluster_ratio = pd.crosstab(df_merged['product'], 
                                    df_merged['cluster'], 
                                    normalize='index')

sns.heatmap(product_cluster_ratio, annot=True, cmap="YlOrRd", fmt=".2f")
plt.title("分群 × 商品品類 比例熱力圖")
plt.xlabel("Cluster")
plt.ylabel("商品品類")
plt.show()

