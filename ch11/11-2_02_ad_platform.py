# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 11-2_02_ad_platform.py
作者: PoYuan Cheng
==================================================
"""

# 1. 匯入套件
import pandas as pd

# 1. 載入資料
df = pd.read_csv('ad_performance_data.csv')
df.columns


# 如果你想針對「不同平台」、「裝置類型」或「受眾族群」來比較這些指標，可以加上 groupby() 聚合分析，例如：

df_grouped = df.groupby('platform').agg({
    'impressions': 'sum',
    'clicks': 'sum',
    'conversions': 'sum',
    'ad_cost': 'sum',
    'revenue': 'sum'
}).reset_index()
print(df_grouped)



df_grouped['CTR'] = df_grouped['clicks'] / df_grouped['impressions'] * 100
df_grouped['CPC'] = df_grouped['ad_cost'] / df_grouped['clicks']
df_grouped['CPA'] = df_grouped['ad_cost'] / df_grouped['conversions']
df_grouped['ROI'] = (df_grouped['revenue'] - df_grouped['ad_cost']) / df_grouped['ad_cost'] * 100

# 為了確保不會出現錯誤（如點擊數或轉換數為 0），可以再加上例外處理：
df_grouped.replace([float('inf'), -float('inf')], pd.NA, inplace=True)
df_grouped.fillna(0, inplace=True)


# 顯示前幾筆計算結果
print(df_grouped[['CTR', 'CPC','CPA','ROI' ]])


