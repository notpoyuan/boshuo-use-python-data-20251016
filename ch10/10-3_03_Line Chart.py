# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 10-3_03_Line Chart.py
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

# 假設你已經有 sales_df 資料集
# 並包含欄位：customer_id, event_type, date

funnel_stats = pd.read_csv('funnel_stats.csv')
funnel_stats.info()
funnel_stats.head()

plt.plot(funnel_stats.index, funnel_stats["Overall Conversion Rate"], marker='o', linestyle='-', color='green')
plt.title("各階段整體轉換率變化")
plt.ylabel("轉換率")
plt.grid(True)
plt.show()

