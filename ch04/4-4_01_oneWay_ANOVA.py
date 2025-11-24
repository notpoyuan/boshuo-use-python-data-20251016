# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 4-4_01_oneWay_ANOVA.py
作者: PoYuan Cheng
==================================================
"""

# 匯入必要的套件
import pandas as pd                # 用於資料處理與分析的函式庫（pandas）
import scipy.stats as stats        # 提供統計檢定方法（如 t-test、ANOVA 等）
import matplotlib.pyplot as plt    # 繪圖用的基礎函式庫（matplotlib）
import seaborn as sns              # 更美觀的統計視覺化工具（seaborn）

# 讀取本地端的 CSV 檔案，建立成一個 DataFrame 物件
df = pd.read_csv("purchase_data.csv")
# 顯示前五筆資料，快速查看資料結構與欄位內容
# 可幫助你確認每一欄的資料型態是否正確（例如：日期有沒有被誤讀成字串）。
print(df.head(5))  
# 顯示資料集中的所有欄位名稱
# df.columns：方便你了解資料表中有哪些欄位，後續可用於篩選、轉換或分析。
print(df.columns)

# Step 1：建立年齡組
# 根據顧客年齡，分為以下三組：
# 青年組：30歲以下
# 壯年組：31～50歲
# 熟齡組：51歲以上
# 定義一個函式，用來根據年齡將顧客分類為特定的年齡組
def categorize_age(age):
    if age <= 30:  # 如果年齡小於等於 30 歲，分類為「青年組」
        return '青年組'
    elif 31 <= age <= 50:  # 如果年齡在 31 到 50 歲之間，分類為「壯年組」
        return '壯年組'
    else:    # 如果年齡大於 50 歲，分類為「熟齡組」
        return '熟齡組'

# 對資料框 df 中的「年齡」欄位套用 categorize_age 函式，建立新的「年齡組」欄位
# apply() 是 pandas 中非常實用的資料處理方法，能將自訂函式應用到資料欄位中的每一個值。
# 最後這行程式會在 df 中新增一個名為 年齡組 的新欄位，裡面是根據年齡對應的組別（青年組、壯年組、熟齡組）。
df['年齡組'] = df['年齡'].apply(categorize_age)
# 查看對照結果
print(df[['年齡', '年齡組']])

# Step 2：觀察各組平均值
# 使用 groupby() 依據「年齡組」進行分組，針對每一組計算「購買金額」的平均值
group_means = df.groupby('年齡組')['購買金額'].mean()
# 印出各年齡組的平均購買金額，以利初步觀察不同年齡層的消費差異
# groupby('年齡組')：將資料依照「年齡組」分類（如青年組、壯年組、熟齡組）。
# ['購買金額'].mean()：對每個年齡組計算其「購買金額」欄位的平均值。
# 此步驟有助於你在執行 ANOVA 之前，先大致了解各組間的消費水準差異。
print("各年齡組平均購買金額：")
print(group_means)

# Step 3：準備資料做 ANOVA
# 將資料依照「年齡組」進行分組，將每組的「購買金額」整理成 list
# 最終會產出一個 list of lists（每組一個購買金額列表）
# groupby(...).apply(list)：會讓每個年齡組變成一個購買金額清單。
#       例如：{'青年組': [2000, 2500, 1800], '壯年組': [...], ...}
# .values：會取出這些 list 的值，形成 list of lists 結構，可作為 f_oneway() 的輸入。
grouped_data = df.groupby('年齡組')['購買金額'].apply(list).values
# 可觀察每個年齡組對應的購買金額 list
print(df.groupby('年齡組')['購買金額'].apply(list))
# grouped_data是打包後的資料
print(grouped_data)

# Step 4：One-way ANOVA
# 將各組的購買金額資料展開為獨立參數（使用 * 運算符）
# 進行 ANOVA 檢定，以判斷各年齡組的平均購買金額是否有顯著差異

# grouped_data 是一個 list of lists，本質上是一個參數，但裡面裝了多組資料。
# f_oneway需要是多組的資料，例如stats.f_oneway(group1, group2, group3, ...)
# 但f_oneway(grouped_data)會把整個 grouped_data 當成「一組資料」，而不是多組
# *grouped_data是Python 的解包語法，把參數內容分成多組資料當作多個參數傳入 f_oneway()。
f_stat, p_value = stats.f_oneway(*grouped_data)
# 輸出 ANOVA 檢定的結果
print("\nANOVA 結果：")    # 顯示標題，\n 表示換行
# 印出 F 統計量，保留兩位小數
print(f"F值：{f_stat:.2f}")
# 印出 p 值，保留四位小數
print(f"p值：{p_value:.4f}")