# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 6-2_01_visualization.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 設定中文字型（以 Windows 的「微軟正黑體」為例）
plt.rcParams['font.family'] = 'Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False  # 避免負號顯示錯誤

# Step 1：載入與檢查資料
# 讀取資料
df = pd.read_csv('ideal_coffeeShop_data.csv')

# 確認欄位與資料
print(df.head())
print(df.dtypes)

# Step 2：視覺化 scatter plot（含趨勢線）

plt.figure(figsize=(8, 6))
sns.regplot(data=df, x='visits', y='spending', ci=None, line_kws={'color': 'red'})
plt.title('來店次數 vs 消費金額')
plt.xlabel('來店次數 (visits)')
plt.ylabel('消費金額 (spending)')
plt.grid(True)
plt.show()

