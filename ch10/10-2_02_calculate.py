# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 10-2_02_calculate.py
作者: PoYuan Cheng
==================================================
"""


import pandas as pd


#%%

# 讀取 上一階段的 pickle 檔
step_counts = pd.read_pickle("step_counts.pkl")


# 計算轉換率與流失率
# 第一階段的總使用者數（即漏斗的入口）
total_users = step_counts.iloc[0]
# 這裡取的是第一個階段（通常是 visit）的使用者總數
# 之後用來計算整體轉換率（從第一步到各步的轉換比例）

# 計算整體轉換率（Overall Conversion Rate）
conversion_rates = (step_counts / total_users).round(3)
# 每一階段相對於第一階段的轉換率（整體轉換率）
# 舉例：如果第一步 100 人，第二步 80 人，則為 80%（0.8）

# 計算流失人數（Drop-off Count）
drop_off_counts = step_counts.shift(1) - step_counts
# 將 step_counts 數列向下移動一格（用 shift(1)），再與原數列做相減
# 表示每一階段從上一步到這一步中，流失了多少人
# 第一階段會變成 NaN，因為前面沒東西可比

# 計算流失率（Drop-off Rate）
drop_off_rates = (drop_off_counts / step_counts.shift(1)).round(3)
# 用流失人數除以上一步的總人數，得到流失的比例（%）
# 舉例：若上一步是 100 人，這一步是 80 人，那流失率是 20%

# 計算逐步轉換率（Step Conversion Rate）
step_conversion_rRate = step_counts.pct_change().add(1).round(3)
# pct_change()：計算兩階段之間的百分比變化（轉換率）
# 加 1 是為了讓它表示成比例（例如 0.8 而不是 -0.2）
# 如果你偏好直接使用 (current_step / previous_step)，也可以這樣寫更直觀：

# 整理成表格
funnel_stats = pd.DataFrame({
    "Users": step_counts,
    "Step Conversion Rate": step_conversion_rRate,
    "Overall Conversion Rate": conversion_rates,
    "Drop-off Count": drop_off_counts,
    "Drop-off Rate": drop_off_rates
})
# 將以上所有計算結果整理成一個完整的 DataFrame 表格
# 每一列代表一個階段，每一欄是對應的分析指標

print("\n漏斗分析結果：")
print(funnel_stats)

# 儲存 成pickle，供下一階段使用  到檔案
funnel_stats.to_pickle("funnel_stats.pkl")
