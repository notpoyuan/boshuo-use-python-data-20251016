# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 14-2_04_ADF.py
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

#%%

from statsmodels.tsa.stattools import adfuller

# ADF 測試
result = adfuller(monthly_sales)  # 去除缺失值
print('ADF 測試統計量:', result[0])
print('p 值:', result[1])

# 如果 p 值小於 0.05，則數據是平穩的。# 如果結果顯示 p 值大於 0.05，則表示數據是非平穩的，我們可以對數據進行差分處理，直到數據平穩為止。
# 差分處理（如果需要）
monthly_sales_diff = monthly_sales.diff().dropna()
result = adfuller(monthly_sales_diff.dropna())  # 去除缺失值
print('ADF 測試統計量:', result[0])
print('p 值:', result[1])

# 將未差分過的資料，儲存為 Pickle（內部序列化格式）
# 供下階段使用
monthly_sales.to_pickle('monthly_sales.pkl')
# 將差分過的資料，儲存為 Pickle（內部序列化格式）
# 供下階段比對
monthly_sales_diff.to_pickle('monthly_sales_diff.pkl')
