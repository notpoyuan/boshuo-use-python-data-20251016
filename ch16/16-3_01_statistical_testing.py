# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 16-3_01_statistical_testing.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import ttest_ind
from scipy.stats import f_oneway
import statsmodels.api as sm
from statsmodels.formula.api import ols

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

# 重新讀取.pkl並用df.info()檢查格式是否一致
df = pd.read_pickle("tips_cleaned.pkl")
df.info()

#**
# T 檢定：比較午餐與晚餐小費比例的差異

# 篩選午餐時段的小費比例資料
lunch = df[df["time"] == "Lunch"]["tip_pct"]

# 篩選晚餐時段的小費比例資料
dinner = df[df["time"] == "Dinner"]["tip_pct"]

# 執行獨立樣本T檢定（Welch's T-test，不假設等變異數）
t_stat, p_value = ttest_ind(lunch, dinner, equal_var=False)

# 輸出T統計量與P值，判斷兩組小費比例是否有顯著差異
print(f"T-statistic: {t_stat:.3f}, P-value: {p_value:.3f}")

#%%

# ANOVA分析：星期幾是否影響小費比例


# 依據欄位 day，將資料分成四組
thur = df[df["day"] == "Thur"]["tip_pct"]  # thur：星期四的小費比例
fri = df[df["day"] == "Fri"]["tip_pct"]
sat = df[df["day"] == "Sat"]["tip_pct"]
sun = df[df["day"] == "Sun"]["tip_pct"]

# 使用 f_oneway() 函數，將四組資料傳入進行單因子變異數分析
f_stat, p_value = f_oneway(thur, fri, sat, sun)

# 印出 F 值與 p 值，用以判斷是否拒絕虛無假設。
print(f"F-statistic: {f_stat:.3f}, P-value: {p_value:.3f}")


#%%

# 二因子ANOVA：「性別×吸菸」對小費的影響


# 建立線性模型，解釋變數為性別 (sex) 與吸菸狀態 (smoker)，並包含兩者的交互作用 (*)
# 目標變數是小費比例 (tip_pct)
model = ols("tip_pct ~ C(sex) * C(smoker)", data=df).fit()

# 進行二因子變異數分析 (Two-way ANOVA)，typ=2 表示使用Type II平方和方法
anova_table = sm.stats.anova_lm(model, typ=2)

# 輸出 ANOVA 結果表，包括主效應與交互作用的 F 值與 P 值
print(anova_table)
# anova_table.to_csv("aa.csv") 




