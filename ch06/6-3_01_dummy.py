# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 6-3_01_dummy.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd

# Step 1：載入與檢查資料
# 讀取資料
df = pd.read_csv('ideal_coffeeShop_data.csv')

# 確認欄位與資料
print(df.head())
print(df.dtypes)



# 將原始資料 df 中的 'membership' 類別欄位，進行 One-Hot Encoding（虛擬變數轉換）
# 並刪除第一個類別以避免 Dummy Variable Trap，轉換後的變數型別為 int（整數）
df_encoded = pd.get_dummies(
    df,                          # 原始資料集
    columns=['membership'],     # 指定要轉換的類別欄位（可同時處理多個）
    drop_first=True,            # 刪除第一類別作為基準（避免虛擬變數陷阱 / 多重共線性）
    dtype=int                   # 將新欄位的型別設為 int（預設是 uint8，但部分模型/工具可能較偏好 int）
)


# 確認欄位與資料
print(df_encoded.head())
print(df_encoded.dtypes)


