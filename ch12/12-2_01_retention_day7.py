# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 12-2_01_retention_day7.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd


# 1. 匯入資料並處理日期欄位
# 從 customers.csv 讀取顧客基本資料，並將 signup_date 欄位轉換為 datetime 格式
df = pd.read_csv("Retention_data.csv", parse_dates=["signup_date", "order_date"])

df['days_since_signup'] = (df['order_date'] - df['signup_date']).dt.days
target_day = 7   #選擇分析的留存天數，例如：Day 1、Day 7
# Step 1：統計每天註冊的新用戶數（Cohort）
# 這步驟用來計算每天有多少「新用戶註冊」，也就是該註冊日出現過的唯一用戶數。這個數字將會是計算留存率的分母。
signup_users = df.groupby('signup_date')['customer_id'].nunique().reset_index()
signup_users.columns = ['signup_date', 'new_users']
# Step 2：找出在註冊第 N 天有出現的用戶（留存人數）
# 透過days_since_signup==target_day篩選出在註冊後第N天有回訪的用戶，並依註冊日分組，計算當天留存的用戶數，這是留存率的分子。
retained = df[df['days_since_signup'] == target_day]
retained_users = retained.groupby('signup_date')['customer_id'].nunique().reset_index()
retained_users.columns = ['signup_date', f'day_{target_day}_retained']
# Step 3：合併並計算留存率
# 將新用戶數和留存人數合併後，計算留存率。若某註冊日沒有留存用戶，則以0補齊。
# Step 3：將「總註冊人數」和「留存人數」合併，計算留存率
retention = pd.merge(signup_users, retained_users, on='signup_date', how='left')
# 若某天完全沒人留存，則補 0
retention[f'day_{target_day}_retained'] = retention[f'day_{target_day}_retained'].fillna(0)
# 留存率 = 留存人數 ÷ 新用戶人數，保留三位小數
retention[f'day_{target_day}_retention_rate'] = (
    retention[f'day_{target_day}_retained'] / retention['new_users']
).round(3)
# 最後，顯示分析結果：註冊日、新用戶、Day 7留存人數、Day 7留存率
print(retention[['signup_date', 'new_users', f'day_{target_day}_retained', f'day_{target_day}_retention_rate']])



#%%

# 延伸：多天數留存分析，如下表12-2-1-2 Day n留存分析

import pandas as pd

# 讀入資料，確保兩個欄位都是 datetime 格式
df = pd.read_csv("Retention_data.csv", parse_dates=["signup_date", "order_date"])

# 計算每筆交易距離註冊的天數（這是做 Day N 留存的關鍵）
df['days_since_signup'] = (df['order_date'] - df['signup_date']).dt.days

# 建立 Cohort：每天的新註冊用戶數（作為分母）
signup_users = df.groupby('signup_date')['customer_id'].nunique().reset_index()
signup_users.columns = ['signup_date', 'new_users']

# 預計要分析的留存天數
target_days = [1, 7, 14, 30]

# 初始化結果 DataFrame（先加上 new_users）
retention = signup_users.copy()

# 逐一計算每個目標天數的留存人數與留存率
for day in target_days:
    # 篩選出在第 N 天有回訪的用戶
    retained = df[df['days_since_signup'] == day]
    retained_users = retained.groupby('signup_date')['customer_id'].nunique().reset_index()
    retained_users.columns = ['signup_date', f'day_{day}']  # 留存人數
    
    # 合併進 retention 表格
    retention = pd.merge(retention, retained_users, on='signup_date', how='left')
    
    # 填補空值，並計算留存率
    retention[f'day_{day}'] = retention[f'day_{day}'].fillna(0)
    retention[f'day_{day}_rate'] = (retention[f'day_{day}'] / retention['new_users']).round(3)

# 顯示完整留存表格
print(retention)

