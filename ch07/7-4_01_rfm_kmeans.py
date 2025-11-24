# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 7-4_01_rfm_kmeans.py
作者: PoYuan Cheng
==================================================
"""

# 1. 匯入套件
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler


# 步驟 1：準備與標準化資料
# 讀取上一階段完成的資料檔案
rfm_df = pd.read_csv('RFM.csv')

# 顯示前 5 筆資料，快速預覽欄位與內容
print(rfm_df.head())


# 準備資料：選擇 R, F, M 欄位
# 這些欄位是KMeane建模所需的欄位，可擴充
rfm_data = rfm_df[['recency', 'frequency', 'monetary']]

# 標準化數據
# 建立標準化工具（StandardScaler 會將資料轉換為平均值為 0、標準差為 1 的標準常態分布）
scaler = StandardScaler()

# 使用標準化工具來「學習 RFM 資料的平均與標準差」，並同時進行轉換
# fit_transform = fit (訓練資料) + transform (標準化資料)
rfm_scaled = scaler.fit_transform(rfm_data)

# 步驟 3：使用 Elbow Method 找出最佳群數
# 記錄每個 K 值對應的 SSE（Sum of Squared Errors，平方誤差總和）
sse = []
K_range = range(1, 11)  # 通常測試 K=1 到 10

# 針對不同的 K 值執行 KMeans 並記錄每個模型的 SSE
for k in K_range:
    kmeans = KMeans(n_clusters=k, random_state=42)
    kmeans.fit(rfm_scaled)
    sse.append(kmeans.inertia_)  # inertia_ 代表每個樣本到最近中心的平方距離總和
# !pip install kneed
# 如無kneed套件，需安裝
from kneed import KneeLocator

# 使用 KneeLocator 自動偵測 "肘部" 位置 (Elbow Point)
kl = KneeLocator(K_range, sse, curve="convex", direction="decreasing")
best_k = kl.elbow
print(best_k)   # 輸出最佳分群數


# 步驟 4：依最佳群數重新建立模型
# 建立 KMeans 模型，設定要分成 best_k 群（n_clusters=best_k）
# random_state 設定亂數種子，確保每次執行結果一致（重現性）
kmeans = KMeans(n_clusters=best_k, random_state=42)

# 對標準化後的 RFM 資料進行分群，並將每位顧客的群組標籤存入 rfm_df 的新欄位 'cluster'
# fit_predict() 表示：先訓練模型（fit），再將每筆資料指派到一個群（predict）
rfm_df['cluster'] = kmeans.fit_predict(rfm_scaled)


# 步驟 5：觀察與解讀各群特徵
# 依照群組編號分群，觀察每群的 RFM 平均值（可看出每群的顧客樣貌）
cluster_summary = rfm_df.groupby('cluster')[['recency', 'frequency', 'monetary']].mean().round(1)

print("各群組的 RFM 平均值：")
print(cluster_summary)

# 6-2. 加上每群人數（了解佔比）
# 每群的顧客數量
cluster_counts = rfm_df['cluster'].value_counts().sort_index()

# 合併進群組特徵表
cluster_summary['count'] = cluster_counts

# 顯示結果
print("各群組顧客輪廓與人數：")
print(cluster_summary)

#%%
'''
7-4-3案例—鮮食日常的數據行銷進化術
「鮮食日常」行銷團隊已運用 RFM 模型進行初步顧客分群，實現精準行銷。
為了更進一步提升顧客洞察，他們在 RFM 基礎上導入KMeans分群演算法，
使客戶分群更加自動化、動態化與精準化

'''

# Step6：建立分群名稱並輸出結果
cluster_name_map = {
    0: '頂級忠誠客群',
    1: '流失客群',
    2: '成長潛力客群'
}

# 將群組名稱（文字）加入到原始資料中，對應每位顧客的分群結果
# rfm_df['cluster'] 是數字編號，透過 map() 將其轉換成 cluster_name_map 對應的文字名稱
# 這樣 rfm_df 就多了一欄 cluster_name，方便後續觀察或報表輸出。
rfm_df['cluster_name'] = rfm_df['cluster'].map(cluster_name_map)

# 顯示前幾筆確認一下
print(rfm_df[['customer_id', 'cluster', 'cluster_name']].head())


# 依照 cluster_name 群組逐一過濾並輸出成不同的 CSV 檔案
for name, group in rfm_df.groupby('cluster_name'):
    # 將中文群組名稱轉為英文檔案名稱，避免檔名不相容（可依需要保留中文）
    filename = f"customers_{name}.csv"
    
    # 儲存該群組名單
    group.to_csv(filename, index=False, encoding='utf-8-sig')
    print(f"已輸出：{filename}")

# 將包含分群結果的資料匯出為 CSV 檔案
# index=False 表示不要匯出索引欄位；encoding='utf-8-sig' 可以避免中文亂碼（特別是用 Excel 開啟時）
rfm_df.to_csv('rfm_kmeans_segmented_customers.csv', index=False, encoding='utf-8-sig')

print("已成功輸出分群結果至 rfm_kmeans_segmented_customers.csv")
