# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 9-3_03_summary_graph.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


# 設定中文字型（以 Windows 的「微軟正黑體」為例）
plt.rcParams['font.family'] = 'Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False  # 避免負號顯示錯誤

# Step 1：載入與檢查資料
# 讀取資料
summary = pd.read_csv('journey_summary.csv')
print(summary)



# 設定整體字體大小
plt.rcParams.update({
    'font.size': 14,        # 基本字體大小
    'axes.titlesize': 18,   # 標題字體大小
    'axes.labelsize': 16,   # x 和 y 軸標籤字體大小
    'xtick.labelsize': 14,  # x 軸刻度字體
    'ytick.labelsize': 14   # y 軸刻度字體
})


sns.barplot(data=summary, x='segment', y='conversion_rate')
plt.title('各旅程長度用戶的轉換率')
plt.ylabel('轉換率')
plt.xlabel('用戶旅程類型')
plt.show()

