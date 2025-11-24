# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 5-2-01_corr.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd


# 讀取 CSV 檔案到 DataFrame，檔案名稱為 'rel_data.csv'
df = pd.read_csv("rel_data.csv")
df.columns

# 印出 DataFrame 的所有欄位名稱，方便確認欄位有哪些
print(df.columns)

# 計算並印出 'Ad_Spend'（廣告花費）與 'Click_Through_Rate'（點擊率）兩個欄位的皮爾森相關係數
corr = df[['Ad_Spend', 'Click_Through_Rate']].corr()
print(corr)

# 計算並回傳 'Ad_Spend'（廣告花費）、'Click_Through_Rate'（點擊率）、'Conversion_Rate'（轉換率）三個欄位之間的皮爾森相關係數矩陣
corr = df[['Ad_Spend', 'Click_Through_Rate', 'Conversion_Rate']].corr()
print(corr)
