# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 8-3_02_apriori.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
import ast  # Python 內建模組，用來把字串安全地轉成 list

# Step 0：載入與檢查資料
basket_df = pd.read_csv('basket_data.csv')
basket_df['product'] = basket_df['product'].apply(ast.literal_eval)

# Step 1：轉換為 one-hot 編碼格式（Apriori 要求格式）
transactions = basket_df['product']  # 例如：['牛奶', '麵包']
te = TransactionEncoder()
te_array = te.fit(transactions).transform(transactions)
df_encoded = pd.DataFrame(te_array, columns=te.columns_)


# Step 2：使用 Apriori 找出高頻項集
from mlxtend.frequent_patterns import apriori

# 最小支持度可以依據資料大小調整，這裡設定為 0.2（表示出現在至少 20% 的交易中）
frequent_itemsets = apriori(df_encoded, min_support=0.2, use_colnames=True)
print(frequent_itemsets)  # 觀察資料

#%%

# # 只找出最多 2 個商品的高頻組合
frequent_itemsets = apriori(df_encoded, min_support=0.2, use_colnames=True, max_len=2)
print(frequent_itemsets)  # 觀察資料

# # 範例：開啟進度輸出
frequent_itemsets = apriori(df_encoded, min_support=0.1, use_colnames=True, verbose=1)

# # 範例：啟用低記憶體模式
frequent_itemsets = apriori(df_encoded, min_support=0.05, use_colnames=True, low_memory=True)


# # 補充：你可以這樣玩
# # 試不同門檻值觀察結果數量
for s in [0.3, 0.2, 0.1, 0.05]:
    result = apriori(df_encoded, min_support=s, use_colnames=True)
    print(f"min_support = {s} → 發現 {len(result)} 組合")






