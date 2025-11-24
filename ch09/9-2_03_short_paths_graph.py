# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 9-2_03_short_paths_graph.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 設定中文字型（以 Windows 的「微軟正黑體」為例）
plt.rcParams['font.family'] = 'Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False  # 避免負號顯示錯誤

# Step 1：載入與檢查資料
# 讀取資料

user_journeys = pd.read_csv('short_journey_events.csv')
user_journeys.info()

print("前三事件路徑 Top 10:")
print(user_journeys.head(10))


#%%

# 設定整體字體大小
plt.rcParams.update({
    'font.size': 14,        # 基本字體大小
    'axes.titlesize': 18,   # 標題字體大小
    'axes.labelsize': 16,   # x 和 y 軸標籤字體大小
    'xtick.labelsize': 14,  # x 軸刻度字體
    'ytick.labelsize': 14   # y 軸刻度字體
})


# 這段程式會幫你把「前 10 名的常見簡化路徑」畫成橫向長條圖，並在每條長條旁標示對應的次數。
df = user_journeys.head(10)

# 設定圖表大小為寬 10 吋、高 6 吋
plt.figure(figsize=(10, 6))
# 繪製水平長條圖
# x 對應「frequency」（出現次數），y 對應「short_path」（事件順序）
sns.barplot(
    data=df,
    x='frequency',
    y='short_path',
    hue='short_path',   # hue 指定為 short_path，代表每一列使用不同顏色
    palette='viridis',   # palette 使用 seaborn 提供的 "viridis" 調色盤
    dodge=False,   # dodge=False 表示不錯開 hue 群組，legend=False 則是不顯示圖例
    legend=False   #legend=False 則是不顯示圖例
)

# 標籤與標題
# 設定 X 軸與 Y 軸標籤文字與大小
plt.xlabel('出現次數（frequency）', fontsize=12)
plt.ylabel('事件順序（short_path）', fontsize=12)
plt.title('前10名常見的簡化用戶事件路徑', fontsize=18)

# 在每個長條圖的末端加上數值標籤
# 使用 iterrows() 逐筆讀取 df 中每一行的資料
for index, row in df.iterrows():
    # 在對應長條圖的尾端（x 值 + 0.5）加上數值文字
    # va='center' 表示文字垂直置中    
    plt.text(row['frequency'] + 0.5, index, str(row['frequency']), va='center')

plt.tight_layout()
plt.show()



