# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 12-2_04_DAU.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import matplotlib.pyplot as plt

# 設定中文字型（以 Windows 的「微軟正黑體」為例）
plt.rcParams['font.family'] = 'Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False  # 避免負號顯示錯誤
# 設定整體字體大小
plt.rcParams.update({
    'font.size': 14,        # 基本字體大小
    'axes.titlesize': 18,   # 標題字體大小
    'axes.labelsize': 16,   # x 和 y 軸標籤字體大小
    'xtick.labelsize': 14,  # x 軸刻度字體
    'ytick.labelsize': 14   # y 軸刻度字體
})

# 1. 讀取資料
df = pd.read_csv("Retention_data.csv", parse_dates=["order_date", "signup_date"])

# 2. 每日活躍用戶（去除重複，確保一人一天只算一次）
dau = df.drop_duplicates(subset=["customer_id", "order_date"])

# 3. 統計每日活躍人數
daily_active = dau.groupby("order_date")["customer_id"].nunique().reset_index()
daily_active.columns = ["date", "daily_active_users"]

# 4. 畫圖觀察活躍趨勢
plt.figure(figsize=(14, 6))
plt.plot(daily_active["date"], daily_active["daily_active_users"], marker='o')
plt.title("每日活躍用戶趨勢圖 (Daily Active Users)", fontsize=16)
plt.xlabel("日期")
plt.ylabel("活躍用戶數")
plt.grid(True)
plt.tight_layout()
plt.show()


# 計算7日滾動平均
daily_active["rolling_7d"] = daily_active["daily_active_users"].rolling(window=7).mean()

# 視覺化
# 接著畫圖比較原始數據與7日平均趨勢：
plt.figure(figsize=(10,5))
plt.plot(daily_active["date"], daily_active["daily_active_users"], label="每日活躍用戶", alpha=0.6)
plt.plot(daily_active["date"], daily_active["rolling_7d"], label="7日滾動平均", color='red', linewidth=2)
plt.title("每日活躍用戶與7日平均趨勢")
plt.xlabel("日期")
plt.ylabel("活躍用戶數")
plt.legend()
plt.show()


