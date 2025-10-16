# -*- coding: utf-8 -*-
"""
@author: user2
"""

import pandas as pd

# 使用 pandas 讀取名為 'demo_data_with_missing_outliers.csv' 的 CSV 檔案，
# 並將資料存入名為 df 的 DataFrame 物件中
df = pd.read_csv('demo_data_with_missing_outliers.csv')

# 呼叫 DataFrame 的 .info() 方法
# 初步的觀察資料表的基本結構資訊
df.info()

# 先檢查資料

# 使用.isnull().any()——哪些欄位「有缺失」？
# df.isnull()：回傳一個布林值的 DataFrame，缺失的地方是 True
# .any() 在每一欄(column)中，看是否有任何一個值是 True（也就是有缺值）。
df.isnull().any()

# .isnull() 與 .sum() —— 找出每個欄位有多少缺失值
# df.isnull()：回傳一個布林值的 DataFrame，缺失的地方是 True
# .sum()：把每一欄的 True 加總起來（也就是缺失的數量）
df.isnull().sum()

# 使用.isnull().mean()——缺失比例（不是數量，而是比例）
# .mean()對每一欄的布林值取平均值，等於計算該欄有多少比例是缺失的
df.isnull().mean()

#%%
# 刪除缺失值
# 建立一個 test_df 的複本，避免動到原始 df
test_df = df.copy()

# 查看目前 test_df 的結構與缺失情況（列數、欄位數、非空值筆數）
test_df.info()

# 1. 刪除所有含有任何缺失值的「列」，並回傳一個新的 DataFrame
df_cleaned = test_df.dropna()
# 查看清理後的資料結構（缺失列已被移除）
df_cleaned.info()


# 2. 刪除有缺失值的欄（column），但不會儲存回原資料（需另存變數才會有效果）
test_df = df.copy()   #重新取得複本
df_cleaned = test_df.dropna(axis=1)
df_cleaned.info()

# 3. 只刪除全為缺失值的列（通常少見，適用於清理空白行）
test_df = df.copy()   #重新取得複本
df_cleaned = test_df.dropna(how='all')
df_cleaned.info()

# 4. 僅考慮「年齡」與「購買金額」兩欄，若這兩欄任一為 NaN 就刪除該列
test_df = df.copy()   #重新取得複本
df_cleaned = test_df.dropna(subset=['年齡','購買金額'])
df_cleaned.info()

# 5. 至少要有 7 個欄位有值，否則刪除該列（適合在欄數多時使用）
test_df = df.copy()   #重新取得複本
df_cleaned = test_df.dropna(thresh=7)
df_cleaned.info()

# 6. 直接在原始資料 test_df 上進行刪除（inplace=True 不會回傳新 DataFrame）
# 請小心使用
test_df = df.copy()   #重新取得複本
test_df.dropna(inplace=True)

#%%

# 建立一個 test_df 的複本，避免動到原始 df
test_df = df.copy()
test_df.info()

# 印出「年齡」欄的平均數（排除 NaN）
print(test_df['年齡'].mean())

# 印出「年齡」欄的平均數（排除 NaN）
print(test_df['年齡'].median())

# 取得「促銷渠道」欄的眾數（可能會有多個）
test_df['促銷渠道'].mode()  

# 取出「促銷渠道」欄的第一個眾數
print(test_df['促銷渠道'].mode()[0])  #第一個值


# 將「年齡」欄位的缺失值填補為固定值 18（自訂）
test_df = df.copy()  # 建立一個 test_df 的複本，避免動到原始 df
print(test_df["年齡"].mean())   # 填補前
test_df["年齡"] = test_df["年齡"].fillna(18)
print(test_df["年齡"].mean())   # 填補後

# 將「促銷渠道」欄位的缺失值補為 '未知'（固定文字值，常見於類別型欄位）
test_df = df.copy()
print(test_df["促銷渠道"].isnull().sum())   # 填補前空值的個數
test_df["促銷渠道"] = test_df["促銷渠道"].fillna('未知')
print(test_df["促銷渠道"].isnull().sum())   # 填補前空值的個數

# 再次將「年齡」欄的缺失值（若還有）補上平均數（避免遺漏）
test_df = df.copy()
print(test_df["年齡"].mean())   # 填補前的年齡平均
test_df['年齡'] = test_df['年齡'].fillna(test_df['年齡'].mean())
print(test_df["年齡"].mean())   # 填補後的年齡平均

# 將「收入」欄位的缺失值補為中位數（較能抵抗極端值影響）
test_df = df.copy()
print(test_df["購買金額"].mean())   # 填補前的購買金額平均
test_df['購買金額'] = test_df['購買金額'].fillna(test_df['購買金額'].median())
print(test_df["購買金額"].mean())   # 填補前的購買金額平均

# 將「性別」欄的缺失值補為眾數（最常出現的類別）
test_df = df.copy()
print(test_df["促銷渠道"].isnull().sum())   # 填補前空值的個數
test_df['促銷渠道'] = test_df['促銷渠道'].fillna(test_df['促銷渠道'].mode()[0])
print(test_df['促銷渠道'].mode()[0])   #那種促銷渠道出現最多次
print(test_df["促銷渠道"].isnull().sum())   # 填補後空值的個數

# 使用前一筆有效值來補「購買日期」的缺失（前向填補，適用於時序資料）
test_df = df.copy()
print(test_df["購買日期"].isnull().sum())   # 填補前空值的個數
test_df['購買日期'] = test_df['購買日期'].ffill()
print(test_df["購買日期"].isnull().sum())   # 填補前空值的個數

#%%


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




