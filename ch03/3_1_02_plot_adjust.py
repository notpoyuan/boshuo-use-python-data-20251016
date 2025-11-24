# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 3_1_02_plot_adjust.py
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



# Seaborn：美觀又簡潔
sns.histplot(data)
plt.title('Seaborn帳單金額分佈')     # 設定圖表的主標題，這裡是顯示為「購買金額分佈」
plt.xlabel('帳單金額')        # 設定 X 軸的名稱（橫軸），標示這個軸代表「購買金額」
plt.ylabel('人數')            # 設定 Y 軸的名稱（縱軸），表示每個金額範圍內的資料數量（頻率）
plt.show()                    # 顯示圖表，沒有這一行圖是不會顯示出來的



# Pandas：快速查看資料分佈
data.plot(kind='hist')
plt.title('Pandas帳單金額分佈')     # 設定圖表的主標題，這裡是顯示為「購買金額分佈」
plt.xlabel('帳單金額')        # 設定 X 軸的名稱（橫軸），標示這個軸代表「購買金額」
plt.ylabel('人數')            # 設定 Y 軸的名稱（縱軸），表示每個金額範圍內的資料數量（頻率）
plt.show()                    # 顯示圖表，沒有這一行圖是不會顯示出來的

# Matplotlib：高彈性繪圖控制
plt.hist(data)
plt.title('Matplotlib帳單金額分佈')     # 設定圖表的主標題，這裡是顯示為「購買金額分佈」
plt.xlabel('帳單金額')        # 設定 X 軸的名稱（橫軸），標示這個軸代表「購買金額」
plt.ylabel('人數')            # 設定 Y 軸的名稱（縱軸），表示每個金額範圍內的資料數量（頻率）
plt.show()                    # 顯示圖表，沒有這一行圖是不會顯示出來的

