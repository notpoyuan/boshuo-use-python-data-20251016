# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 3_6_02_demolLabel.py
作者: PoYuan Cheng
==================================================
"""

import numpy as np
import matplotlib.pyplot as plt

# 設定字型為微軟正黑體，避免顯示亂碼
plt.rcParams['font.family'] = 'Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False

# 假設資料
# 假設購買金額資料
purchase_data = [541.75, 423.62, 373.05, 412.26, 428.19, 100.00, 200.00, 450.50, 350.00]


# 建立一個圖表畫布，設定尺寸為寬8吋、高6吋
plt.figure(figsize=(8, 6))

# 繪製直方圖（histogram）
plt.hist(purchase_data, bins=10, color='skyblue', edgecolor='black')

# 顯示繪製好的圖表
plt.show()


#%%
plt.figure(figsize=(8, 6))
plt.hist(purchase_data, bins=10, color='skyblue', edgecolor='black')

# 加上標籤，設定字體大小
plt.title('購買金額分佈', fontsize=16)
plt.xlabel('購買金額', fontsize=14)
plt.ylabel('數量', fontsize=14)

# 加上註解
mean_value = np.mean(purchase_data)
# 在直方圖上加一條垂直的虛線，表示平均值的位置
# color='red' 設定線條為紅色
# linestyle='dashed' 設定為虛線
# linewidth=2 設定線寬為2
plt.axvline(mean_value, color='red', linestyle='dashed', linewidth=2)
# 在平均值線附近加上文字註解，顯示平均值數字
# mean_value + 10 表示文字位置往右偏移10個單位，避免蓋到線條
# y座標設定為3，調整文字在圖中的高度位置
# color='red' 文字顏色與線條顏色一致
# fontsize=12 設定文字大小
plt.text(mean_value + 10, 3, f'平均值: {mean_value:.2f}', color='red', fontsize=12)

plt.show()
