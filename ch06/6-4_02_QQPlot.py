# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 6-4_02_QQPlot.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import matplotlib.pyplot as plt
import statsmodels.formula.api as smf

# 設定中文字型（以 Windows 的「微軟正黑體」為例）
plt.rcParams['font.family'] = 'Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False  # 避免負號顯示錯誤

# Step 1：載入與檢查資料
# 讀取資料
df = pd.read_csv('ideal_coffeeShop_data.csv')

# 確認欄位與資料
print(df.head())
print(df.dtypes)

# Step 2：建立多變數線性回歸模型
model_multi = smf.ols(
    "spending ~ visits + age + C(membership) + used_coupon + joined_loyalty", 
    data=df
).fit()


import statsmodels.api as sm

# 取得模型殘差
residuals = model_multi.resid

# 繪製 QQ 圖
sm.qqplot(residuals, line='45')
plt.title('QQ Plot of Residuals')
plt.show()

# 繪製殘差直方圖
plt.hist(residuals, bins=20)
plt.title("Histogram of Residuals")
plt.show()

# 畫直方圖 + 常態分布線
import seaborn as sns
import matplotlib.pyplot as plt
from scipy.stats import norm
import numpy as np
sns.histplot(residuals, kde=True, stat="density", bins=30)
xmin, xmax = plt.xlim()
x = np.linspace(xmin, xmax, 100)
plt.plot(x, norm.pdf(x, residuals.mean(), residuals.std()), 'r--', lw=2)
plt.title("Histogram of Residuals with Normal Curve")
plt.show()

