# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 15-3_04_customer.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

import seaborn as sns
import matplotlib.pyplot as plt
# 設定中文顯示（避免圖中文字變成亂碼）
plt.rcParams['font.sans-serif'] = ['Microsoft JhengHei']  # 微軟正黑體
plt.rcParams['axes.unicode_minus'] = False  # 正確顯示負號

# === Step 1. 建立顧客消費資料 ===
data = {
    '顧客': ['A', 'B', 'C', 'D', 'E'],
    '食品': [0.5, 0.4, 0.1, 0.45, 0.52],
    '服飾': [0.2, 0.3, 0.1, 0.25, 0.18],
    '家電': [0.2, 0.2, 0.6, 0.15, 0.20],
    '旅遊': [0.1, 0.1, 0.2, 0.15, 0.10]
}
df = pd.DataFrame(data)
print("顧客消費分布：")
print(df)

# === Step 2. 把「顧客」以外的欄位轉成特徵向量 ===
features = df[['食品', '服飾', '家電', '旅遊']]

# === Step 3. 計算各顧客之間的餘弦相似度 ===
cos_sim_matrix = cosine_similarity(features)

# === 如必要，可繪製熱力圖 ===
plt.figure(figsize=(7, 5))
sns.heatmap(cos_sim_matrix, annot=True, cmap='Pastel1', fmt=".3f", linewidths=0.5)
plt.title("顧客間餘弦相似度熱力圖", fontsize=14)
plt.xlabel("顧客")
plt.ylabel("顧客")
plt.show()



# 轉成 DataFrame 方便閱讀
cos_sim_df = pd.DataFrame(cos_sim_matrix, index=df['顧客'], columns=df['顧客'])
print("\n顧客間的餘弦相似度：")
print(cos_sim_df.round(3))

# === Step 4. 找出與顧客 A 最相似的顧客 ===
target = 'A'
similar_customers = cos_sim_df[target].sort_values(ascending=False)
print(f"\n與顧客 {target} 最相似的前幾位：")
print(similar_customers[1:])  # 排除自己（A 對 A）



