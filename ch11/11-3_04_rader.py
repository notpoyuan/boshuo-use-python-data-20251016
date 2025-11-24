# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 11-3_04_rader.py
作者: PoYuan Cheng
==================================================
"""

# 1. 匯入套件
import pandas as pd
import numpy as np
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


# 用雷達圖一次看平台 + 裝置 + 族群 ROI 表現
# 問題：手機 or 電腦？學生 or 媽媽？哪個組合最賺錢？

# 2. 聚合分析：以平台 + 裝置 + 受眾為單位
# 選擇要視覺化的資料（只取前 6 組，避免圖擠在一起）
# 計算指標
df_group = pd.read_csv('example_data.csv', encoding='big5')
df_group['CTR'] = df_group['clicks'] / df_group['impressions'] * 100
df_group['CPC'] = df_group['ad_cost'] / df_group['clicks']
df_group['CPA'] = df_group['ad_cost'] / df_group['conversions']
df_group['ROI'] = (df_group['revenue'] - df_group['ad_cost']) / df_group['ad_cost'] * 100

# 加上組合名稱
df_group['組合'] = df_group['platform'] + '-' + df_group['device_type'] + '-' + df_group['audience_type']
data = df_group.head(6)

# 組合名稱（當作每個角）
labels = data['組合']
values = data['ROI']

# 計算角度（補尾讓雷達圖閉合）
angles = np.linspace(0, 2 * np.pi, len(labels), endpoint=False).tolist()
values = values.tolist()
values += [values[0]]
angles += [angles[0]]

# 畫圖
plt.figure(figsize=(6, 6))
ax = plt.subplot(111, polar=True)
ax.plot(angles, values, 'o-', linewidth=2)
ax.fill(angles, values, alpha=0.2)

# 設定角度對應的標籤
ax.set_thetagrids(np.degrees(angles[:-1]), labels)
ax.set_title('各廣告組合 ROI 比較（雷達圖）', fontsize=14)
ax.grid(True)

plt.tight_layout()
plt.show()
