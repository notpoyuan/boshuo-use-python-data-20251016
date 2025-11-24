# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 14-1_01_arima_demo.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import numpy as np
from statsmodels.tsa.arima.model import ARIMA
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

# 1. 模擬資料：建立連續月份與銷售額
date_range = pd.date_range(start='2023-01-01', end='2024-12-01', freq='MS')  # 每月第一天
np.random.seed(42)  # 為了讓結果可重現

# 模擬總銷售額（基本趨勢線 + 隨機波動）
base_sales = 3000
trend = np.linspace(0, 1000, len(date_range))  # 模擬一點成長趨勢
noise = np.random.normal(0, 200, len(date_range))  # 加入一點隨機噪音
total_sales = base_sales + trend + noise

# Step 1：建立資料框
df = pd.DataFrame({
    'date': date_range,
    'total_sales': total_sales.astype(int)
})

# Step 2：設定日期為索引
df.set_index('date', inplace=True)

# Step 3：選擇預測目標欄位
ts = df['total_sales']

# Step 4：建立並訓練 ARIMA 模型
model = ARIMA(ts, order=(1, 1, 0))
model_fit = model.fit()

# Step 5：預測未來 6 期
forecast = model_fit.forecast(steps=6)
print(forecast)
forecast_index = pd.date_range(start=ts.index[-1] + pd.DateOffset(months=1), 
                               periods=6, freq='MS')

# 6. 畫圖顯示結果
plt.figure(figsize=(12,6))
plt.plot(ts.index, ts, label='歷史銷售額')
plt.plot(forecast.index, forecast, label='預測銷售額', marker='o', linestyle='--', color='red')
plt.title('ARIMA 銷售額時間序列預測')
plt.xlabel('日期')
plt.ylabel('總銷售額')
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.show()
