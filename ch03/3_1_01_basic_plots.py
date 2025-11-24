# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 3_1_01_basic_plots.py
作者: PoYuan Cheng
==================================================
"""


# 套件引入方式的不同
# 匯入 Seaborn：用於繪製統計圖表，風格美觀、與 Pandas 整合良好
import seaborn as sns  # Seaborn
# 匯入 Matplotlib 的 pyplot 模組：底層繪圖工具，Seaborn 也依賴它繪圖
import matplotlib.pyplot as plt  # Matplotlib
# 匯入 Pandas：用於資料處理與分析，提供 DataFrame 結構
import pandas as pd  # Pandas

# 設定字型為微軟正黑體，避免顯示亂碼
plt.rcParams['font.family'] = 'Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False


# 載入範例資料
df = sns.load_dataset("tips")
# 取出要畫的欄位
data = df["total_bill"]


# 1、Pandas 版本
data.plot(kind="hist")
plt.show()

#2、Matplotlib 版本
plt.hist(data)
plt.show()

#3、 Seaborn 版本
sns.histplot(data)
plt.show()






