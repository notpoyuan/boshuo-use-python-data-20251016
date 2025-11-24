# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 12-1_01_retention_data.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd

# Step1、讀取資料並轉換日期格式
# 保留每個顧客最早的註冊紀錄（防止 merge 時有不同的 signup_date）
customers = pd.read_csv("customers.csv", parse_dates=["signup_date"])
orders = pd.read_csv("orders.csv", parse_dates=["order_date"])

# Step2、保留每個顧客最早的註冊紀錄
customers = customers.sort_values(by='signup_date').drop_duplicates(subset='customer_id', keep='first')


# Step3、合併訂單與註冊資料
# 將訂單資料與顧客註冊資料合併
# orders: 顧客的購買紀錄表
# customers[['customer_id', 'signup_date']]: 只取顧客ID和註冊日期，用於追蹤留存
# on='customer_id': 以 customer_id 為關聯鍵
# how='left': 左連接，保留所有訂單紀錄，即使某些 customer_id 沒有對應註冊資料也不刪除
cus_orders = orders.merge(
    customers[['customer_id', 'signup_date']],  # 只取顧客ID和註冊日期
    on='customer_id',  # on='customer_id': 以 customer_id 為關聯鍵
    how='left'  # how='left': 左連接，保留所有訂單紀錄
)

# 從合併後的資料中提取留存分析所需欄位
# 留存分析核心：每個 customer_id 在 signup_date 後的 order_date 是否有行為
retention = cus_orders[['customer_id', 'order_date', 'signup_date']]

# Step4、清理異常資料
# 過濾訂單日期在註冊日前的異常訂單
retention = retention[retention['order_date'] >= retention['signup_date']]
# 去除重複資料：避免同一顧客同一天有多筆訂單造成重複計數
retention = retention.drop_duplicates(subset=['customer_id', 'order_date', 'signup_date'])

print(retention)

# 5. 只留下需要欄位，並存檔
retention.to_csv("Retention_data.csv", index=False, encoding='utf-8-sig')

print("Retention_data.csv 已產生且過濾完畢")


