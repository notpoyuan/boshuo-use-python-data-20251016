# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 8-4_01_rule_support.py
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

#%%

# 高信賴度（信心推薦）
itemSets = raw_data[raw_data['confidence'] >= 0.6]
print(itemSets)

#%%


# 作為推薦系統的核心邏輯
# 模擬購物車內容（用戶已放入的商品）
shopping_cart = {'雞肉便當', '蔬食捲餅'}

# 設定推薦門檻
min_confidence = 0.6

# 篩選符合條件的高信賴度規則
filtered_rules = rules[rules['confidence'] >= min_confidence]
print(filtered_rules)
# 建立推薦清單
recommendations = set()

# 逐條規則檢查：若 antecedents ⊆ 購物車，則推薦 consequents
for _, row in filtered_rules.iterrows():
    antecedents = row['antecedents']
    consequents = row['consequents']
    
    # 若購物車中包含該 antecedent 的所有商品
    if antecedents.issubset(shopping_cart):
        # 推薦尚未在購物車內的商品
        recommended_items = consequents - shopping_cart
        recommendations.update(recommended_items)

# 顯示推薦結果
if recommendations:
    print("根據購物車內容，推薦加購商品：", recommendations)
else:
    print("目前無符合條件的推薦商品")




