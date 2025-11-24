# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 8-5_01_fp-growth.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
import ast

# Step 0：載入與預處理資料
basket_df = pd.read_csv('basket_data.csv')
basket_df['product'] = basket_df['product'].apply(ast.literal_eval)

# Step 1：轉換成 one-hot 編碼格式
transactions = basket_df['product']
te = TransactionEncoder()
te_array = te.fit(transactions).transform(transactions)
df_encoded = pd.DataFrame(te_array, columns=te.columns_)

# Step 2：使用 FP-Growth 找出高頻項集
from mlxtend.frequent_patterns import fpgrowth  # ← 改這裡！

frequent_itemsets = fpgrowth(df_encoded, min_support=0.2, use_colnames=True)  # ← 改這裡！
print(frequent_itemsets)

# Step 3：產出關聯規則（同 Apriori）
from mlxtend.frequent_patterns import association_rules

rules = association_rules(frequent_itemsets, metric='lift', min_threshold=1)
print(rules[['antecedents', 'consequents', 'support', 'confidence', 'lift']])

# Step 4：（可選）匯出結果
rules.to_csv("fpgrowth_rules.csv", index=False, encoding='utf-8-sig')
