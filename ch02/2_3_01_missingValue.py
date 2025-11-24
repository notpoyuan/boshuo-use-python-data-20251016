# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 2_3_01_missingValue.py
作者: PoYuan Cheng
==================================================
"""

# 匯入 pandas 套件，並以 pd 作為簡寫別名
import pandas as pd

df = pd.read_csv('demo_data_with_missing_outliers.csv')

# 呼叫 DataFrame 的 .info() 方法
# 初步的觀察資料表的基本結構資訊
df.info()

#%%

## .isnull().any()—哪些欄位有缺值？
# 使用.isnull().any()——哪些欄位「有缺失」？
# df.isnull()：回傳一個布林值的 DataFrame，缺失的地方是 True
# .any() 在每一欄(column)中，看是否有任何一個值是 True（也就是有缺值）。
df.isnull().any()

# .isnull() 與 .sum() —— 找出每個欄位有多少缺失值
# .sum()：把每一欄的 True 加總起來（也就是缺失的數量）
df.isnull().sum()

# 使用.isnull().mean()——缺失比例（不是數量，而是比例）
# .mean()對每一欄的布林值取平均值，等於計算該欄有多少比例是缺失的
df.isnull().mean()

#%%
# !pip install missingno
import missingno as msno
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['Microsoft JhengHei']  # 微軟正黑體
plt.rcParams['axes.unicode_minus'] = False  # 正確顯示負號

# 設定圖表大小（單位是吋），這裡是 12 x 6
plt.figure(figsize=(12, 6))
ax = msno.bar(df)

plt.title("各欄位缺失值數量", fontsize=40)

# 直接調整軸的字體大小
ax.tick_params(axis='x', labelsize=40)
ax.tick_params(axis='y', labelsize=40)

plt.show()


