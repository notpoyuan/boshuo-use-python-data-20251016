# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 2_4_02_fill_missing.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd

df = pd.read_csv('demo_data_with_missing_outliers.csv')
df.info()

#%%

# 建立一個 test_df 的複本，避免動到原始 df
test_df = df.copy()
test_df.info()

# 印出「年齡」欄的平均數（未排除 NaN）
print(test_df['年齡'].mean())

# 印出「年齡」欄的平均數（未排除 NaN）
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



