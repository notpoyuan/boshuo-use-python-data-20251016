# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 11-3_03_roi.py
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

# 1. 載入資料
df = pd.read_csv('example_data.csv', encoding='big5')
df.columns


# 11-3-4追蹤ROI是否穩定上升

# 假設你已經有 ROI 欄位，若還沒有：
df['ROI'] = (df['revenue'] - df['ad_cost']) / df['ad_cost'] * 100

# 確保日期欄位是 datetime 格式
df['date'] = pd.to_datetime(df['date'])

# 計算每日 ROI 平均
df_roi = df.groupby('date')['ROI'].mean().reset_index()

# 繪圖
plt.figure(figsize=(10, 6))
sns.lineplot(data=df_roi, x='date', y='ROI', marker='o')

# 美化圖表
plt.title('每日平均 ROI 趨勢', fontsize=14)
plt.xlabel('日期', fontsize=12)
plt.ylabel('平均 ROI (%)', fontsize=12)
plt.xticks(rotation=45)  # 日期標籤旋轉，避免重疊
plt.grid(True)
plt.tight_layout()
plt.show()


