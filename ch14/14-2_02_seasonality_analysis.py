# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 14-2_02_seasonality_analysis.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import matplotlib.pyplot as plt

# 設定中文字型（以 Windows 的「微軟正黑體」為例）
plt.rcParams['font.family'] = 'Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False  # 避免負號顯示錯誤
# 設定整體字體大小
plt.rcParams.update({
    'font.size': 14,        # 基本字體大小
    'axes.titlesize': 18,   # 標題字體大小
    'axes.labelsize': 16,   # x 和 y 軸標籤字體大小
    'xtick.labelsize': 14,  # x 軸刻度字體
    'ytick.labelsize': 14   # y 軸刻度字體
})

# 讀取資料
df = pd.read_csv('sales_data.csv')


df['date'] = pd.to_datetime(df['date'])  # 確保日期格式
df.set_index('date', inplace=True)

# Step 1: 按季度和類別彙總銷售數據
df['year_quarter'] = df.index.to_period('Q')  # 轉換為季度period
quarterly_sales = df.groupby(['year_quarter', 'category'])['total_sales'].sum().unstack()
print(quarterly_sales)

# Step 2: 繪製每季度各產品類別銷售額
plt.figure(figsize=(12, 6))
quarterly_sales.plot(kind='bar', stacked=False)  # 堆疊條形圖為 False，顯示各產品類別的單獨條形
plt.title('每季度各產品類別銷售額')
plt.xlabel('季度')
plt.ylabel('銷售總額')
plt.xticks(rotation=45)
# 將圖例放到圖表外部
plt.legend(title='產品類別', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()

#%%
# Step 4: 年度季度比較圖 - 堆疊條形圖
# 進一步看每年同季度銷售變化
df['year'] = df.index.year
df['quarter'] = df.index.quarter
quarterly_comparison = df.groupby(['year', 'quarter'])['total_sales'].sum().unstack()

# 繪製堆疊條形圖，顯示不同年份的銷售比較
quarterly_comparison.plot(kind='bar', stacked=True, figsize=(10,6))
plt.title('年度季度銷售比較（堆疊條形圖）')
plt.xlabel('年份')
plt.ylabel('銷售總額')
plt.legend(title='季別')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()





