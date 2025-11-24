# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 3_4_01_relation_plots.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 設定字型為微軟正黑體，避免顯示亂碼
plt.rcParams['font.family'] = 'Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False

# 建立範例資料（月份 vs 銷售額）
df = pd.DataFrame({
    '月份': pd.date_range(start='2025-01-01', periods=12, freq='ME'),
    '銷售額': [120, 150, 170, 200, 180, 210, 230, 250, 240, 260, 280, 300]
})

#%%
# 3-5-1折線圖Line Plot—時間序列的首選
# 折線圖
plt.figure(figsize=(10,4))
sns.lineplot(data=df, x='月份', y='銷售額', marker='o')
plt.title('月銷售額折線圖')
plt.ylabel('銷售額')
plt.xlabel('月份')
plt.xticks(rotation=45)
plt.grid(True)
plt.show()

#%%
# 3-5-2面積圖Area Plot—累積量級與趨勢的直觀呈現
# 面積圖
plt.figure(figsize=(10,4))
plt.fill_between(df['月份'], df['銷售額'], color='skyblue', alpha=0.4)
plt.plot(df['月份'], df['銷售額'], marker='o', color='blue')
plt.title('月銷售額面積圖')
plt.ylabel('銷售額')
plt.xlabel('月份')
plt.xticks(rotation=45)
plt.grid(True)
plt.show()


#%%

# 3-5-3 實戰應用——揭開「網站流量 × 廣告支出 × 銷售額」的動態趨勢關係
# 建立虛擬資料
data = {
    '月份': ['1月','2月','3月','4月','5月','6月','7月','8月','9月','10月','11月','12月'],
    '訪客數': [12000, 13500, 15000, 17000, 16000, 15500, 18000, 21000, 23000, 26000, 30000, 32000],
    '廣告費': [50, 55, 60, 70, 68, 65, 80, 90, 95, 100, 110, 120],
    '銷售額': [180, 190, 210, 240, 220, 215, 250, 280, 310, 350, 400, 450]
}
df = pd.DataFrame(data)

# 設定風格
sns.set(style="white", font='Microsoft JhengHei')

fig, ax1 = plt.subplots(figsize=(10,6))

# 第一個 Y 軸：訪客數
sns.lineplot(data=df, x='月份', y='訪客數', marker='o', color='steelblue', label='網站流量（人次）', ax=ax1)
ax1.set_ylabel('網站流量（人次）', color='steelblue')
ax1.tick_params(axis='y', labelcolor='steelblue')

# 第二個 Y 軸：廣告費與銷售額
ax2 = ax1.twinx()
sns.lineplot(data=df, x='月份', y='廣告費', marker='s', color='orange', label='廣告支出（萬元）', ax=ax2)
sns.lineplot(data=df, x='月份', y='銷售額', marker='^', color='green', label='銷售額（萬元）', ax=ax2)
ax2.set_ylabel('金額（萬元）', color='green')
ax2.tick_params(axis='y', labelcolor='green')

# 標題與圖例
plt.title('2025年網站流量 × 廣告支出 × 銷售額趨勢圖')

# 合併圖例（需手動整合兩邊的圖例）
lines, labels = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax2.legend(lines + lines2, labels + labels2, loc='upper left')

plt.show()



