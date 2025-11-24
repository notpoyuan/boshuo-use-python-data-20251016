# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 8-3_01_apriori_analysis.py
作者: PoYuan Cheng
==================================================
"""

# 安裝 mlxtend 套件（Machine Learning Extensions），這是 Python 做 Apriori 分析最常用的工具之一。
# !pip install mlxtend

import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
import ast  # Python 內建模組，用來把字串安全地轉成 list

# Step 0：載入與檢查資料
# 讀取資料
basket_df = pd.read_csv('basket_data.csv')

# 顯示product資料，快速預覽欄位與內容
print(basket_df['product'])

# 將字串格式的商品清單轉為 Python list
# 請注意，這個步驟很重要
basket_df['product'] = basket_df['product'].apply(ast.literal_eval)
print(basket_df['product'])

#%%
# Step 1：轉換為 one-hot 編碼格式（Apriori 要求格式）

# 從 basket_df 中取出 'product' 欄位（每筆為一個 list，表示該筆交易買了哪些商品）
transactions = basket_df['product']  # 例如：['牛奶', '麵包']
# print(transactions)  # 觀察資料

# 初始化 TransactionEncoder，這是 mlxtend 套件中的編碼器
# 專門用來把「商品清單（list）」轉換為「布林矩陣」
te = TransactionEncoder()

# 對商品清單進行 fit 與 transform：
# - fit：找出所有出現過的商品，建立欄位名稱
# - transform：針對每筆交易，產生該商品是否有被購買（True/False）的布林值矩陣
# 最終產生一個 numpy array，每列代表一筆交易，每欄代表一個商品
te_array = te.fit(transactions).transform(transactions)
# print(te_array)  # 觀察資料

# 把剛剛的 numpy array 轉成 pandas DataFrame，方便後續分析
# 欄位名稱會是商品名稱，值是 True/False（是否有購買）
df_encoded = pd.DataFrame(te_array, columns=te.columns_)

# 顯示 one-hot 編碼後的前幾筆資料，確認轉換是否成功
print(df_encoded.head())  # 觀察資料

# === 範例輸出可能如下 ===
# 牛奶   麵包   蛋   豆漿
# True  True  False False
# True  False True  False
# False False True  True

#%%

# Step 2：使用 Apriori 找出高頻項集
from mlxtend.frequent_patterns import apriori

# 最小支持度可以依據資料大小調整，這裡設定為 0.2（表示出現在至少 20% 的交易中）
frequent_itemsets = apriori(df_encoded, min_support=0.2, use_colnames=True)
print(frequent_itemsets)


# # 補充：你可以這樣玩
# # 試不同門檻值觀察結果數量
# for s in [0.3, 0.2, 0.1, 0.05]:
#     result = apriori(df_encoded, min_support=s, use_colnames=True)
#     print(f"min_support = {s} → 發現 {len(result)} 組合")

# 顯示高頻項集結果
# print(frequent_itemsets)  # 觀察資料

#%%
# Step 3：產出關聯規則（含 Support, Confidence, Lift）
from mlxtend.frequent_patterns import association_rules


# 產出關聯規則，metric='lift' 表示以提升度為依據，最小門檻設為 1（只留下正關聯）
rules = association_rules(frequent_itemsets, metric='lift', min_threshold=1)

# 選擇常用欄位輸出
print(rules[['antecedents', 'consequents', 'support', 'confidence', 'lift']])



# （可選）匯出結果成 CSV
rules.to_csv("apriori_rules.csv", index=False, encoding='utf-8-sig')






