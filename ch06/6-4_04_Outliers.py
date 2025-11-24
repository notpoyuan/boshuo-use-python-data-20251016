# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 6-4_04_Outliers.py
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


influence = model_multi.get_influence()
(c, p) = influence.cooks_distance
plt.stem(c, markerfmt=",")