# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 9-2_01_frequency_analysis.py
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


# 找出常見的轉換路徑（Top N）
# 範例程式碼：統計常見路徑
# 將 list 轉成字串格式，方便統計
# 將 user_journeys 裡的 'journey'（事件列表）轉換成用 " > " 連接的字串表示路徑
user_journeys['path'] = user_journeys['journey'].apply(lambda x: ' > '.join(x))

# 計算所有路徑出現的次數，並取出前 10 名最常見的路徑
top_paths = (
    user_journeys['path']               # 取出 user_journeys DataFrame 中的 'path' 欄位（字串形式的路徑）
    .value_counts()                    # 計算每條路徑出現的頻率，回傳 Series，index 是路徑，值是頻率
    .rename_axis('path')               # 將 Series 的索引名稱設為 'path'，使之成為欄位名稱
    .reset_index(name='frequency')    # 將索引轉為 DataFrame 欄位，並把頻率欄命名為 'frequency'
    .sort_values(by='frequency', ascending=False)  # 依頻率由大到小排序，方便查看最常見的路徑
)


print("Top 10 常見路徑：")
print(top_paths.head(10))





