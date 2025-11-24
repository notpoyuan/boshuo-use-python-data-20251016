# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 2_5_01_IRQ.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd

df = pd.read_csv('demo_data_with_missing_outliers.csv')
df.info()       #顯示各欄位的資訊
df.describe()   #顯示數值型欄位的摘要
df['年齡'].describe()  #只顯示年齡欄的摘要

import pandas as pd  # 匯入 pandas 套件，用於資料處理

# 假設有一組一維數據，例如某商品的購買次數、顧客年齡等
# 注意：資料中最後一筆 100 明顯與其他數字差距過大，可能是「離群值」
data = pd.Series([25, 30, 28, 29, 27, 26, 100])  # 明顯 100 是異常值

# 計算 IQR（四分位距）
Q1 = data.quantile(0.25)       # 第 25 百分位數（第一四分位數）
Q3 = data.quantile(0.75)       # 第 75 百分位數（第三四分位數）
IQR = Q3 - Q1                  # IQR = Q3 - Q1，衡量資料分布範圍

# 計算離群值的上下界（使用 1.5 倍 IQR）
lower_bound = Q1 - 1.5 * IQR   # 下界，小於此值視為離群值
upper_bound = Q3 + 1.5 * IQR   # 上界，大於此值視為離群值

# 使用邏輯條件找出離群值
outliers = data[(data < lower_bound) | (data > upper_bound)]  # 找出不在上下界範圍內的值
print(outliers)  # 輸出離群值結果（這裡應該只會顯示 100）

#%%

import pandas as pd

data = {
    "客戶ID": ["C001", "C002", "C003", "C004", "C005", "C006", "C007", "C008", "C009", "C010", "C011", "C012"],
    "年齡": [28, 35, 999, 42, 31, 54, 39, 23, 45, 18, 41, 36],
    "購買次數": [5, 7, 2, 12, 999, 6, 8, 3, 5, 1, 4, 15],
    "消費金額": [2300, 3100, 1500, 5500, 2800, -800, 3900, 2000, 120000, 950, 2500, 3300]
}

df = pd.DataFrame(data)
print(df)

#%%
# 情境一：明顯錯誤的離群值，應刪除
# 刪除年齡超出合理範圍（例如小於18或大於100）的資料
df_copy = df.copy()  #使用副本操作
# 刪除年齡超出合理範圍（例如小於18或大於100）的資料
df_copy = df_copy[(df_copy['年齡'] >= 18) & (df_copy['年齡'] <= 100)]
print(df_copy)


#%%
# 情境二：極端值影響分析結果，建議「替換」
df_copy = df.copy()  #使用副本操作
print(df['購買次數'].describe())   #敘述統計摘要（可透過 describe() 觀察）
# 999 嚴重的拉高了購買平均次數
print(df_copy)

# 計算 IQR
Q1 = df['購買次數'].quantile(0.25)
Q3 = df['購買次數'].quantile(0.75)
IQR = Q3 - Q1

# 計算上下界
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

# 替換離群值（限制在上下界內）
df['購買次數'] = df['購買次數'].clip(lower, upper)
print(df['購買次數'].describe()) #重看平均數

