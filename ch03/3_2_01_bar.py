# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 3_2_01_bar.py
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

# 使用Seaborn繪製條形圖
# 條形圖（Bar Plot）
# 條形圖是最常用的類別型資料可視化圖表，尤其適合比較不同類別之間的數量。條形圖的每個長條代表一個類別的頻數或數量，並且條形的長度反映該類別的數據大小。

# 使用 seaborn 套件的 countplot 繪製圖表，統計 df 資料集中「性別」欄位中每個類別的出現次數
sns.countplot(x='性別', data=df)
plt.title('性別分佈')  # 設定圖表的標題為「性別分佈」
# 儲存圖表為 PNG 檔案（檔名可自行修改）
plt.savefig('gender_pie_chart.png', bbox_inches='tight', dpi=300)
plt.show()  # 顯示圖表
#%%

# 圓餅圖（Pie Chart）
# 圓餅圖是顯示每個類別在總體中的比例的一個非常直觀的方式。每個扇形的大小代表該類別所佔的比例。

# 計算「性別」欄位中各類別（如男、女）的出現次數，結果是一個 Series
gender_count = df['性別'].value_counts()

# 使用 Series 的 plot 方法繪製圓餅圖（pie chart）
gender_count.plot(
    kind='pie',                 # 指定圖表類型為圓餅圖
    autopct='%1.1f%%',          # 顯示百分比，格式為小數點後一位
    startangle=90,              # 圓餅圖從 90 度（12 點鐘方向）開始繪製，讓分布更直觀
    colors=['skyblue', 'lightcoral']  # 指定每個類別的顏色（可自行調整或擴增）
)

plt.title('性別比例')  # 設定圖表的標題為「性別比例」
plt.ylabel('')  # 移除 y 軸的標籤（預設會顯示 "性別" 文字，對圓餅圖來說沒有意義）
# 儲存圖表為 PNG 檔案（檔名可自行修改）
plt.savefig('gender_pie_chart.png', bbox_inches='tight', dpi=300)
plt.show()  # 顯示圖表
#%%

# 3. 堆疊條形圖（Stacked Bar Chart）
# 當資料中有多層次分類時，堆疊條形圖是展示不同子類別所佔比例的有效方式。
# 它能夠同時顯示每個大類別中的小類別比例。


# 年齡分組（你可以依實際需求調整區間）
df['年齡區間'] = pd.cut(df['年齡'], bins=[10, 20, 30, 40, 50, 60, 70], right=False)
# 使用groupby分析促銷渠道×年齡區間的人數，繪製堆疊長條圖
data = df.groupby(['促銷渠道', '年齡區間']).size().unstack()
data.plot(kind='bar', stacked=True)

# 將圖例移到圖表右側，避免擋住內容
plt.legend(title='年齡區間', bbox_to_anchor=(1.05, 1), loc='upper left')
# 設定 y 軸標籤為「人數」
plt.ylabel('人數')
# 儲存圖表為 PNG 檔案（檔名可自行修改）
plt.savefig('divide_age_stacked_bar.png', bbox_inches='tight', dpi=300)
# 顯示圖表
plt.show()





