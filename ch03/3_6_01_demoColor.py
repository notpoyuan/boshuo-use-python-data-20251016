# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 3_6_01_demoColor.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 設定字型為微軟正黑體，避免顯示亂碼
plt.rcParams['font.family'] = 'Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False

# 假設資料
data = {'促銷渠道': ['Email', 'Email', '廣告', '廣告', '直銷', '直銷'],
        '購買金額': [541.75, 423.62, 373.05, 100.00, 428.19, 300.50]}

df = pd.DataFrame(data)

# # 使用Seaborn繪製條形圖
sns.set(style="whitegrid")
# 設定字型為微軟正黑體，避免顯示亂碼
plt.rcParams['font.family'] = 'Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False

plt.figure(figsize=(8, 6))
sns.barplot(x='促銷渠道', y='購買金額', data=df)

plt.title('促銷渠道的購買金額分佈', fontsize=16)
plt.xlabel('促銷渠道', fontsize=14)
plt.ylabel('購買金額', fontsize=14)
plt.show()

#%%
# 使用Seaborn繪製條形圖，選擇調色板
# 設定 seaborn 風格為白色網格背景，使圖表看起來更清爽
sns.set(style="whitegrid")
# 定義調色盤，使用 muted 色系，包含3種顏色
palette = sns.color_palette("muted", n_colors=3)

# 設定 matplotlib 使用支援中文的字型，避免中文亂碼
# 注意：一定要在設調色盤後，重設字型
plt.rcParams['font.family'] = 'Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False

plt.figure(figsize=(8, 6))
# 繪製長條圖，x 軸為促銷渠道，y 軸為購買金額，套用自訂調色盤
sns.barplot(x='促銷渠道', y='購買金額', data=df, palette=palette)

# 設定圖表標題，字體大小為16
plt.title('促銷渠道的購買金額分佈', fontsize=16)
plt.xlabel('促銷渠道', fontsize=14)
plt.ylabel('購買金額', fontsize=14)
plt.show()
