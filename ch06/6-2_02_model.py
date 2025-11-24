# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 6-2_02_model.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import matplotlib.pyplot as plt
import statsmodels.api as sm
from statsmodels.formula.api import ols

# 設定中文字型（以 Windows 的「微軟正黑體」為例）
plt.rcParams['font.family'] = 'Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False  # 避免負號顯示錯誤

# Step 1：載入與檢查資料
# 讀取資料
df = pd.read_csv('ideal_coffeeShop_data.csv')

# 確認欄位與資料
print(df.head())
print(df.dtypes)


# Step 3：建立單變數線性回歸模型
# 定義 X 與 Y
X = df[['visits']]
y = df['spending']

# 加入截距項
X = sm.add_constant(X)

# 建立模型
model = sm.OLS(y, X).fit()

# 顯示摘要
print(model.summary())
