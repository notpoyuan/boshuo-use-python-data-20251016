# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 16-1_01_tips_preprocessing.py
作者: PoYuan Cheng
==================================================
"""

import seaborn as sns
import pandas as pd

# 從seaborn內建的資料集中載入"tips" 資料集，並存入變數df
df = sns.load_dataset("tips")

# 檢視前五筆資料
df.info()
df.head()



# 1. 基本描述統計資訊
# 可快速了解數值欄位的平均數、中位數、標準差等：
df.describe()

# 2. 類別欄位的分布
# 了解性別、吸菸、時間等欄位的分佈情形：
print(df["sex"].value_counts())
print(df["smoker"].value_counts())
print(df["day"].value_counts())
print(df["time"].value_counts())


# 3. 資料型別轉換（若需建模分析）
# 有些類別欄位建議轉成 category 型別以節省記憶體並利於建模：
# 檢查資料型態
print(df.dtypes)
cat_cols = ["sex", "smoker", "day", "time"]
df[cat_cols] = df[cat_cols].astype("category")

# 檢查是否有缺值
print(df.isnull().sum())

# 建立新欄位：小費比例 tip_pct
df["tip_pct"] = df["tip"] / df["total_bill"]

# 顯示前幾筆結果
df[["total_bill", "tip", "tip_pct"]].head()

# 將變量儲存成Pickle 格式
df.to_pickle("tips_cleaned.pkl")


# 重新讀取.pkl並用df.info()檢查格式是否一致
tips_df = pd.read_pickle("tips_cleaned.pkl")
tips_df.info()

df.to_csv("tips_cleaned.csv", index=False)   # 給非程式用戶
df.to_pickle("tips_cleaned.pkl")             # 給開發或模型用戶


