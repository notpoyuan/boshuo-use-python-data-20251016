# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 5-6-01_caseStudy_01.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 範例一：冰淇淋銷售vs溺水人數（假相關

# 設定中文顯示（避免圖中文字變成亂碼）
plt.rcParams['font.sans-serif'] = ['Microsoft JhengHei']  # 微軟正黑體
plt.rcParams['axes.unicode_minus'] = False  # 正確顯示負號

# 讀取資料
df_ice_drown = pd.read_csv("ice_drown.csv")

# 印出欄位名稱（確認欄位是否正確）
print(df_ice_drown.columns)

# 計算皮爾森相關係數
correlation = df_ice_drown.corr()
print(df_ice_drown.corr())

# 繪製散佈圖
plt.figure()
sns.scatterplot(data=df_ice_drown, x="Ice_Cream_Sales", y="Drownings")
plt.title(f"冰淇淋銷售 vs 溺水人數\n皮爾森相關係數: {correlation.iloc[0, 1]:.2f}")
plt.xlabel("冰淇淋銷售量")
plt.ylabel("溺水人數")
plt.tight_layout()
plt.show()
