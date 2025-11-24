# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 3_4_01_relation_plots.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 設定字型為微軟正黑體，避免顯示亂碼
plt.rcParams['font.family'] = 'Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False

# 讀取 CSV 檔案
df = pd.read_csv('sales_data.csv')
df.head(5)
print(df.columns)
#%%
# 1. 散佈圖（Scatter Plot）
# 散佈圖是用來展示兩個數值型變數之間的關聯性，
# 通過在二維坐標系中繪製點來顯示兩個變數的相對位置。
# 這樣的圖表可以幫助我們識別趨勢、線性關係或群聚情況。


# 使用 Seaborn 的 scatterplot 函數繪製年齡與購買金額的散佈圖
# x = '年齡' 表示橫軸使用 "年齡" 欄位
# y = '購買金額' 表示縱軸使用 "購買金額" 欄位
# data=df 表示資料來源是 DataFrame df
sns.scatterplot(x='年齡', y='購買金額', data=df)
plt.title('年齡與購買金額的關聯性')
plt.xlabel('年齡')
plt.ylabel('購買金額')
plt.show()

# 儲存圖形為 PNG 檔案（300 dpi 高解析度）
plt.savefig('scatterplot_age_amount.png', dpi=300, bbox_inches='tight')


#%%
# 2. 熱力圖（Heatmap）
# 熱力圖常用於顯示多個變數之間的相關性，特別是變數間的皮爾森相關係數（Pearson correlation coefficient）。
# 它通過顏色的深淺來表現數據的強度，數值越接近1或-1，顏色越深，表示變數之間的相關性越強。


# 提取出 '年齡' 和 '購買金額' 兩個欄位
df_subset = df[['年齡', '購買金額']]

# 計算相關係數矩陣
# 使用 pandas 的 corr() 方法計算 '年齡' 和 '購買金額' 之間的皮爾森相關係數
corr_matrix = df_subset.corr()
print(corr_matrix) # 輸出相關係數矩陣，用來顯示兩個變數之間的相關性數值


# 使用Seaborn繪製熱力圖
# 'corr_matrix' 為計算出的相關性矩陣
# 'annot=True' 表示在熱力圖中顯示數值（也就是顯示每個單元格的相關係數）
# 'cmap="coolwarm"' 設定顏色方案，從藍色到紅色的漸變顯示，藍色表示負相關，紅色表示正相關
# 'linewidths=0.5' 設定每個格子之間的邊框寬度
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', linewidths=0.5)
plt.title('年齡、購買金額與忠誠度的相關性')
plt.show()


#%%

# 讀取 CSV 檔案
df = pd.read_csv('pairPlot_data.csv')
df.head(5)
# 刪除第一欄 (Unnamed: 0)
df = df.drop(df.columns[0], axis=1)
print(df.columns)
# 確認資料格式
print(df.head())


# 繪製配對圖（Pairplot）
sns.pairplot(df)
plt.suptitle('年齡、購買金額與忠誠度的配對圖', y=1.02)
plt.show()

