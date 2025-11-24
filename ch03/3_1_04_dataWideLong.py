# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 3_1_04_dataWideLong.py
作者: PoYuan Cheng
==================================================
"""
import pandas as pd

# 寬格式（Wide-form）
data = {
    '顧客': ['A', 'B', 'C'],
    '產品飲料金額': [100, 200, 300],
    '產品蛋餅金額': [150, 250, 350]
}
df = pd.DataFrame(data)
print(df)

# 從寬格式轉換為長格式（melt）
df_long = pd.melt(df, id_vars=['顧客'], value_vars=['產品A金額', '產品B金額'], 
                  var_name='產品', value_name='金額')
print(df_long)
df_long.to_csv('bb.csv', index=False, encoding='utf-8-sig')

#%%
# 長格式（Long-form）資料
data = {
    '顧客': ['A', 'A', 'B', 'B', 'C', 'C'],
    '產品': ['飲料', '蛋餅', '飲料', '蛋餅', '飲料', '蛋餅'],
    '金額': [100, 150, 200, 250, 300, 350]
}
df = pd.DataFrame(data)
print(df)
df.to_csv('aa.csv',  encoding='utf-8-sig')


# 從長格式轉換為寬格式（pivot）
df_wide = df.pivot_table(index='顧客', columns='產品', values='金額', aggfunc='sum')
print(df_wide)
df_wide.to_csv('bb.csv',  encoding='utf-8-sig')


