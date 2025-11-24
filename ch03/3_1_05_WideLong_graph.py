# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 3_1_05_WideLong_graph.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 設定字型為微軟正黑體，避免顯示亂碼
plt.rcParams['font.family'] = 'Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False


# 建立長格式資料
df_long = pd.DataFrame({
    '顧客': ['A', 'A', 'B', 'B', 'C', 'C'],
    '產品': ['飲料', '蛋餅', '飲料', '蛋餅', '飲料', '蛋餅'],
    '金額': [100, 150, 200, 250, 300, 350]
})

# 將長格式轉寬格式
df_wide = df_long.pivot(index='顧客', columns='產品', values='金額')


# -----------------------------
# 長格式資料：Barplot
plt.figure(figsize=(6,4))
sns.barplot(data=df_long, x='顧客', y='金額', hue='產品')
plt.title('長格式資料 - Barplot')
plt.xlabel('顧客')
plt.ylabel('金額')
plt.show()


# -----------------------------
# 寬格式資料：Heatmap
plt.figure(figsize=(6,4))
sns.heatmap(df_wide, annot=True, fmt='d', cmap='YlGnBu')
plt.title('寬格式資料 - Heatmap')
plt.xlabel('產品')
plt.ylabel('顧客')
plt.show()


# -----------------------------
# 繪圖
fig, axes = plt.subplots(1, 2, figsize=(12,5))

# 長格式資料：Barplot
sns.barplot(data=df_long, x='顧客', y='金額', hue='產品', ax=axes[0])
axes[0].set_title('長格式資料 - Barplot')

# 寬格式資料：Heatmap
sns.heatmap(df_wide, annot=True, fmt='d', cmap='YlGnBu', ax=axes[1])
axes[1].set_title('寬格式資料 - Heatmap')

plt.tight_layout()
plt.show()





