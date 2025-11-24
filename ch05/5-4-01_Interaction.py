# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 5-4-01_Interaction.py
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


# 範例場景：裝置×廣告花費對點擊率的交互作用
# 使用 Seaborn 繪製帶有回歸線的散點圖 (linear model plot)
sns.lmplot(
    data=df,                 # 資料來源 DataFrame
    x='Ad_Spend',            # X 軸變數：廣告支出 (Ad_Spend)
    y='Click_Through_Rate',  # Y 軸變數：點擊率 (Click_Through_Rate)
    hue='Device_Type'        # 依裝置類型 (Device_Type) 區分顏色
)

# 加上標題與座標軸標籤（可用中文）
plt.title("廣告花費與點擊率的關係\n以裝置分組")
plt.xlabel("廣告花費")
plt.ylabel("點擊率")
plt.tight_layout()
plt.show()


# 範例場景：裝置×廣告花費對點擊率的交互作用----有交互作用
# 讀取資料
df_interaction = pd.read_csv("rel_data_01.csv")


# 範例場景：裝置×廣告花費對點擊率的交互作用
# 使用 Seaborn 繪製帶有回歸線的散點圖 (linear model plot)
sns.lmplot(
    data=df_interaction,                 # 資料來源 DataFrame
    x='Ad_Spend',            # X 軸變數：廣告支出 (Ad_Spend)
    y='Click_Through_Rate',  # Y 軸變數：點擊率 (Click_Through_Rate)
    hue='Device_Type'        # 依裝置類型 (Device_Type) 區分顏色
)

# 加上標題與座標軸標籤（可用中文）
plt.title("廣告花費與點擊率的關係\n以裝置分組")
plt.xlabel("廣告花費")
plt.ylabel("點擊率")
plt.tight_layout()
plt.show()



#%%

import statsmodels.formula.api as smf

# 使用 OLS (Ordinary Least Squares, 普通最小平方法) 建立迴歸模型
# 無交互作用的報告
model = smf.ols(
    formula='Click_Through_Rate ~ Ad_Spend * Device_Type',  # 迴歸公式
    data=df    # 無交互作用  
).fit()  # 擬合模型

# 輸出模型摘要結果 (迴歸係數、顯著性、模型表現等資訊)
print(model.summary())

#%%
# 有交互作用的報告
model = smf.ols(
    formula='Click_Through_Rate ~ Ad_Spend * Device_Type',  # 迴歸公式
    data=df_interaction    # 有交互作用 
).fit()  # 擬合模型

# 輸出模型摘要結果 (迴歸係數、顯著性、模型表現等資訊)
print(model.summary())