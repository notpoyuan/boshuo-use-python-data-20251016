# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 7-1_01_RFM.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd


# Step 0：載入與檢查資料
# 讀取資料
df = pd.read_csv('RFM_data_realistic.csv')

# 顯示前 5 筆資料，快速預覽欄位與內容
print(df.head())

# 顯示前 5 筆資料，快速預覽欄位與內容
print(df.dtypes)


# ------------------------------------------
# Step ：轉換日期格式
# ------------------------------------------

# 將「order_date」欄位轉換為 datetime 格式，以便進行時間計算
df['order_date'] = pd.to_datetime(df['order_date']).dt.floor('D')
# 顯示前 5 筆資料的「order_date」欄位，確認轉換結果
print(df['order_date'].head())

# 檢查「order_date」欄位的資料型別，確認是否已成功轉為 datetime 格式
print(df['order_date'].dtypes)

# ------------------------------------------
# Step ：設定分析基準日（今天）
# ------------------------------------------

today = pd.to_datetime('2025-10-01')

# ------------------------------------------
# Step ：計算 RFM 三個指標：
# ------------------------------------------
# 計算 RFM 三個指標：Recency（最近一次購買距離今天的天數）、
# Frequency（購買次數）、Monetary（金額總和）


rfm_all_orders = df.groupby('customer_id').agg(
    
    # Recency（近期性）：
    # 對每位顧客，找出最後一次購買日（x.max()），
    # 然後用「今天 - 最近一次購買日」計算出距離的天數
    recency=('order_date', lambda x: (today - x.max()).days),

    # Frequency（購買頻率）：
    # 計算每位顧客總共出現幾筆交易紀錄（就是購買次數）
    frequency=('order_date', 'count'),

    # Monetary（金額總和）：
    # 對每位顧客，加總所有交易的金額
    monetary=('amount', 'sum')

# 結果轉成一般 DataFrame 格式，重設 index
).reset_index()
print(rfm_all_orders)

# 方法2：Frequency 計算每一天下單一次（一天多筆只算一次）
rfm_one_per_day = df.groupby('customer_id').agg(
    recency=('order_date', lambda x: (today - x.max()).days),
    frequency=('order_date', lambda x: x.dt.date.nunique()),  # 每天算一次
    monetary=('amount', 'sum')
).reset_index()

print(rfm_one_per_day)

rfm_one_per_day.to_csv('RFM.csv', index=False, encoding='utf-8-sig')
print("檔案已輸出：RFM.csv")


