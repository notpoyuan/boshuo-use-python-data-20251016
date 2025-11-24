# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 14-3_01_ItemA_sales_forecast.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import numpy as np
from statsmodels.tsa.arima.model import ARIMA
import matplotlib.pyplot as plt
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
from statsmodels.tsa.stattools import adfuller
import warnings
warnings.filterwarnings('ignore')


# 設定中文字型（以 Windows 的「微軟正黑體」為例）
plt.rcParams['font.family'] = 'Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams.update({
    'font.size': 14,
    'axes.titlesize': 18,
    'axes.labelsize': 16,
    'xtick.labelsize': 14,
    'ytick.labelsize': 14
})


# 1. 讀取並準備數據
# 假設你已經有了 monthly_sales 這個時間序列數據，並且它是按月排列的。
# 讀取銷售資料
df = pd.read_csv('sales_data.csv')

# 確保日期欄位為 datetime 格式
df['date'] = pd.to_datetime(df['date'])

# # 篩選電子產品類別
df = df[df['category'] == '電子產品']

# 設定日期為索引
df.set_index('date', inplace=True)

# 按月彙總 total_sales
monthly_sales = df['total_sales'].resample('M').sum()


# 2. 可視化銷售數據
plt.figure(figsize=(10, 5))
plt.plot(monthly_sales)
plt.title('電子產品每月銷售額')
plt.xlabel('月份')
plt.ylabel('銷售額')
plt.grid(True)
plt.show()


# 3. 檢查數據的平穩性（ADF檢定）並進行差分處理
# 使用 ADF（Augmented Dickey-Fuller）檢定 檢查數據是否平穩。如果數據不平穩，我們需要進行差分。
# 初始 ADF 測試
# 原始資料去除缺失值
series = monthly_sales.dropna()

# 執行初次 ADF 測試
result = adfuller(series)
adf_stat = result[0]
p_value = result[1]

print('初始 ADF 測試統計量:', adf_stat)
print('初始 p 值:', p_value)

# 設定差分次數
d = 0

# 判斷是否需要差分
if p_value <= 0.05:
    print("\n資料為平穩時間序列，不需要差分。")
    monthly_sales_diff = series
else:
    print("\n資料為非平穩時間序列，開始進行差分處理...")
    # 最多差分三次
    while p_value > 0.05 and d < 3:
        d += 1
        series_diff = series.diff(periods=d).dropna()
        result = adfuller(series_diff)
        adf_stat = result[0]
        p_value = result[1]
        
        print(f"\n第 {d} 次差分後 ADF 測試統計量:", adf_stat)
        print(f"第 {d} 次差分後 p 值:", p_value)

    # 判斷是否成功平穩化
    if p_value <= 0.05:
        print(f"\n經過 {d} 次差分後，資料已平穩。")
        monthly_sales_diff = series.diff(periods=d).dropna()
    else:
        print("\n經過 3 次差分後，資料仍未平穩，建議改用其他模型（如 SARIMA 或非參數方法）。")
        monthly_sales_diff = series.diff(periods=3).dropna()  # 勉強先用 3 次差分結果


# 4. 繪製 ACF 和 PACF 圖，確定 ARIMA 模型的參數（p, d, q）
# 接下來，我們通過 ACF（自相關圖） 和 PACF（偏自相關圖） 來確定 ARIMA 模型的參數：
# p：根據 PACF 圖來選擇（AR 部分）。
# q：根據 ACF 圖來選擇（MA 部分）。
# d：根據 ADF 測試和差分次數來選擇。

# 假設 monthly_sales_diff 是差分後的數據
# 檢查 monthly_sales_diff 的長度
print(len(monthly_sales_diff))
# 如果長度為 24，將 lags 設為小於 12（如 6 或 8）
lags = len(monthly_sales_diff) // 2   # 使用整數除法取整數
# 確保 lags 不超過 50% 的樣本大小
print(f"使用的滯後期數 lags = {lags}")

# 繪製 ACF 和 PACF 圖
# 繪製 ACF 圖
# 繪製 ACF 和 PACF
fig, axs = plt.subplots(1, 2, figsize=(14, 5))

# ACF 圖
plot_acf(monthly_sales_diff, lags=lags, ax=axs[0], alpha=0.05)
n = len(monthly_sales_diff.dropna())
conf_int = 1.96 / np.sqrt(n)
axs[0].axhline(y=conf_int, color='r', linestyle='--')
axs[0].axhline(y=-conf_int, color='r', linestyle='--')
axs[0].set_title('ACF - 自相關圖（手動添加虛線）')

# PACF 圖
plot_pacf(monthly_sales_diff, lags=lags, ax=axs[1], alpha=None)  # 關閉內建虛線
n_diff = len(monthly_sales_diff.dropna())
conf_int_diff = 1.96 / np.sqrt(n_diff)
axs[1].axhline(y=conf_int_diff, color='r', linestyle='--')
axs[1].axhline(y=-conf_int_diff, color='r', linestyle='--')
axs[1].set_title('PACF - 偏自相關圖（手動添加虛線）')

plt.tight_layout()
plt.show()




#%%

# 步驟五：建立ARIMA 模型
# ============== ARIMA 模型 ==============
model = ARIMA(monthly_sales, order=(0, d, 0))
model_fit = model.fit()

# 印出 ARIMA 模型摘要
summary = model_fit.summary()
# print("=== ARIMA 模型摘要 ===")
# print(summary) ## 如果想看到所有的資訊，可以顯示


def evaluate_arima_model(model_fit):
    print("=== ARIMA 模型診斷報告 ===\n")
    
    # 1. AIC / BIC 分析
    aic = model_fit.aic
    bic = model_fit.bic
    print("[AIC / BIC]")
    print(f"AIC：{aic:.2f} | BIC：{bic:.2f}")
    if aic < 200:
        print("AIC 很低，模型擬合效果佳。")
    else:
        print("AIC 較高，建議嘗試不同的 (p,d,q) 組合或考慮季節性成分。")
    
    print("\n[參數顯著性（P 值）]")
    params = model_fit.pvalues
    for param, pval in params.items():
        if pval < 0.05:
            print(f"{param} 顯著（p = {pval:.4f}）")
        else:
            print(f"{param} 不顯著（p = {pval:.4f}），可能可移除以簡化模型")
    
    print("\n[殘差白噪音檢定（Ljung-Box）]")
    try:
        ljung_result = model_fit.test_serial_correlation(method='ljungbox')
        ljung_box_pval = ljung_result['lb_pvalue'].iloc[-1]  # 最後一個滯後階的 P 值
        if ljung_box_pval > 0.05:
            print(f"殘差為白噪音（p = {ljung_box_pval:.4f}），模型無明顯遺漏訊息。")
        else:
            print(f"殘差不是白噪音（p = {ljung_box_pval:.4f}），可能尚有結構未捕捉，建議調整模型。")
    except Exception as e:
        print(f"無法執行 Ljung-Box 檢定：\n{e}")
    
    print("\n建議：根據上方指標，考慮是否需要調整模型參數、移除不顯著的項，或加入季節性 / 外生變數。")




# 自動解讀建議
print("\n=== 模型解讀建議 ===")
evaluate_arima_model(model_fit)


# Step 6：	視覺化比較預測結果與實際數據

# 顯示實際數據
forecast_steps = 3
forecast_arima = model_fit.forecast(steps=forecast_steps)
print(forecast_arima)   # 顯示每月預測銷售數字


# ============== 視覺化比較 ==============
plt.figure(figsize=(12, 6))
plt.plot(monthly_sales, label='電子產品歷史銷售', color='black')
plt.plot(forecast_arima, label='ARIMA 預測', linestyle='--', marker='o')
plt.title('電子產品銷售額預測比較')
plt.xlabel('月份')
plt.ylabel('銷售額')
plt.legend()
plt.grid(True)
plt.show()