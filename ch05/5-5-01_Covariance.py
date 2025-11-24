# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 5-5-01_Covariance.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 設定中文顯示（避免圖中文字變成亂碼）
plt.rcParams['font.sans-serif'] = ['Microsoft JhengHei']  # 微軟正黑體
plt.rcParams['axes.unicode_minus'] = False  # 正確顯示負號


# 讀取資料
df = pd.read_csv("rel_data.csv")

# 印出欄位名稱（確認欄位是否正確）
print(df.columns)


# 計算「廣告支出 (Ad_Spend)」與「點擊率 (Click_Through_Rate)」的共變異數矩陣
cov_matrix = df[['Ad_Spend', 'Click_Through_Rate']].cov()
print(cov_matrix)

# 計算「廣告支出 (Ad_Spend)」與「點擊率 (Click_Through_Rate)」的相關係數矩陣
corr_matrix = df[['Ad_Spend', 'Click_Through_Rate']].corr()
print(corr_matrix)

# 畫圖：共變異數熱力圖
plt.figure(figsize=(6, 4))
sns.heatmap(cov_matrix, annot=True, cmap="Blues", fmt=".2f")
plt.title("共變異數矩陣 (Covariance Matrix)")
plt.show()

# 畫圖：相關係數熱力圖
plt.figure(figsize=(6, 4))
sns.heatmap(corr_matrix, annot=True, cmap="RdBu", center=0, fmt=".2f")
plt.title("相關係數矩陣 (Correlation Matrix)")
plt.show()
#%%

# 延伸技巧：只看某一變數的相關性排序
# 想快速找出「與某個指標變數最有關的其他變數」時，可以這樣寫：

sorted_matrix = cov_matrix ['Ad_Spend'].sort_values(ascending=False)
print(sorted_matrix)

