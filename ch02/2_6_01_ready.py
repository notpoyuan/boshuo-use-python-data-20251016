# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 2_6_01_ready.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 設定中文字型（避免圖表亂碼）
plt.rcParams['font.family'] = 'Microsoft JhengHei'  # 微軟正黑體
plt.rcParams['axes.unicode_minus'] = False  # 防止負號顯示亂碼

# 讀取資料
df = pd.read_csv('demo_data_with_missing_outliers.csv')
df.columns

###1、型別檢查 ###
# 檢查資料型別和基本信息
df.info()# 會列出每一欄位的型別和非缺失的資料數量


###2、缺失值報告 ###
# 查看每個欄位的缺失值比例
print("\n缺失值比例：")
# 輸出每個欄位的缺失值比例，並四捨五入到小數點後3位
print(df.isnull().mean().round(3))

###3、缺失值補值策略 ###
# 用不同策略填補缺失值
df['年齡'] = df['年齡'].fillna(df['年齡'].median())               # 用中位數補
df['購買金額'] = df['購買金額'].fillna(df['購買金額'].mean())     # 用平均補
df['促銷渠道'] = df['促銷渠道'].fillna(df['促銷渠道'].mode()[0])  # 用眾數補
df['購買日期'] = df['購買日期'].fillna(method='ffill')            # 用前值補
df['性別'] = df['性別'].fillna(df['性別'].mode()[0])             # 用眾數補
# 其他欄位也可依情況補固定值
df['教育程度'] = df['教育程度'].fillna('未知')

###4、型別修正策略 ###
# 購買日期欄位轉換為日期格式，若無法轉換則設為缺失值（'coerce' 會將無法轉換的值設為 NaT）
df['購買日期'] = pd.to_datetime(df['購買日期'], errors='coerce')  # 轉為日期格式
# 列舉可以當category型別的欄位名稱
category_cols = ['性別', '居住地', '教育程度', '促銷渠道']
# 逐一將這些欄位轉換為 'category' 型別（節省記憶體並提高效能）
# 當然你也可以各欄分別修正
for col in category_cols:
    df[col] = df[col].astype('category')

###5、離群值檢查（以「購買金額」為例） ###
# 用箱型圖方法篩選離群值
q1 = df['購買金額'].quantile(0.25)  # 計算第25百分位數（Q1）
q3 = df['購買金額'].quantile(0.75)  # 計算第75百分位數（Q3）
iqr = q3 - q1  # 計算四分位距（IQR）
lower = q1 - 1.5 * iqr  # 計算下界（Q1 - 1.5 * IQR）
upper = q3 + 1.5 * iqr # 計算上界（Q3 + 1.5 * IQR）

# 篩選出購買金額為離群值的資料（低於下界或高於上界）
df_outliers = df[(df['購買金額'] < lower) | (df['購買金額'] > upper)]
# 篩選出購買金額在上下界之間的資料（非離群值）
df_clean = df[(df['購買金額'] >= lower) & (df['購買金額'] <= upper)]

# 6、繪製 boxplot，一般是必要，資料視覺化
sns.boxplot(data=df, y='購買金額')  # 用箱型圖檢查購買金額的離群值
plt.title('購買金額 - 離群值檢查')  # 設定圖表標題plt.show()  # 顯示圖表
plt.show()

# 輸出離群值筆數
print(f"\n離群值筆數：{df_outliers.shape[0]} 筆")

### 7、儲存處理後資料 ###
# 儲存不含離群值的資料到新檔案
df_clean.to_csv('campaign_cleaned_no_outliers.csv', index=False, encoding='utf-8-sig')
# 儲存只包含離群值的資料到新檔案
df_outliers.to_csv('campaign_outliers.csv', index=False, encoding='utf-8-sig')

# 完成後輸出結果
print("\n資料清理完成，已輸出以下檔案：")
print("不含離群值資料：campaign_cleaned_no_outliers.csv")
print("離群值資料：campaign_outliers.csv")
