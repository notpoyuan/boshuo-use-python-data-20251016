# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 3_2_02_bar_ex.py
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


# 1. 數量比較：
# 我們可以用條形圖來展示各個促銷渠道的購買次數：

# 使用Seaborn繪製條形圖
# 使用seaborn套件的countplot繪製圖表，統計df資料集中「性別」欄位中每個類別的出現次數
sns.countplot(x='促銷渠道',data=df)
plt.title('促銷渠道分佈')  # 設定圖表的標題為「性別分佈」

plt.show()  # 顯示圖表


#%%
# 2. 比例展示：
# 如果我們想要展示各促銷渠道在總購買金額中的比例，可以用圓餅圖：

# 計算促銷渠道的總金額
channel_sum = df.groupby('促銷渠道')['購買金額'].sum()

# 繪製圓餅圖
channel_sum.plot(kind='pie', autopct='%1.1f%%', startangle=90, colors=['skyblue', 'lightgreen', 'lightcoral'])
plt.title('促銷渠道購買金額比例')
plt.ylabel('')

plt.show()

#%%
# 3. 堆疊條形圖：
# 展示不同性別的教育程度分佈（堆疊條形圖）

# 堆疊條形圖
# 先使用 groupby 按「性別」與「教育程度」分組，計算每組的數量（size）
# 接著用 unstack() 將「教育程度」從索引轉換為欄位，形成一個寬表格（DataFrame）
df.groupby(['性別', '教育程度']).size().unstack().plot(
    kind='bar',          # 繪製長條圖
    stacked=True,        # 堆疊顯示各教育程度的人數
    color=['skyblue', 'lightgreen']  # 設定條形顏色（可依教育程度數量調整）
)

# 設定圖表標題為「性別與教育程度的堆疊條形圖」
plt.title('性別與教育程度的堆疊條形圖')

# 將圖例放在外側（右邊）
plt.legend(
    title='教育程度', 
    bbox_to_anchor=(1.05, 1),  # 控制圖例框位置（1.05 表示在右邊外側）
    loc='upper left'           # 錨點在左上角
)

# 設定 y 軸標籤為「人數」
plt.ylabel('人數')

# 顯示圖表
plt.show()

