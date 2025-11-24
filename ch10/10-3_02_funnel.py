# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 10-3_02_funnel.py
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

# 假設你已經有 sales_df 資料集
# 並包含欄位：customer_id, event_type, date

funnel_stats = pd.read_csv('funnel_stats.csv')


import plotly.express as px
import plotly.io as pio
pio.renderers.default = 'browser'
# 假設你已有 funnel_stats 的資料（請用前面的分析程式碼建立）
# 範例：funnel_stats.index 是 ['visit', 'view_product', 'add_to_cart', 'checkout', 'payment_success']

# 整理漏斗圖資料
funnel_data = funnel_stats.reset_index()[['event_type', 'Users']]
funnel_data.columns = ['Stage', 'Users']

# 繪製水平漏斗圖
fig = px.funnel(
    funnel_data,
    x='Users',
    y='Stage',
    title='漏斗分析視覺化（Funnel Analysis Visualization）',
    labels={'Users': '使用者人數', 'Stage': '轉換階段'}
)

fig.update_traces(textposition='inside', textfont_size=14)
fig.update_layout(yaxis=dict(categoryorder='total ascending'))
# fig.update_layout(yaxis=dict(categoryorder='total descending'))  # 上寬下窄（傳統漏斗感覺）
fig.show()
