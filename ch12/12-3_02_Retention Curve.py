# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 12-3_02_Retention Curve.py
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


# === 1. 讀取資料並轉換日期欄位 ===
df = pd.read_csv("Retention_data.csv", parse_dates=["signup_date", "order_date"])

# === 2. 清理資料 ===（去除異常與重複紀錄）
# 確保每位用戶僅有一個註冊日，訂單日期晚於註冊日。
df = df[df['order_date'] >= df['signup_date']]
df = df.drop_duplicates(subset=['customer_id', 'order_date'])
df['days_since_signup'] = (df['order_date'] - df['signup_date']).dt.days

# === 3. 計算每天的活躍用戶數 ===
# 計算每日活躍用戶數與 Cohort 規模
cohort = df.groupby(['signup_date', 'days_since_signup'])['customer_id'].nunique().reset_index()
cohort_sizes = df.groupby('signup_date')['customer_id'].nunique().reset_index()
cohort_sizes.columns = ['signup_date', 'cohort_size']

retention = pd.merge(cohort, cohort_sizes, on='signup_date')
retention['retention_rate'] = retention['customer_id'] / retention['cohort_size']

# === 4. 建立留存矩陣 ===

retention_matrix = retention.pivot(
    index='signup_date',
    columns='days_since_signup',
    values='retention_rate'
)



# === 5. 畫出留存曲線 ===
# （取前幾個 Cohort，避免過度複雜）
selected_cohorts = retention_matrix.index.sort_values()[:5]  # 取前 5 個 cohort
retention_subset = retention_matrix.loc[selected_cohorts]

plt.figure(figsize=(12, 6))
for signup_date in retention_subset.index:
    plt.plot(retention_subset.columns,
             retention_subset.loc[signup_date],
             marker='o',
             label=signup_date.strftime('%Y-%m-%d'))

plt.title("留存曲線（Retention Curve）", fontsize=16)
plt.xlabel("註冊後第 N 天", fontsize=12)
plt.ylabel("留存率", fontsize=12)
plt.ylim(0, 1.05)
plt.legend(title="Cohort 註冊日")
plt.grid(True)
plt.tight_layout()
plt.show()



#%%
# 上個範例已先解決Cohort太多的問題。
# 你還可以再使用方式二，來限製只顯示最近15天的cohort，讓X軸變短。

# 限製顯示的天數
from datetime import timedelta
# # 取得最新註冊日
latest_date = df['signup_date'].max()
# #篩選最近 15 天內的 cohort
recent_15_days = retention_matrix.index[retention_matrix.index >= (latest_date - timedelta(days=14))]
# #從最近 15 天內的 cohort 中，選出最早的前 5 個
selected_cohorts = recent_15_days.sort_values()[:5]
# #取出這些 cohort 的 retention data
retention_subset = retention_matrix.loc[selected_cohorts]


plt.figure(figsize=(12, 6))
for signup_date in retention_subset.index:
    plt.plot(retention_subset.columns,
             retention_subset.loc[signup_date],
             marker='o',
             label=signup_date.strftime('%Y-%m-%d'))

plt.title("留存曲線（Retention Curve）", fontsize=16)
plt.xlabel("註冊後第 N 天", fontsize=12)
plt.ylabel("留存率", fontsize=12)
plt.ylim(0, 1.05)
plt.legend(title="Cohort 註冊日")
plt.grid(True)
plt.tight_layout()
plt.show()

# 將目前的dataframe儲存，供下一階沒使用
retention_matrix.to_pickle("retention_matrix.pkl")
