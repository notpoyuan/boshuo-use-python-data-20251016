# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 12-4_01_project_LTV.py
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


# Step 1：讀取與整理資料

# 讀取資料
customers = pd.read_csv("customers.csv", parse_dates=["signup_date"])
orders = pd.read_csv("orders.csv", parse_dates=["order_date"])

# 確保每位用戶只有一筆註冊資料（避免重複）
customers = customers.sort_values(by="signup_date").drop_duplicates(subset="customer_id", keep="first")

# 合併訂單與註冊資訊
df = orders.merge(customers[['customer_id', 'signup_date']], on='customer_id', how='left')
df = df[df['order_date'] >= df['signup_date']]  # 移除註冊前的訂單

# 計算每筆訂單金額
df['total_amount'] = df['unit_price'] * df['quantity']



# Step 2：篩選 2025-08-12 Cohort（活動當天註冊者）
cohort_date = pd.to_datetime("2025-08-12")

cohort_users = customers[customers['signup_date'] == cohort_date]['customer_id']
cohort_orders = df[df['customer_id'].isin(cohort_users)]

# Step 3：分析這批用戶的貢獻金額（LTV）
# 總收益
total_revenue = cohort_orders['total_amount'].sum()

# 每位用戶平均貢獻（平均 LTV）
user_count = cohort_users.nunique()
average_ltv = total_revenue / user_count if user_count > 0 else 0

print(f"使用者數：{user_count}")
print(f"總收益：{total_revenue:.2f}")
print(f"平均 LTV：{average_ltv:.2f}")

# Step 4：可視化：這群用戶的留存 + 收益分佈（可選）
import matplotlib.pyplot as plt

# 累計消費金額分布（排序）
ltv_by_user = cohort_orders.groupby('customer_id')['total_amount'].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 4))
plt.plot(range(1, len(ltv_by_user)+1), ltv_by_user.values, marker='o')
plt.title("2025-08-12 Cohort：每位用戶累積貢獻金額")
plt.xlabel("用戶排序")
plt.ylabel("總消費金額")
plt.grid(True)
plt.tight_layout()
plt.show()

#%%
# 問題一：這些用戶的留存率是否特別低或高？

# 把「2025-08-12 cohort」的留存曲線，跟其他 cohort 的平均留存曲線做比較，你可以這樣做：
# 步驟 1：先計算所有 cohort 留存曲線

# 這裡是簡化版程式，跟你之前流程差不多：

# 計算距離註冊幾天
df['days_since_signup'] = (df['order_date'] - df['signup_date']).dt.days

# 每 cohort、每天的活躍人數
cohort = df.groupby(['signup_date', 'days_since_signup'])['customer_id'].nunique().reset_index()

# 每 cohort 的總用戶數
cohort_sizes = df.groupby('signup_date')['customer_id'].nunique().reset_index()
cohort_sizes.columns = ['signup_date', 'cohort_size']

# 合併後計算留存率
retention = pd.merge(cohort, cohort_sizes, on='signup_date')
retention['retention_rate'] = retention['customer_id'] / retention['cohort_size']

# 留存矩陣（天數限制可調整）
retention_matrix = retention.pivot(
    index='signup_date',
    columns='days_since_signup',
    values='retention_rate'
)
# 步驟 2：畫出比較圖（單一 cohort vs 平均）
import matplotlib.pyplot as plt

target_date = pd.to_datetime("2025-08-12")

# 該 cohort 留存曲線
target_curve = retention_matrix.loc[target_date]

# 所有 cohort 留存的平均
average_curve = retention_matrix.mean()

# 繪圖比較
plt.figure(figsize=(10, 5))
plt.plot(target_curve.index, target_curve.values, marker='o', label='2025-08-12 Cohort')
plt.plot(average_curve.index, average_curve.values, marker='x', linestyle='--', label='平均留存率')

plt.title("留存率比較：2025-08-12 Cohort vs 平均")
plt.xlabel("註冊後第 N 天")
plt.ylabel("留存率")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# 解讀方式

# 如果 藍線（2025-08-12） 低於平均線很多 → 表示活動吸來的用戶品質較差，留不住。

# 如果相近或更高 → 表示活動雖然爆發力強，但留存也不錯，是值得參考的模式。


#%%

# 問題二：這批用戶的後續「回購頻率」是否正常？

# 這可以透過分析這批用戶的：

# 平均訂單數（回購次數）

# 平均回購間隔（天）

# 1. 定義活動 cohort 日期
target_date = pd.to_datetime("2025-08-12")

# 2. 活動 cohort 的用戶
cohort_users = customers[customers['signup_date'] == target_date]['customer_id']
cohort_orders = df[df['customer_id'].isin(cohort_users)]

# 3. 整體用戶（排除活動當天，避免重疊）
overall_users = customers[customers['signup_date'] != target_date]['customer_id']
overall_orders = df[df['customer_id'].isin(overall_users)]

# ========== Cohort 分析 ==========
# 每個人下單幾次
cohort_order_counts = cohort_orders.groupby('customer_id')['order_id'].nunique()
cohort_avg_orders = cohort_order_counts.mean()

# 回購間隔（僅限有回購的人）
cohort_order_dates = cohort_orders.groupby('customer_id')['order_date'].agg(['min', 'max', 'count'])
cohort_order_dates['repurchase_days'] = (cohort_order_dates['max'] - cohort_order_dates['min']).dt.days
cohort_order_dates = cohort_order_dates[cohort_order_dates['count'] > 1]
cohort_avg_repurchase_days = cohort_order_dates['repurchase_days'].mean()

# ========== 整體用戶分析 ==========
overall_order_counts = overall_orders.groupby('customer_id')['order_id'].nunique()
overall_avg_orders = overall_order_counts.mean()

overall_order_dates = overall_orders.groupby('customer_id')['order_date'].agg(['min', 'max', 'count'])
overall_order_dates['repurchase_days'] = (overall_order_dates['max'] - overall_order_dates['min']).dt.days
overall_order_dates = overall_order_dates[overall_order_dates['count'] > 1]
overall_avg_repurchase_days = overall_order_dates['repurchase_days'].mean()

# ========== 輸出比較 ==========
print("活動日：2025-08-12 Cohort 分析")
print(f"平均訂單數：{cohort_avg_orders:.2f} 次/人")
print(f"平均回購間隔：{cohort_avg_repurchase_days:.1f} 天（有回購者）")
print("------")
print("整體用戶平均")
print(f"平均訂單數：{overall_avg_orders:.2f} 次/人")
print(f"平均回購間隔：{overall_avg_repurchase_days:.1f} 天（有回購者）")


# 比較方式

# 若你有整體用戶的平均訂單數、回購間隔，可以跟這 cohort 的數據相比：

# 回購次數明顯較低 → 代表這群人來一次就走，不忠誠

# 回購次數正常但間隔很長 → 表示可能是週期性商品，還在觀望

# 兩者都高 → 表示這群人留得住、也買得多

# 結語

# 綜合這兩個分析方向，行銷團隊就可以判斷這次活動是「只是短期爆發」，還是能真的吸引忠實、高價值的顧客群，並優化後續的轉換與引導策略。

