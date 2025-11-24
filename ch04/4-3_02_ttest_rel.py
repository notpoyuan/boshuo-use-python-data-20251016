# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 4-3_02_ttest_rel.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
from scipy.stats import ttest_rel, ttest_ind

df = pd.read_csv("rel_data.csv")

# 計算每位顧客在活動前後的消費金額差異（提升或減少）
# 將「活動後消費金額」減去「活動前消費金額」，結果儲存在新欄位「金額增減」
df['金額增減'] = df['活動後'] - df['活動前']
print(df)

# 分群：依照性別將資料拆成兩組
# 取得性別為「男」的資料，存成 male 資料框
male = df[df['性別'] == '男']
print(male)
# 取得性別為「女」的資料，存成 female 資料框
female = df[df['性別'] == '女']
print(female)

# 成對樣本 t 檢定：檢查「活動前後」是否有顯著差異
# 對「男性」群體進行成對樣本 t 檢定
# 比較同一群男性在活動「前」與「後」的消費金額是否有顯著改變
t_male, p_male = ttest_rel(male['活動後'], male['活動前'])

# 對「女性」群體也做相同的檢定
# 比較同一群女性在活動「前」與「後」的消費金額是否有顯著改變
t_female, p_female = ttest_rel(female['活動後'], female['活動前'])

# 獨立樣本 t 檢定：比較「金額增減」是否有性別差異
# 比較男性與女性在活動前後的「金額增減」是否具有顯著差異
# 使用 ttest_ind，因為男性與女性是兩組獨立的樣本
t_diff, p_diff = ttest_ind(male['金額增減'], female['金額增減'])


# 印出結果
print("檢定結果")
print(f"男性活動前後消費差異 p 值：{p_male:.4f}")
print(f"女性活動前後消費差異 p 值：{p_female:.4f}")
print(f"男女消費提升幅度差異 p 值：{p_diff:.4f}")
print(f"\n男性平均提升金額：{male['金額增減'].mean():.2f}")
print(f"女性平均提升金額：{female['金額增減'].mean():.2f}")

#%%
# 視覺化圖表
import seaborn as sns
import matplotlib.pyplot as plt
plt.rcParams['font.family'] = 'Microsoft JhengHei'  # 微軟正黑體，支援繁體中文
plt.rcParams['axes.unicode_minus'] = False  # 避免負號亂碼

# 1、活動前後消費金額比較（分性別）
# 將長格式資料重組為適合繪圖的樣子
df_melted = df.melt(id_vars='性別', value_vars=['活動前', '活動後'],
                    var_name='時間點', value_name='消費金額')

# 畫圖
plt.figure(figsize=(8, 6))
sns.barplot(data=df_melted, x='性別', y='消費金額', hue='時間點', ci='sd')

plt.title("促銷活動前後消費金額比較（依性別）")
plt.ylabel("平均消費金額（元）")
plt.xlabel("性別")
plt.legend(title="時間點")
plt.tight_layout()
plt.show()

# 2. 提升幅度差異比較
sns.boxplot(x='性別', y='金額增減', data=df)
plt.title("活動提升金額比較（男女）")
plt.ylabel("活動後 - 活動前")
plt.show()


