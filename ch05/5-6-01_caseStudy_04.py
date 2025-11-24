# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 5-6-01_caseStudy_04.py
作者: PoYuan Cheng
==================================================
"""

import seaborn as sns
import matplotlib.pyplot as plt

# 範例 4：Anscombe's Quartet（四組統計幾乎相同的資料）


# 設定中文顯示（避免圖中文字變成亂碼）
plt.rcParams['font.sans-serif'] = ['Microsoft JhengHei']  # 微軟正黑體
plt.rcParams['axes.unicode_minus'] = False  # 正確顯示負號


# 讀取資料
# 載入 seaborn 內建資料集
df_anscombe = sns.load_dataset("anscombe")

# 建立分組統計摘要表
summary = df_anscombe.groupby("dataset").agg(
    x_mean=("x", "mean"),
    x_var=("x", "var"),
    y_mean=("y", "mean"),
    y_var=("y", "var"),
    correlation=("y", lambda y: df_anscombe.loc[y.index, 'x'].corr(y))
)

print(summary)
summary.to_csv('aa.csv')

# FacetGrid 繪製四組資料的散佈圖
g = sns.FacetGrid(df_anscombe, col="dataset", col_wrap=2, height=4, aspect=1.2)
g.map_dataframe(sns.scatterplot, x="x", y="y")
g.map_dataframe(sns.regplot, x="x", y="y", ci=None, scatter=False, color="red")  # 加上迴歸線

# 加總標題
g.fig.suptitle("Anscombe's Quartet：看似相同，其實不同", fontsize=16, y=1.05)
plt.tight_layout()
plt.show()



