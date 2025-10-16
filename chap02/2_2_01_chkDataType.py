# -*- coding: utf-8 -*-
"""

@author: user2
"""
# 查看資料型別的兩大利器：.dtypes與.info()
## .dtypes：資料型別快查工具
### 匯入 pandas 套件，並以 pd 作為簡寫別名
import pandas as pd

### 使用 pandas 讀取名為 'demo_data_with_missing_outliers.csv' 的 CSV 檔案，
### 並將資料存入名為 df 的 DataFrame 物件中
df = pd.read_csv('demo_data_with_missing_outliers.csv')

# 印出 df 中每個欄位的資料型態（dtype），例如 int64、float64、object 等
print(df.dtypes)

# 查看某個欄位的型別
print(df['居住地'].dtype)


# 將教育程度轉為類別型（可節省記憶體，並加快某些運算）
df['居住地'] = df['居住地'].astype('category')
# 檢查轉型後結果
print(df.dtypes)

#%%
# 呼叫 DataFrame 的 .info() 方法
# 用來顯示資料表的基本結構資訊
df.info()

df['促銷渠道'].apply(type).value_counts()

#%%
# .apply(type) 【查看每筆資料的實際型別】
df['促銷渠道'].apply(type).value_counts()
