# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 12-2_03_graph_day_0_30
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# 設定中文顯示（避免圖中文字變成亂碼）
plt.rcParams['font.sans-serif'] = ['Microsoft JhengHei']  # 微軟正黑體
plt.rcParams['axes.unicode_minus'] = False  # 正確顯示負號

# 重新讀取 pickle 檔
retention_matrix = pd.read_pickle("retention_matrix.pkl")

# 7. 繪製熱力圖
# 資料量太大，圖表無法閱讀
plt.figure(figsize=(15, 10))
sns.heatmap(retention_matrix, annot=True, fmt=".0%", cmap="YlGnBu", cbar=True)
plt.title("Day 0-30 留存率熱力圖 (Cohort Retention Heatmap)", fontsize=16)
plt.xlabel("註冊後第 N 天")
plt.ylabel("註冊日 (Cohort)")
plt.tight_layout()
plt.show()


#%%

# 方法一：每週為單位的Cohort分組（推薦）
# 1. 匯入資料並處理日期欄位
# 從 customers.csv 讀取顧客基本資料，並將 signup_date 欄位轉換為 datetime 格式
df = pd.read_csv("Retention_data.csv", parse_dates=["signup_date", "order_date"])

df['days_since_signup'] = (df['order_date'] - df['signup_date']).dt.days

# 加一欄 signup_week（取週一作為週起始）
df['signup_week'] = df['signup_date'] - pd.to_timedelta(df['signup_date'].dt.dayofweek, unit='D')

# 接著用 signup_week 做 cohort 分組
# 以週為單位繪圖
cohort = df.groupby(['signup_week', 'days_since_signup'])['customer_id'].nunique().reset_index()
cohort_sizes = cohort[cohort['days_since_signup'] == 0][['signup_week', 'customer_id']].rename(columns={'customer_id': 'cohort_size'})
retention = pd.merge(cohort, cohort_sizes, on='signup_week')
retention['retention_rate'] = retention['customer_id'] / retention['cohort_size']

# 製作週留存熱力圖矩陣
retention_matrix = retention.pivot(index='signup_week', columns='days_since_signup', values='retention_rate')
retention_matrix = retention_matrix.loc[:, 0:15]
retention_matrix.index = retention_matrix.index.strftime('%Y-%m-%d')

plt.figure(figsize=(15, 10))
sns.heatmap(retention_matrix, annot=True, fmt=".0%", cmap="YlGnBu", cbar=True)
plt.title("Day 0-30 留存率熱力圖 (Cohort Retention Heatmap)", fontsize=16)
plt.xlabel("註冊後第 N 天")
plt.ylabel("註冊日 (Cohort)")
plt.tight_layout()
plt.show()



# 只取 10 筆
recent_dates = retention_matrix.index.sort_values(ascending=False)[:10]
retention_matrix_recent = retention_matrix.loc[recent_dates]

plt.figure(figsize=(15, 6))
sns.heatmap(retention_matrix_recent.sort_index(), annot=True, fmt=".0%", cmap="YlGnBu", cbar=True)
plt.title("最近 10 天 Cohort 留存率熱力圖", fontsize=16)
plt.xlabel("註冊後第 N 天")
plt.ylabel("註冊日")
plt.tight_layout()
plt.show()

