# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 8-4_02_rule_lift.py
作者: PoYuan Cheng
==================================================
"""

# 安裝 mlxtend 套件（Machine Learning Extensions），這是 Python 做 Apriori 分析最常用的工具之一。
# !pip install mlxtend

import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
import ast  # Python 內建模組，用來把字串安全地轉成 list

# Step 1：載入與檢查資料
# 讀取資料，這是先前產生的規則
rules = pd.read_csv('apriori_rules.csv')
print(rules.head())

# 還原規則
# 重新使用 eval() 或 ast.literal_eval() 把文字轉回集合結構
# 安全使用 eval，前提是 CSV 的內容沒問題
rules['antecedents'] = rules['antecedents'].apply(lambda x: eval(x) if isinstance(x, str) else x)
rules['consequents'] = rules['consequents'].apply(lambda x: eval(x) if isinstance(x, str) else x)

# 顯示前 5 筆資料，快速預覽欄位與內容
print(rules.head())
print(rules.columns)

# 挑選常用的欄位
raw_data =rules[['antecedents', 'consequents', 'support', 'confidence', 'lift']]

# 顯示前 5 筆資料，快速預覽欄位與內容
print(raw_data.head())
print(raw_data.columns)


# 強關聯（不是巧合）
itemSets = raw_data[raw_data['lift'] >= 1.5]
print(itemSets)

#%%


# 主動的查找使用者的購物中，找出關聯強度最高的推薦商品
# 假設用戶購物車中已有商品
user_cart = {'鮮果優格'}

# 從關聯規則中篩選出 antecedents ⊆ user_cart 的規則
candidate_rules = rules[rules['antecedents'].apply(lambda x: x.issubset(user_cart))]

# 按 lift 排序，挑出最有價值的推薦
top_recommendations = candidate_rules.sort_values(by='lift', ascending=False).head(3)

# 顯示推薦
for _, row in top_recommendations.iterrows():
    print(f"推薦商品：{', '.join(row['consequents'])}（因為你選了 {', '.join(row['antecedents'])}）")
    print(f"信賴度：{row['confidence']:.2f}，Lift：{row['lift']:.2f}")







