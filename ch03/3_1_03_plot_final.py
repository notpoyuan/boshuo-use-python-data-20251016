# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 3_1_03_plot_final.py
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


#%%

# 設定字型為微軟正黑體，避免顯示亂碼
plt.rcParams['font.family'] = 'Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False



# Seaborn：美觀又簡潔
# 2. 使用 Seaborn 繪製直方圖
# bins=20: 設定直方圖的區間數為 20，這決定了每個長條的寬度
# kde=True: 開啟核密度估計（KDE），這會繪製一條平滑的曲線來顯示資料分佈的趨勢
# color='skyblue': 設定直方圖顏色為天藍色
sns.histplot(data, bins=20, kde=True, color='skyblue')
plt.title('Seaborn帳單金額分佈')     # 設定圖表的主標題，這裡是顯示為「帳單金額分佈」
plt.xlabel('帳單金額')        # 設定 X 軸的名稱（橫軸），標示這個軸代表「帳單金額」
plt.ylabel('人數')            # 設定 Y 軸的名稱（縱軸），表示每個金額範圍內的資料數量（數）
plt.show()                    # 顯示圖表，沒有這一行圖是不會顯示出來的



# Pandas：快速查看資料分佈
# 3. 使用 Pandas 繪製直方圖
# 使用 pandas 的 plot() 函數來繪製直方圖
# kind='hist' 表示我們繪製的是直方圖
# bins=20 設定了直方圖的區間數目（也就是將購買金額範圍分成 20 段）
# color='orange' 設定直方圖的顏色為橙色
# edgecolor='black' 設定直方圖邊框顏色為黑色，讓每個區間更明顯
sns.histplot(data, bins=20, kde=True, color='skyblue')
plt.title('Seaborn帳單金額分佈')     # 設定圖表的主標題，這裡是顯示為「帳單金額分佈」
plt.xlabel('帳單金額')        # 設定 X 軸的名稱（橫軸），標示這個軸代表「帳單金額」
plt.ylabel('人數')            # 設定 Y 軸的名稱（縱軸），表示每個金額範圍內的資料數量（數）
plt.show()                    # 顯示圖表，沒有這一行圖是不會顯示出來的

# Matplotlib：高彈性繪圖控制
# 4. 使用 Matplotlib 繪製直方圖
# 使用 Matplotlib 的 hist() 函數來繪製直方圖
# bins=20 設定了直方圖的區間數目（將購買金額範圍分成 20 段）
# color='lightgreen' 設定直方圖的顏色為淺綠色
# edgecolor='black' 設定直方圖邊框顏色為黑色，讓每個區間邊界更加明顯
sns.histplot(data, bins=20, kde=True, color='skyblue')
plt.title('Seaborn帳單金額分佈')     # 設定圖表的主標題，這裡是顯示為「帳單金額分佈」
plt.xlabel('帳單金額')        # 設定 X 軸的名稱（橫軸），標示這個軸代表「帳單金額」
plt.ylabel('人數')            # 設定 Y 軸的名稱（縱軸），表示每個金額範圍內的資料數量（數）
plt.show()                    # 顯示圖表，沒有這一行圖是不會顯示出來的
