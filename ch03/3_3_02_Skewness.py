# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 3_3_02_Skewness.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 設定字型為微軟正黑體，避免顯示亂碼
plt.rcParams['font.family'] = 'Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False


# 假設我們有以下的資料：
df = pd.DataFrame({
    '購買金額': [100, 150, 200, 250, 300, 350, 500, 1000, 50, 1200]
})



# 1. 直方圖（Histogram）
plt.figure(figsize=(6,4))
sns.histplot(
    df['購買金額'],   # 資料來源：df資料框中的「購買金額」欄位
    bins=10,   # 分成 10 個區間（直方圖的柱狀數量）
    kde=True,   #加上KDE（核密度曲線），幫助觀察分布趨勢
    color='skyblue'   # 設定直方圖的顏色為天藍色
)

plt.title('購買金額直方圖')
plt.xlabel('金額')
plt.ylabel('頻率')
plt.show()


# 2. 箱型圖（Boxplot）
sns.boxplot(
    y=df['購買金額'],   # 指定 y 軸資料來源
    color='lightgreen'       # 設定箱型圖的顏色
)
plt.title('購買金額箱型圖')
plt.ylabel('金額')
plt.show()


# 3. 小提琴圖（Violinplot）
plt.figure(figsize=(4,4))
sns.violinplot(y=df['購買金額'])
plt.title('購買金額小提琴圖')
plt.ylabel('金額')
plt.show()






