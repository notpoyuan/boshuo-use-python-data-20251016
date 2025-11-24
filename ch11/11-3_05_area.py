# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 11-3_05_area.py
作者: PoYuan Cheng
==================================================
"""

# 1. 匯入套件
import pandas as pd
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

# 2. 聚合分析：以平台 + 裝置 + 受眾為單位
# 選擇要視覺化的資料（只取前 6 組，避免圖擠在一起）
# 計算指標
df = pd.read_csv('example_data.csv', encoding='big5')
df['CTR'] = df['clicks'] / df['impressions'] * 100
df['CPC'] = df['ad_cost'] / df['clicks']
df['CPA'] = df['ad_cost'] / df['conversions']
df['ROI'] = (df['revenue'] - df['ad_cost']) / df['ad_cost'] * 100



# 以國家為單位，平均比較 ROI

# 1. 以「國家」為單位，計算 CTR、ROI 的平均值
df_country = df.groupby('country')[['CTR', 'ROI']].mean().reset_index()

# 2. 畫出 ROI 的長條圖
plt.figure(figsize=(10, 6))
sns.barplot(data=df_country, x='country', y='ROI', palette='coolwarm')

# 3. 圖表設定
plt.title('各地區平均 ROI 比較', fontsize=14)
plt.xlabel('地區')
plt.ylabel('平均 ROI (%)')
plt.xticks(rotation=45, ha='right')  # 國家名稱太多時，轉斜以避免擠在一起
plt.tight_layout()
plt.show()





# 兩張圖並排畫
fig, axes = plt.subplots(1, 2, figsize=(16, 6))

# CTR 長條圖
sns.barplot(data=df_country, x='country', y='CTR', ax=axes[0], palette='viridis')
axes[0].set_title('各國家平均 CTR')
axes[0].set_xlabel('國家')
axes[0].set_ylabel('CTR (%)')
axes[0].tick_params(axis='x', rotation=45)

# ROI 長條圖
sns.barplot(data=df_country, x='country', y='ROI', ax=axes[1], palette='coolwarm')
axes[1].set_title('各國家平均 ROI')
axes[1].set_xlabel('國家')
axes[1].set_ylabel('ROI (%)')
axes[1].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.show()



