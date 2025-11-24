# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 8-1_01_data_preprocessing.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd


# Step 1：載入與檢查資料
# 讀取資料
df = pd.read_csv('transaction_data.csv')

# 顯示前 5 筆資料，快速預覽欄位與內容
print(df.head())
print(df.columns)


# Step 2：依訂單編號 groupby，將商品合併成清單
# 假設 'transaction_id' 是每筆訂單的編號（交易編號）
# 'product' 是每項商品的名稱欄位

# 將原始資料 df 按照交易編號（transaction_id）分組，
# 再將同一筆交易中的商品名稱收集成一個清單（list）
basket_df = df.groupby('transaction_id')['product'].apply(list).reset_index()
print(basket_df.head())


# Step 2：將資料存檔，供往後的分析用
basket_df.to_csv('basket_data.csv', index=False, encoding='utf-8-sig')


