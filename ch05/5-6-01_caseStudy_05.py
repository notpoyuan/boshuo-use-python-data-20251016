# -*- coding: utf-8 -*-
"""

@author: user
"""

import pandas as pd
import statsmodels.formula.api as smf
import matplotlib.pyplot as plt
import seaborn as sns

# 挑戰任務 02：不同裝置的使用者行為一致嗎？


# 設定中文顯示（避免圖中文字變成亂碼）
plt.rcParams['font.sans-serif'] = ['Microsoft JhengHei']  # 微軟正黑體
plt.rcParams['axes.unicode_minus'] = False  # 正確顯示負號


# 讀取資料
df = pd.read_csv("rel_data.csv")

# 印出欄位名稱（確認欄位是否正確）
print(df.columns)


# 方法一：計算共變異數矩陣
# 計算共變異數（Covariance Matrix）
cov_matrix = df.cov(numeric_only=True)

# 篩選出與 Click_Through_Rate 有共變異性的變數
ctr_cov = cov_matrix['Click_Through_Rate'].sort_values(ascending=False)

print("與 Click_Through_Rate 的共變異數（Covariance）：")
print(ctr_cov)

# 方法二：可視化散佈圖

# 與 Ad_Spend 的共變異性
sns.scatterplot(data=df, x="Ad_Spend", y="Click_Through_Rate", hue="Device_Type", alpha=0.6)
plt.title("CTR vs Ad Spend")
plt.show()

# 與 Time_on_Site 的共變異性
sns.scatterplot(data=df, x="Time_on_Site", y="Click_Through_Rate", hue="Gender", alpha=0.6)
plt.title("CTR vs Time on Site")
plt.show()



