# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 5-6-01_caseStudy_02.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 範例 2：學習時間 vs 考試成績（反直覺負相關）


# 設定中文顯示（避免圖中文字變成亂碼）
plt.rcParams['font.sans-serif'] = ['Microsoft JhengHei']  # 微軟正黑體
plt.rcParams['axes.unicode_minus'] = False  # 正確顯示負號


# 讀取資料
df_study_fail = pd.read_csv("df_study_fail.csv")

# 印出欄位名稱（確認欄位是否正確）
print(df_study_fail.columns)

# 計算皮爾森相關係數
correlation = df_study_fail.corr()
print(df_study_fail.corr())

# 繪製散佈圖
plt.figure()
sns.scatterplot(data=df_study_fail, x="Study_Hours", y="Exam_Score")
plt.title(f"學習時間 vs 考試成績（低效學習情境）\n皮爾森相關係數: {correlation.iloc[0, 1]:.2f}")
plt.xlabel("每週學習時數")
plt.ylabel("考試分數")
plt.tight_layout()
plt.show()



