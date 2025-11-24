# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 8-3_03_association_rules.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
import ast  # Python 內建模組，用來把字串安全地轉成 list

# Step 0：載入與檢查資料
# 讀取資料
basket_df = pd.read_csv('basket_data.csv')
basket_df['product'] = basket_df['product'].apply(ast.literal_eval)
transactions = basket_df['product']  # 例如：['牛奶', '麵包']
te = TransactionEncoder()
te_array = te.fit(transactions).transform(transactions)
df_encoded = pd.DataFrame(te_array, columns=te.columns_)


# Step 2：使用 Apriori 找出高頻項集
from mlxtend.frequent_patterns import apriori
frequent_itemsets = apriori(df_encoded, min_support=0.2, use_colnames=True)


# Step 3：產出關聯規則（含 Support, Confidence, Lift）
from mlxtend.frequent_patterns import association_rules


#%%
## 範例1：以Lift為依據產出關聯規則
## 只保留 lift >= 1 的正關聯組合
rules = association_rules(frequent_itemsets, metric='lift', min_threshold=1)

# 選擇常用欄位輸出
print(rules[['antecedents', 'consequents', 'support', 'confidence', 'lift']])

#%%

# # 範例2：改用Confidence過濾
rules = association_rules(frequent_itemsets, metric='confidence', min_threshold=0.6)
print(rules[['antecedents', 'consequents', 'support', 'confidence', 'lift']])

## 延伸練習：排序關聯規則
## 按 lift 從高到低排序，觀察最強關聯
rules.sort_values(by='lift', ascending=False).head(5)
print(rules[['antecedents', 'consequents', 'support', 'confidence', 'lift']])




