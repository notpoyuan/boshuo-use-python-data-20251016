# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 14-2_05_ARIMA_analysis.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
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


# 讀入上階段的結果
monthly_sales = pd.read_pickle('monthly_sales.pkl')
print(monthly_sales)
# 假設我們選擇的參數為 (p=1, d=1, q=1)
# 用原始資料建模，設定參數為(p=1, d=1, q=1)，讓模型自動差分
model = ARIMA(monthly_sales, order=(1, 1, 1))  # (p=1, d=1, q=1)
model_fit = model.fit()

# 輸出模型摘要
print(model_fit.summary())

# 5. 預測未來銷售量

# 在模型擬合之後，你可以使用 forecast() 來預測未來的銷售量。
# 預測未來 3 期（即 3 個月）
forecast_steps = 3

# 預測結果
forecast = model_fit.forecast(steps=forecast_steps)
print(forecast)


# 可視化預測結果
plt.figure(figsize=(10, 5))
plt.plot(monthly_sales, label='歷史銷售')
plt.plot(forecast, label='預測銷售', color='red')
plt.title('未來 12 個月銷售預測')
plt.xlabel('月份')
plt.ylabel('銷售額')
plt.legend()
plt.grid(True)
plt.show()


#%%





