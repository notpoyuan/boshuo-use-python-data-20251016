# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 7-2_01_scoring.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd


# Step 1：載入與檢查資料
# 讀取上一階段完成的資料檔案
rfm = pd.read_csv('RFM.csv')

# 顯示前 5 筆資料，快速預覽欄位與內容
print(rfm.head())

# 顯示前 5 筆資料，快速預覽欄位與內容
print(rfm.dtypes)

# 使用cut
rfm['R_score'] = pd.cut(rfm['recency'], bins=5, labels=[5, 4, 3, 2, 1])
rfm['F_score'] = pd.cut(rfm['frequency'], bins=5, labels=[1, 2, 3, 4, 5])
rfm['M_score'] = pd.cut(rfm['monetary'], bins=5, labels=[1, 2, 3, 4, 5])
# 顯示結果
print(rfm.head())

#%%

# 使用qcut

# Step 1：載入與檢查資料
# 讀取上一階段完成的資料檔案
rfm = pd.read_csv('RFM.csv')

# ------------------------------------------
# Step 2：計算RFM分數
# ------------------------------------------

# R 分數（最近來的分數要高, labels需反序設定）
rfm['R_score'] = pd.qcut(rfm['recency'].rank(method='first'), q=5, labels=[5, 4, 3, 2, 1])

# F 分數（買得多分數高）
rfm['F_score'] = pd.qcut(rfm['frequency'], q=5, labels=[1, 2, 3, 4, 5])

# M 分數（花得多分數高）
rfm['M_score'] = pd.qcut(rfm['monetary'], q=5, labels=[1, 2, 3, 4, 5])

# 建立 RFM 組合欄位（字串）
rfm['RFM_Score'] = rfm['R_score'].astype(str) + rfm['F_score'].astype(str) + rfm['M_score'].astype(str)

# 顯示結果
print(rfm.head())

# 將 RFM 分數存檔
rfm.to_csv('rfm_scoring.csv', index=False, encoding='utf-8-sig')
