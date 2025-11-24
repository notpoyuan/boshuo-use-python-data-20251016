# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 9-2_02_short_user_path.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd

# Step 1：載入與檢查資料
# 讀取資料
df = pd.read_csv('user_journey_events.csv')
df.info()
df['event_time'] = pd.to_datetime(df['event_time'])

df.columns
# 將每位 user 的事件順序整理成 list
user_journeys = (
    df.groupby('user_id')['event_type']  # 以 user_id 為單位分組，選取 'event' 欄位
    .apply(list)                    # 將每位用戶的事件依照順序合併成一個 list
    .reset_index(name='journey')   # 重設索引，並將新的 list 欄命名為 'journey'
)

print(user_journeys.head())
print(user_journeys.columns)

# 範例程式碼：統計常見路徑
# 將 list 轉成字串格式，方便統計
# 完整路徑拆回list，再取前三個事件，再合回字串
user_journeys['short_path'] = user_journeys['journey'].apply(lambda x: ' > '.join(x[:3]))

# 計算前三步路徑的頻率
top_short_paths = (
    user_journeys['short_path']
    .value_counts()
    .rename_axis('short_path')
    .reset_index(name='frequency')
    .sort_values(by='frequency', ascending=False)
)

print("前三事件路徑 Top 10:")
print(top_short_paths.head(10))
top_short_paths.to_csv("short_journey_events.csv", index=False, encoding='utf-8-sig')
