# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 10-2_01_define_funnel.py
作者: PoYuan Cheng
==================================================
"""


import pandas as pd

# 假設你已經有 sales_df 資料集
# 並包含欄位：customer_id, event_type, date

funnel_df = pd.read_csv('sales_df.csv')
funnel_df.info()
funnel_df.columns



# 假設你已經有 funnel_df 資料
# 每位使用者在每個 event_type 中只計一次
# 1. 移除相同使用者在同一事件(event_type)的重複紀錄，確保每位使用者在每個階段只計算一次
funnel_unique = funnel_df.drop_duplicates(subset=["user_id", "event_type"])

# 2. 根據事件類型(event_type)分組，計算每個事件類型中獨立使用者的數量
step_counts = funnel_unique.groupby("event_type")["user_id"].nunique()

# 3. 重新索引(step順序)，確保結果按照漏斗的階段順序排列，若某階段沒有數據則補0
step_counts = step_counts.reindex(["visit", "view_product", "add_to_cart", "checkout", "payment_success"])

# 4. 將缺失值(NaN)填補為0，並轉成整數格式
step_counts = step_counts.fillna(0).astype(int)


# 顯示各階段人數
print("各階段使用者人數：")
print(step_counts)


# 儲存 成pickle，供下一階段使用  到檔案
# 存成pickle格式的用意在保留DataFrame中的格式
# 你也可以存成csv
step_counts.to_pickle("step_counts.pkl")

