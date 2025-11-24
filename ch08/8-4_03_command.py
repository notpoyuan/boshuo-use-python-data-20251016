# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 8-4_03_command.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd

# 讀取事先產出的關聯規則
rules = pd.read_csv("apriori_rules.csv")

# 還原集合格式（若 CSV 內為文字）
rules['antecedents'] = rules['antecedents'].apply(eval)
rules['consequents'] = rules['consequents'].apply(eval)

# 設定綜合條件：信賴度 >= 0.6 且 提升度 >= 1.2（穩又準）
# 修改原始資料的「切片」（slice），這可能導致 不可預期的行為
# 使用 .loc 或 .copy() 來安全地修改 DataFrame
filtered_rules = rules[(rules['confidence'] >= 0.6) & (rules['lift'] >= 1.2)].copy()

# 合併前後項成套餐組合（轉為 list 合併後再排序，避免重複組合）
def combine_items(row):
    return '+'.join(sorted(list(row['antecedents'] | row['consequents'])))

# 新增一欄表示套餐名稱
filtered_rules['套餐名稱'] = filtered_rules.apply(combine_items, axis=1)

# 範例輸出：列出套餐與關聯強度指標
result = filtered_rules[['套餐名稱', 'support', 'confidence', 'lift']].drop_duplicates()
print(result)




