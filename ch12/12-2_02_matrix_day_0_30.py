# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 12-2_02_matrix_day_0_30.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd

# 1. 匯入資料並處理日期欄位
# 讀取資料，並將 signup_date 和 order_date 兩個欄位轉成 datetime 格式
df = pd.read_csv("Retention_data.csv", parse_dates=["signup_date", "order_date"])
# 過濾資料，只保留訂單日期在註冊日期之後（或當天）的紀錄，避免時間錯誤
df = df[df['order_date'] >= df['signup_date']]
# 去除重複資料，確保每位顧客在同一天只算一次訂單，避免多筆訂單重複計數
df = df.drop_duplicates(subset=['customer_id', 'order_date'])

# 2. 計算每筆訂單距離註冊日的天數差
df['days_since_signup'] = (df['order_date'] - df['signup_date']).dt.days

# 3. 計算每個 cohort 在每個天數的獨立活躍用戶數
cohort = df.groupby(['signup_date', 'days_since_signup'])['customer_id'].nunique().reset_index()

# 4. 計算每個 cohort 的總註冊用戶數（cohort size）
# 計算 cohort size：每個註冊日註冊的獨立用戶數（基數）
# 注意：這裡不是只看第0天下單的用戶，而是該註冊日全部註冊的用戶數
cohort_sizes = df.groupby('signup_date')['customer_id'].nunique().reset_index()
cohort_sizes.columns = ['signup_date', 'cohort_size']

# 5. 合併活躍用戶數與 cohort 大小資料表
# 把 cohort 活躍數據跟 cohort size 合併，以便計算留存率
retention = pd.merge(cohort, cohort_sizes, on='signup_date')

# 6. 計算留存率 = 活躍用戶數 / cohort 大小
retention['retention_rate'] = retention['customer_id'] / retention['cohort_size']

# 7. 生成留存率矩陣（index: signup_date，columns: days_since_signup）
# 建立留存矩陣：行為註冊日期（cohort），列為距註冊第N天，值為留存率
# 建立留存率矩陣（Retention Matrix）
retention_matrix = retention.pivot(
    index='signup_date',        # 每一列代表一個 Cohort（用戶的註冊日期）
    columns='days_since_signup',# 每一欄代表距註冊後第 N 天
    values='retention_rate'     # 儲存的值為各 Cohort 在第 N 天的留存率
)

# 只選擇距註冊後0~15天的留存資料（避免矩陣太大）
retention_matrix = retention_matrix.loc[:, 0:15]

# 印出留存矩陣，保留三位小數
print("留存矩陣：")
print(retention_matrix.round(3))

retention_matrix
# 儲存成 pickle 檔
retention_matrix.to_pickle("retention_matrix.pkl")

