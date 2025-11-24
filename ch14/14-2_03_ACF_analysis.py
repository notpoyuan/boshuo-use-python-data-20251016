# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 14-2_03_ACF_analysis.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf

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

# 讀取資料
df = pd.read_csv('sales_data.csv')


# 假設 df 是你的原始資料，並且已經按月份彙總
# Step 1: 資料按月彙總
df['date'] = pd.to_datetime(df['date'])  # 確保日期格式
df.set_index('date', inplace=True)

# 3. 按月彙總 total_sales（總銷售額）
monthly_sales = df['total_sales'].resample('M').sum()

# 4. 移除缺失值（避免影響 ACF / PACF）
monthly_sales = monthly_sales.dropna()

# 5. 繪製 ACF（自相關圖）
# alpha=0.05：這會設置顯著性水平為 95%（對應於上下的虛線），表示如果某個自相關係數超過這些虛線，就被認為是顯著的。
# lags=10：表示顯示 10 個滯後期的自相關
# 計算 ACF
from statsmodels.tsa.stattools import acf
acf_values, confint = acf(monthly_sales, nlags=10, alpha=0.05)

# 顯示顯著性區間
print("ACF values:", acf_values)
print("Confidence Interval (95%):", confint)


#%%
# 繪製 ACF 圖
fig, ax = plt.subplots(figsize=(10, 5))
plot_acf(monthly_sales, lags=10, ax=ax, alpha=0.05)  # 顯示顯著性虛線

# 手動顯示 95% 顯著性範圍
ax.axhline(y=1.96/np.sqrt(len(monthly_sales)), color='r', linestyle='--')  # 顯示上限
ax.axhline(y=-1.96/np.sqrt(len(monthly_sales)), color='r', linestyle='--')  # 顯示下限

plt.title('ACF - 自相關圖（手動添加虛線）')
plt.show()



#%%
# 你可以先利用pacf()直接計算PACF值，直接看數據
from statsmodels.tsa.stattools import pacf
pacf_values = pacf(monthly_sales, nlags=10, method='ywm')  # method可選 ywm, lw, etc.
print(pacf_values)

#%%
# 7. 繪製 PACF（偏自相關圖）
# 繪製 PACF 圖
fig, ax = plt.subplots(figsize=(10, 5))
plot_pacf(monthly_sales, lags=10, ax=ax, alpha=0.05)

# 手動添加 95% 顯著性區間虛線
conf_int = 1.96 / np.sqrt(len(monthly_sales))  # 計算顯著性區間
ax.axhline(y=conf_int, color='r', linestyle='--')  # 顯示上限
ax.axhline(y=-conf_int, color='r', linestyle='--')  # 顯示下限

plt.title('PACF - 偏自相關圖（手動添加虛線）')
plt.tight_layout()
plt.show()

