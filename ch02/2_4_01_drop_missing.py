# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 2_4_01_drop_missing.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd

df = pd.read_csv('demo_data_with_missing_outliers.csv')
df.info()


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
