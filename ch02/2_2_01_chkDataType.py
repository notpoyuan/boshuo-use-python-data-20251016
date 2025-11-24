# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 2_2_01_chkDataType.py
作者: PoYuan Cheng
==================================================
"""
# 查看資料型別的兩大利器：.dtypes與.info()
#%%
## .dtypes：資料型別快查工具
### 匯入 pandas 套件，並以 pd 作為簡寫別名
import pandas as pd

# 讀取CSV檔案並建立DataFrame物件
df = pd.read_csv('demo_data_with_missing_outliers.csv')

# 印出所有欄位的資料型態
print(df.dtypes)

# 查詢特定欄位的型別，例如「居住地」
print(df['居住地'].dtype)

#%%
## .info()：快速掌握欄位概況與缺值狀況
## 用來顯示資料表的基本結構資訊
df.info()

#%%

## 判斷欄位的真實型別：釐清混亂資料的關鍵一步
## 檢查每筆資料的實際型別：.apply(type)
df['促銷渠道'].apply(type).value_counts()

## 使用.astype()轉換資料型別
# 將「促銷渠道」轉為類別型
df['促銷渠道'] = df['促銷渠道'].astype('category')

## 檢查轉型後結果
df['促銷渠道'].apply(type).value_counts()
print(df.dtypes)

# 你可以用以下方式驗證缺值仍存在：
df['促銷渠道'].isna().sum()


df['促銷渠道'].cat.categories
df['促銷渠道'].value_counts(dropna=False)
#%%
# .apply(type) 【查看每筆資料的實際型別】
df['促銷渠道'].apply(type).value_counts()
df['促銷渠道'].isna().sum()
