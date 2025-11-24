# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 6-3_02_ols.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.formula.api as smf

# 設定中文字型（以 Windows 的「微軟正黑體」為例）
plt.rcParams['font.family'] = 'Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False  # 避免負號顯示錯誤

# Step 1：載入與檢查資料
# 讀取資料
df = pd.read_csv('ideal_coffeeShop_data.csv')

# 確認欄位與資料
print(df.head())
print(df.dtypes)

# Step 2：建立多變數線性回歸模型
model_multi = smf.ols(
    "spending ~ visits + age + C(membership) + used_coupon + joined_loyalty", 
    data=df
).fit()

# Step 3：顯示模型摘要結果
print(model_multi.summary())


# Step 4：建立預測用資料（模擬一位新顧客）
# 假設：來店 6 次，35 歲，金卡會員，有使用折價券、有參加集點
new_customer = pd.DataFrame({
    'visits': [6],
    'age': [35],
    'membership': ['金'],
    'used_coupon': [1],
    'joined_loyalty': [1]
})

# Step 5：進行預測
predicted = model_multi.predict(new_customer)
print(f"\n預測這位顧客的月消費金額為：{predicted[0]:.2f} 元")

# Step 6：視覺化分析補充

# 範例：比較模型預測與實際消費金額
# 預測 vs 實際（可選擇加上）
# 將模型預測的消費金額加入原始資料中，新增一欄位 'predicted_spending'
df['predicted_spending'] = model_multi.predict(df)

# 建立圖表，設定大小為 8 x 5 吋
plt.figure(figsize=(8, 5))

# 繪製散佈圖：X 軸為實際消費金額，Y 軸為模型預測的消費金額
sns.scatterplot(x='spending', y='predicted_spending', data=df)

# 加入一條「理想預測線」：若預測完全準確，點會落在這條線上
# 這條紅色虛線代表「預測 = 實際」的理想狀態
plt.plot(
    [df['spending'].min(), df['spending'].max()],  # x 軸範圍：資料中的最小值到最大值
    [df['spending'].min(), df['spending'].max()],  # y 軸範圍：與 x 相同，形成對角線
    'r--'  # 線條樣式：紅色虛線（red dashed line）
)

# 設定圖表標題與標籤
plt.title('實際 vs 預測消費金額')
plt.xlabel('實際消費金額')
plt.ylabel('預測消費金額')

# 加上網格線，幫助視覺對齊與判讀
plt.grid(True)

# 顯示圖表
plt.show()


#%%
# 顧客來店次數 vs 消費金額
plt.figure(figsize=(8, 5))
sns.regplot(data=df, x='visits', y='spending', line_kws={'color': 'red'})
plt.title('來店次數 vs 消費金額')
plt.xlabel('來店次數 (visits)')
plt.ylabel('消費金額 (spending)')
plt.grid(True)
plt.show()

# 會員等級與消費金額
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x='membership', y='spending', order=['普通', '銀', '金', '白金'])
plt.title('不同會員等級的消費金額分布')
plt.xlabel('會員等級')
plt.ylabel('消費金額')
plt.grid(True)
plt.show()