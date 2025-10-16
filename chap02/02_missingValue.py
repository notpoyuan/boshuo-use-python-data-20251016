# -*- coding: utf-8 -*-
"""

@author: user2
"""

# 匯入 pandas 套件，並以 pd 作為簡寫別名
import pandas as pd

# 使用 pandas 讀取名為 'demo_data_with_missing_outliers.csv' 的 CSV 檔案，
# 並將資料存入名為 df 的 DataFrame 物件中
df = pd.read_csv('demo_data_with_missing_outliers.csv')

# 呼叫 DataFrame 的 .info() 方法
# 初步的觀察資料表的基本結構資訊
df.info()

#%%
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




