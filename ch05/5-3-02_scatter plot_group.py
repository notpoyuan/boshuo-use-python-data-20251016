# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 5-3-02_scatter plot_group.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 設定中文顯示（避免圖中文字變成亂碼）
plt.rcParams['font.sans-serif'] = ['Microsoft JhengHei']  # 微軟正黑體
plt.rcParams['axes.unicode_minus'] = False  # 正確顯示負號


# 讀取資料
df = pd.read_csv("rel_data.csv")

# 印出欄位名稱（確認欄位是否正確）
print(df.columns)


# 假設 df 已存在，含欄位 Ad_Spend, Click_Through_Rate, Device_Type

# --- 定義刪除離群值的函式 ---
def remove_outliers(df, column):
    """
    使用 IQR 方法刪除離群值
    """
    
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR
    return df[(df[column] >= lower) & (df[column] <= upper)]


# --- Step 2：對兩個變數都刪除離群值 ---
df = remove_outliers(df, 'Ad_Spend')
df = remove_outliers(df, 'Click_Through_Rate')


# 根據裝置類型分色繪圖
sns.scatterplot(data=df, x='Ad_Spend', y='Click_Through_Rate', hue='Device_Type')


# 加上標題與座標軸標籤（可用中文）
plt.title("廣告花費與點擊率的關係\n以裝置分組")
plt.xlabel("廣告花費")
plt.ylabel("點擊率")
plt.tight_layout()
plt.show()

# 根據地區分面板繪圖（Faceted Plot）
sns.lmplot(data=df, x='Ad_Spend', y='Click_Through_Rate', col='Region')
# 加上標題與座標軸標籤（可用中文）
plt.title("廣告花費與點擊率的關係\n以裝置分組")
plt.xlabel("廣告花費")
plt.ylabel("點擊率")
plt.tight_layout()
plt.show()


# 搭配迴歸線，觀察群體內部趨勢
# 你也可以結合hue與lmplot()一起使用，讓每個群體有自己的迴歸線：
sns.lmplot(data=df, x='Ad_Spend', y='Click_Through_Rate', hue='Gender')

plt.title("廣告花費與點擊率的關係\n以性別分組\n加趨勢線")
plt.xlabel("廣告花費")
plt.ylabel("點擊率")
plt.tight_layout()
plt.show()

