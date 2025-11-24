# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 16-4_01_regression_modeling.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import matplotlib.pyplot as plt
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



# 建立線性回歸模型公式
# tip_pct 是我們要預測的目標（小費比例）
# total_bill 與 size 是連續型變數（帳單總金額與用餐人數）
# C(sex)、C(smoker)、C(time)、C(day) 是類別變數，使用 C() 包裝以進行虛擬變數轉換
# C(sex) * C(smoker) 表示要納入性別與吸菸的「主效應」與「交互作用」
formula = 'tip_pct ~ total_bill + size + C(sex) * C(smoker) + C(time) + C(day)'

# 使用 OLS（普通最小平方法）建立回歸模型
# - ols() 是 statsmodels 套件中的公式式建模語法（類似 R）
# - .fit() 表示進行模型擬合（計算回歸係數）
model = ols(formula, data=df).fit()

# 顯示回歸模型的摘要結果，包括係數、P值、R²等統計指標
print(model.summary())

