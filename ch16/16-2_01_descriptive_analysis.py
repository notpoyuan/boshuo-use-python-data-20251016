# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 16-2_01_descriptive_analysis.py
作者: PoYuan Cheng
==================================================
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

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

# 小費比例分布分析
# 觀察整體顧客給小費的分布情形，判斷是否存在異常值或偏態。

# 小費比例分布圖
plt.figure(figsize=(8, 4))
# 使用 seaborn 套件繪製小費比例（tip_pct）的直方圖
# - df["tip_pct"]：為我們先前新增的小費比例欄位（小費 / 總金額）
# - bins=30：將數值範圍切分為 30 個區間（柱狀）
# - kde=True：同時繪製 Kernel Density Estimation（核密度估計）曲線，以更平滑呈現分布趨勢
sns.histplot(df["tip_pct"], bins=30, kde=True)
plt.title("小費比例分佈圖")
plt.xlabel("小費與消費金額佔比")
plt.ylabel("人數")
plt.show()

#%%

# 午餐與晚餐的小費差異分析
# 檢視不同用餐時段是否會影響小費行為，評估促銷時間的安排策略。

# 以「用餐時段」(time) 分組，對小費比例 (tip_pct) 計算統計值
df.groupby("time")["tip_pct"].describe()
# df.groupby("time")["tip_pct"].describe().to_csv("aa.csv") 
# Boxplot 視覺化
# 繪製箱型圖，比較不同用餐時段的小費比例分布
sns.boxplot(x="time", y="tip_pct", data=df)
plt.title("午餐 vs 晚餐 小費比例比較")
plt.show()

#%%
# 星期幾與小費分析
# 了解一週中哪幾天的顧客較願意給小費，有助於行銷與排班策略設計。

# 計算每一天的小費比例平均
avg_tip_by_day = df.groupby("day")["tip_pct"].mean().reset_index()
# avg_tip_by_day.to_csv("aa.csv") 

# 繪製折線圖，顯示各星期的小費平均變化
sns.lineplot(data=avg_tip_by_day, x="day", y="tip_pct", marker="o")
plt.title("不同星期的小費比例平均")
plt.ylabel("Tip %")
plt.show()

#%%
# 性別與吸菸影響
# 不同顧客屬性是否影響小費？幫助制定更客製化的服務策略。
# FacetGrid 比較性別與吸菸交叉組合的小費分布

# 使用 seaborn 的 catplot（分類圖）繪製小費比例的箱型圖
# - x="sex"：橫軸為顧客性別（Male / Female）
# - y="tip_pct"：縱軸為小費比例（小費 / 總金額）
# - hue="smoker"：用顏色區分是否吸菸（Yes / No）
# - kind="box"：繪製箱型圖以顯示分布與中位數
g = sns.catplot(x="性跑", y="小費比", hue="smoker", data=df, kind="box")

# 設定圖表標題與位置調整
g.fig.suptitle("性別與吸菸狀態對小費的影響", y=1.03)

# 顯示圖表
plt.show()

#%%

# 小費與帳單金額、人數的關係
# 探討是否帳單金額越高、小費比例越高？人數是否稀釋了小費？


# 建立左右兩張子圖（1列2欄）
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# 繪製 total_bill vs tip_pct 的回歸圖
sns.regplot(x="total_bill", y="tip_pct", data=df, ax=axes[0])
axes[0].set_title("帳單金額與小費比例的關係")
axes[0].set_xlabel("Total Bill ($)")
axes[0].set_ylabel("Tip %")

# 繪製 size vs tip_pct 的回歸圖
sns.regplot(x="size", y="tip_pct", data=df, ax=axes[1])
axes[1].set_title("用餐人數與小費比例的關係")
axes[1].set_xlabel("用餐人數")
axes[1].set_ylabel("Tip %")

# 調整圖表間距
plt.tight_layout()
plt.show()




