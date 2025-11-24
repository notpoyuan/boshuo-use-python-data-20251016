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

# Step 4：預測
# 假設我們要預測一位「來店 5 次」的顧客，預計會消費多少金額？
new_data = pd.DataFrame({'visits': [5]})  #建立新資料
# 加入常數項（模型中需要）
new_data = sm.add_constant(new_data, has_constant='add') 
# 使用模型預測
predicted = model.predict(new_data)
print(f"預測來店 5 次的顧客，消費金額約為：{predicted[0]:.2f} 元")


# 建立預測範圍：來店次數從 1 到 10
for i in range(1, 11):
    # 建立單筆新資料
    new_data = pd.DataFrame({'visits': [i]})
    
    # 加入截距項（如果已存在就略過）
    new_data = sm.add_constant(new_data, has_constant='add')
    
    # 使用模型預測
    predicted = model.predict(new_data)
    
    # 顯示結果（保留兩位小數）
    print(f"預測來店 {i} 次的顧客，消費金額約為：{predicted[0]:.2f} 元")



