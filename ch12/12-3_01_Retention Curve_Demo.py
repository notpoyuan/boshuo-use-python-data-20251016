# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 12-3_01_Retention Curve_Demo.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import matplotlib.pyplot as plt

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


# 模擬不同留存曲線類型的 retention data（7-day retention）
import numpy as np
days = np.arange(0, 8)

retention_curves = {
    "快速下滑型": [1.0, 0.4, 0.2, 0.1, 0.05, 0.02, 0.01, 0.0],
    "穩定攤平型": [1.0, 0.7, 0.6, 0.55, 0.5, 0.5, 0.49, 0.48],
    "波浪型": [1.0, 0.6, 0.3, 0.5, 0.2, 0.4, 0.15, 0.3],
    "U 型曲線": [1.0, 0.4, 0.2, 0.1, 0.3, 0.35, 0.4, 0.45],
    "分層型": [1.0, 0.8, 0.6, 0.2, 0.15, 0.1, 0.05, 0.0],
    "高原型": [1.0, 0.95, 0.93, 0.91, 0.9, 0.89, 0.88, 0.87]
}

# 不同圖示對應
markers = ['o', 's', 'D', '^', 'v', 'P']  # 圓形、方形、菱形、上三角、下三角、十字

# 建立 DataFrame
retention_df = pd.DataFrame(retention_curves, index=days)
retention_df.index.name = "Day"

# 繪圖
plt.figure(figsize=(12, 6))

# 遍歷並繪製每條線，加上不同圖示
for idx, column in enumerate(retention_df.columns):
    plt.plot(
        retention_df.index,
        retention_df[column],
        marker=markers[idx % len(markers)],
        label=column,
        linewidth=2
    )

# 圖表設計
plt.title("模擬不同留存曲線類型", fontsize=14)
plt.xlabel("註冊後第 N 天", fontsize=12)
plt.ylabel("留存率", fontsize=12)
plt.legend()
plt.grid(True)
plt.ylim(0, 1.05)
plt.tight_layout()
plt.show()

