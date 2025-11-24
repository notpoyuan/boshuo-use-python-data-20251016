# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 14-2_01_identify_sales_trend.py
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


# 2. 日期轉換與索引設定
df['date'] = pd.to_datetime(df['date'])
df.set_index('date', inplace=True)

# 3. 按月彙總（月份作為時間序列單位）
monthly_sales = df.resample('M').sum()

# 4. 繪製折線圖
plt.figure(figsize=(10, 4))
plt.plot(monthly_sales.index, monthly_sales['total_sales'], marker='o', linestyle='-', label='每月總銷售')
plt.title('每月銷售總額變化（Line Plot）')
plt.xlabel('月份')
plt.ylabel('總銷售額')
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

#%%

# 5. 加入移動平均線（3期）
monthly_sales['rolling_mean'] = monthly_sales['total_sales'].rolling(window=3).mean()

# 6. 折線圖 + 移動平均
plt.figure(figsize=(10, 4))
plt.plot(monthly_sales['total_sales'], marker='o', label='每月銷售')
plt.plot(monthly_sales['rolling_mean'], color='red', linestyle='--', label='3期移動平均')
plt.title('銷售總額與趨勢線（移動平均）')
plt.xlabel('月份')
plt.ylabel('總銷售額')
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

#%%

# 7. 年月分組條形圖（可選）
df['year_month'] = df.index.to_period('M')
grouped = df.groupby('year_month')['total_sales'].sum()

grouped.plot(kind='bar', figsize=(10,4), title='各月份總銷售條形圖')
plt.ylabel('銷售總額')
plt.xlabel('年月')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
