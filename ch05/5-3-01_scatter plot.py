# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 5-3-01_scatter plot.py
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


# 繪製散佈圖（廣告花費 vs 點擊率）
sns.scatterplot(data=df, x='Ad_Spend', y='Click_Through_Rate')

# 加上標題與座標軸標籤（可用中文）
plt.title("廣告花費與點擊率的關係")
plt.xlabel("廣告花費")
plt.ylabel("點擊率")
plt.tight_layout()
plt.show()

# # 你也可以加入一條回歸線（trend line），幫助你更清楚看出趨勢：
sns.lmplot(data=df, x='Ad_Spend', y='Click_Through_Rate')

# 加上標題與座標軸標籤（可用中文）
plt.title("廣告花費與點擊率的關係")
plt.xlabel("廣告花費")
plt.ylabel("點擊率")
plt.tight_layout()
plt.show()

