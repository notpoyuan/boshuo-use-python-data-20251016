# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 6-4_03_VIF.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd

# Step 1：載入與檢查資料
# 讀取資料
df = pd.read_csv('ideal_coffeeShop_data.csv')

# 確認欄位與資料
print(df.head())
print(df.dtypes)

# 共線性檢查（Multicollinearity）
# 匯入 VIF 函式，用於檢查多重共線性（Variance Inflation Factor）
from statsmodels.stats.outliers_influence import variance_inflation_factor

# ======================================================
# Step 1. 類別變數轉換（One-Hot Encoding）
# ======================================================

# 將原始資料 df 中的「membership（會員等級）」欄位轉換為虛擬變數
# 目的：讓回歸模型能處理類別型資料（因為 OLS 只能處理數值型變數）
df_encoded = pd.get_dummies(
    df,                          # 原始資料集
    columns=['membership'],      # 指定要轉換的類別欄位
    drop_first=True,             # 刪除第一個類別以避免 Dummy Variable Trap（共線性問題）
    dtype=int                    # 強制轉為 int 型別（預設是 uint8，有時會導致型別不一致）
)

# 範例轉換結果：
# 原本 membership 有四種類別 → 普通、銀、金、白金
# 轉換後會生成三個欄位：
#   membership_銀、membership_金、membership_白金
# 「普通」會員會被自動視為基準類別（被刪除）

# ======================================================
# Step 2. 建立解釋變數矩陣 X
# ======================================================

# 從編碼後的資料集中挑選要檢查共線性的變數
# 這些變數都會是多變數回歸模型中的「自變數」
X = df_encoded[['visits',           # 來店次數
                'age',              # 年齡
                'used_coupon',      # 是否使用折價券（0/1）
                'joined_loyalty',   # 是否參加集點活動（0/1）
                'membership_銀',     # 會員等級：銀卡（基準為普通會員）
                'membership_金',     # 會員等級：金卡
                'membership_白金']]  # 會員等級：白金

# ======================================================
# Step 3. 計算各變數的 VIF 值
# ======================================================

# 建立一個空的 DataFrame，用來存放結果
vif = pd.DataFrame()

# 使用列表推導式，針對 X 中的每個變數計算其 VIF 值
# 公式：VIF_i = 1 / (1 - R_i^2)
# 表示：若該變數可被其他變數高度解釋，R_i^2 會高 → VIF 也會高
vif['VIF'] = [variance_inflation_factor(X.values, i) for i in range(X.shape[1])]

# 加入對應的變數名稱，方便閱讀
vif['variable'] = X.columns

# ======================================================
# Step 4. 查看結果
# ======================================================

# 印出各變數的 VIF 值
# 觀察每個變數是否存在過高共線性（一般建議 < 10 為可接受範圍）
print(vif)


