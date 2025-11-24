# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 4-6_01_TukeyHSD.py
作者: PoYuan Cheng
==================================================
"""

# Step 1：載入資料

# 匯入所需模組
import pandas as pd  # 用於資料讀取與處理的套件
from statsmodels.formula.api import ols  # 用於建立線性模型（OLS：最小平方法）
from statsmodels.stats.anova import anova_lm  # 用於執行變異數分析（ANOVA）

# Step 1：載入資料
# 使用 purchase_data_01.csv
df = pd.read_csv("purchase_data_01.csv")  # 從CSV檔案讀入顧客購買資料
# 你可以使用 df.head() 檢查前幾列資料，確認是否成功載入。
print(df.columns)  # 顯示資料的欄位名稱，確認資料格式與內容


# Step 2：建立年齡層分類（因子A）
def categorize_age(age):
    if age <= 30:
        return '青年組'
    elif 31 <= age <= 50:
        return '壯年組'
    else:
        return '熟齡組'

df['年齡層'] = df['年齡'].apply(categorize_age)

# Step 3：建立 ANOVA 模型（含主效應與交互作用）
model = ols('購買金額 ~ C(性別) + C(年齡層) + C(性別):C(年齡層)', data=df).fit()
print(model.summary())

# Step 4：做 ANOVA 檢定
anova_table = anova_lm(model)
print(anova_table)


# Step 5：找出平均客單價最高與最低的「性別 × 年齡層」族群組合
# 建立交互作用群組欄位（將「性別」與「年齡層」結合成一個欄位，方便分組分析）
df['群組'] = df['性別'] + '_' + df['年齡層']
print(df['群組'])

# 計算各組的平均購買金額
# df.groupby('群組')
#    將資料依照「群組」欄位（例如：男_青年組、女_熟齡組 等）分類。
# ['購買金額'].mean()
#    計算每個群組的平均購買金額（即客單價）。
# .sort_values(ascending=False)
#    將結果由高到低排序，方便找出：
#       平均花最多錢的族群
#       花費最低的族群
group_means = df.groupby('群組')['購買金額'].mean().sort_values(ascending=False)

# 輸出各組平均值，觀察客群的消費能力
print("各群組平均購買金額（由高至低）：")
print(group_means)

# 取出平均購買金額最高與最低的群組名稱與金額
highest = group_means.idxmax()
lowest = group_means.idxmin()
print(f"\n平均客單價最高的組合是：{highest}，金額為：{group_means.max():.2f}")
print(f"平均客單價最低的組合是：{lowest}，金額為：{group_means.min():.2f}")


# Step 6：事後分析 - Tukey's HSD
from statsmodels.stats.multicomp import pairwise_tukeyhsd

tukey_result = pairwise_tukeyhsd(endog=df['購買金額'],  # 應變數：連續型
                                 groups=df['群組'],   # 自變數：分類型（需三組以上才有意義）
                                 alpha=0.05)           # 顯著水準

# 輸出結果
print(tukey_result)


# Step 7：進行 Tukey’s HSD 檢定（針對「年齡層」這個變因）
# 最好先計算個組別的平均值，以免觀察錯誤
print(df.loc[df['年齡層'] == '青年組', '購買金額'].mean())
print(df.loc[df['年齡層'] == '壯年組', '購買金額'].mean())
print(df.loc[df['年齡層'] == '熟齡組', '購買金額'].mean())
tukey_result = pairwise_tukeyhsd(endog=df['購買金額'],  # 應變數：連續型
                                 groups=df['年齡層'],   # 自變數：分類型（需三組以上才有意義）
                                 alpha=0.05)           # 顯著水準

# 輸出結果
print(tukey_result)

#%%
# Bonus ： 繪製統計圖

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

#%%
# 若要視覺化結果
# 可以畫出各組平均購買金額：
plt.figure(figsize=(8,5))
sns.barplot(data=df, x='群組', y='購買金額', ci='sd', palette='Set3')
plt.title('各性別 × 年齡層 平均購買金額比較')
plt.xlabel('性別 × 年齡層')
plt.ylabel('平均購買金額（元）')
plt.xticks(rotation=45)
plt.show()

