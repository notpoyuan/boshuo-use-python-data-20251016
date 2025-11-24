# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 12-3_03_Retention Case.py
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

#%%

# 重新讀回上一階段的結果
retention_matrix = pd.read_pickle("retention_matrix.pkl")

# 只保留註冊後前 15 天（Day 0 到 Day 14）
retention_matrix = retention_matrix.loc[:, 0:14]

# 只繪製 2025-08-12 活動日的留存曲線
activity_date = pd.Timestamp("2025-08-12")
label = "2025-08-12 KOL 行銷活動"

if activity_date in retention_matrix.index:
    curve = retention_matrix.loc[activity_date].reset_index(drop=True)

    # 繪製圖形
    plt.figure(figsize=(10, 5))
    plt.plot(curve.index, curve.values, marker='o', label=label)

    plt.title("留存曲線：2025-08-12 活動 Cohort", fontsize=14)
    plt.xlabel("註冊後第 N 天", fontsize=12)
    plt.ylabel("留存率", fontsize=12)
    plt.ylim(0, 1.05)
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()
else:
    print(f"{activity_date.date()} 不在資料中，請確認日期是否正確。")

