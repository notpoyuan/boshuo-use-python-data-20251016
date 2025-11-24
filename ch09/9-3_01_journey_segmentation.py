# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 9-3_01_journey_segmentation.py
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


# 1、依用戶與時間排序
# 這一步是為了確保每個使用者的行為軌跡是按時間順序排列的
df_sorted = df.sort_values(by=['user_id', 'event_time'])

# 2、計算每位用戶的旅程長度（也就是事件數量）
# 使用 groupby 對 user_id 分組，然後統計每位使用者有幾筆事件紀錄
# 結果是一個包含 user_id 和對應事件數的資料框
journey_length = df_sorted.groupby('user_id').size().reset_index(name='journey_steps')

# 3、將使用者依照旅程長度進行簡單分群
# 使用 pd.qcut 將 journey_steps 分成三個等分（分位數分群），並標上群組名稱
# 分成「短旅程」、「中旅程」、「長旅程」三群，方便進一步比較與分析
journey_length['segment'] = pd.qcut(journey_length['journey_steps'], q=3,
                                    labels=['短旅程', '中旅程', '長旅程'])

# 顯示前幾筆結果，檢查分群情況
print(journey_length.head())

# 存檔，供下階段使用
journey_length.to_csv("journey_length.csv", index=False, encoding='utf-8-sig')


