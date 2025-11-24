# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 3_6_03_demoSimple.py
作者: PoYuan Cheng
==================================================
"""

import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# 設定字型為微軟正黑體，避免顯示亂碼
plt.rcParams['font.family'] = 'Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False

# 假設資料
# 假設購買金額資料
purchase_data = [541.75, 423.62, 373.05, 412.26, 428.19, 100.00, 200.00, 450.50, 350.00]

# 使用Seaborn繪製箱型圖
sns.boxplot(purchase_data, color='lightblue')

# 設定標題與標籤
plt.title('購買金額箱型圖', fontsize=16)
plt.ylabel('購買金額', fontsize=14)

plt.show()

