# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 6-2_03_predict.py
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

# 建立模型
model = ols("spending ~ visits", data=df).fit()

# Step 4：預測
new_data = pd.DataFrame({'visits': [5]})
# 加入常數項（若已包含會自動略過，避免欄位 shape 錯誤）
new_data = sm.add_constant(new_data) 
predicted = model.predict(new_data)
print(f"預測來店 5 次的顧客，消費金額約為：{predicted[0]:.2f} 元")

