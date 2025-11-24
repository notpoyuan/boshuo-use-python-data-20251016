# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 4-5_01_twoWay_ANOVA.py
作者: PoYuan Cheng
==================================================
"""

# Step 1：載入資料

import pandas as pd
from statsmodels.formula.api import ols
from statsmodels.stats.anova import anova_lm

# Step 1：載入資料
df = pd.read_csv("purchase_data.csv")
print(df.columns)


# Step 2：建立年齡層分類（因子A）
def categorize_age(age):
    if age <= 30:
        return '青年組'
    elif 31 <= age <= 50:
        return '壯年組'
    else:
        return '熟齡組'

# 將「年齡」欄位依年齡區間轉換為「年齡層」分類
# categorize_age 是事先定義的函式（依年齡劃分成「青年組」「中年組」「熟齡組」等）
df['年齡層'] = df['年齡'].apply(categorize_age)


# Step 3：建立 ANOVA 模型（含主效應與交互作用）
model = ols('購買金額 ~ C(性別) + C(年齡層) + C(性別):C(年齡層)', data=df).fit()
print(model.summary())

# Step 4：做 ANOVA 檢定
anova_table = anova_lm(model)
print(anova_table)

#%%
# Bonus ： 繪躻統計圖

import seaborn as sns
import matplotlib
import matplotlib.pyplot as plt



# 設定圖形風格（可選）
sns.set(style="whitegrid")
# 方法：設定中文字體（以微軟正黑體為例）
matplotlib.rcParams['font.family'] = 'Microsoft JhengHei'  # 微軟正黑體
# matplotlib.rcParams['font.family'] = 'MingLiU'  # 新細明體
# 或 macOS 用 'Heiti TC'，Linux 用 'AR PL UMing CN'

# 避免負號亂碼（很重要）
matplotlib.rcParams['axes.unicode_minus'] = False


# 繪製箱型圖
plt.figure(figsize=(10, 6))
sns.boxplot(x='年齡層', y='購買金額', hue='性別', data=df)

# 標題與座標軸
plt.title('不同年齡層與性別的購買金額分布', fontsize=14)
plt.xlabel('年齡層')
plt.ylabel('購買金額')
plt.legend(title='性別')

plt.tight_layout()
plt.show()


# 畫出交互作用圖：X軸是年齡層，線條是性別，Y軸是平均購買金額
from statsmodels.graphics.factorplots import interaction_plot
plt.figure(figsize=(8, 6))


interaction_plot(
    x=df['年齡層'], 
    trace=df['性別'], 
    response=df['購買金額'],
    colors=['blue', 'orange'], 
    markers=['o', 's'], 
    ms=8  # marker size
)

plt.title('年齡層 × 性別 對購買金額的交互作用圖', fontsize=14)
plt.xlabel('年齡層')
plt.ylabel('平均購買金額')
plt.grid(True)
plt.tight_layout()
plt.show()