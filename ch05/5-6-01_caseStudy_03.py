# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 5-6-01_caseStudy_03.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 範例 3 進階版：工時 vs 幸福感（倒U型關係）


# 設定中文顯示（避免圖中文字變成亂碼）
plt.rcParams['font.sans-serif'] = ['Microsoft JhengHei']  # 微軟正黑體
plt.rcParams['axes.unicode_minus'] = False  # 正確顯示負號

np.random.seed(42)

# 模擬工時（5~70小時）
work_hours = np.random.uniform(5, 70, 200)

# 模擬幸福感：倒U型，峰值在 40 小時附近
happiness = -0.02 * (work_hours - 40)**2 + 8 + np.random.normal(0, 0.5, size=200)

# 建立 DataFrame
df_curve = pd.DataFrame({
    'Work_Hours': work_hours,
    'Happiness_Score': happiness
})

# 計算皮爾森相關係數
correlation = df_curve.corr()
print(correlation)
# 視覺化
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df_curve, x='Work_Hours', y='Happiness_Score', alpha=0.6)
sns.regplot(data=df_curve, x='Work_Hours', y='Happiness_Score', order=2, ci=None, line_kws={"color": "red"})
plt.title("工時與幸福感：非線性倒U型關係")
plt.xlabel("每週工作時數")
plt.ylabel("幸福感指數")
plt.tight_layout()
plt.show()


