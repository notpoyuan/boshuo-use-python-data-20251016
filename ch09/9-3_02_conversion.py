# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 9-3_02_conversion.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd

# Step 1：載入與檢查資料
# 讀取資料
df = pd.read_csv('user_journey_events.csv')
df['event_time'] = pd.to_datetime(df['event_time'])

# 檢查分群情況
journey_length = pd.read_csv('journey_length.csv')
print(journey_length)

# 依用戶與時間排序
# 這一步是為了確保每個使用者的行為軌跡是按時間順序排列的
df_sorted = df.sort_values(by=['user_id', 'event_time'])

#%%

# 步驟 1：加上購買標記（是否轉換）
# 判斷每位使用者是否有發生 purchase 行為
# 新增一個布林欄位 is_purchase，標記這筆事件是否為購買（purchase）。
df_sorted['is_purchase'] = df_sorted['event_type'] == 'purchase'

# 對每位使用者，檢查是否有任一筆事件為購買
# 用 groupby 搭配 .any() 判斷每個 user_id 是否 曾經發生過購買行為。
# 結果會是 True / False，代表有無轉換。
# 將布林值轉為 0 / 1，表示是否購買（1 表示有購買）
purchase_flag = df_sorted.groupby('user_id')['is_purchase'].any().reset_index()

# 不需要原本的 is_purchase 欄位了，把它刪掉
# 精簡資料，只保留 user_id 與 has_purchase 兩欄。
purchase_flag['has_purchase'] = purchase_flag['is_purchase'].astype(int)
purchase_flag.drop(columns='is_purchase', inplace=True)

# 合併進原本的旅程長度資料
# 把剛剛算好的購買標記合併進旅程資料（含「旅程長度」與「旅程分群」）。
journey_df = journey_length.merge(purchase_flag, on='user_id')

#%%
# 步驟 2：統計每一群的轉換率與平均旅程長度
# 每群的平均旅程步數、轉換率、用戶數量
summary = journey_df.groupby('segment', observed=True).agg(
    avg_steps=('journey_steps', 'mean'),
    conversion_rate=('has_purchase', 'mean'),
    user_count=('user_id', 'count')
).reset_index()
# 針對「短旅程 / 中旅程 / 長旅程」三群，統計以下數據：
# avg_steps：這群使用者的平均旅程長度
# conversion_rate：這群使用者的購買率（有購買的人數 / 全部人數）
# user_count：這群內有幾位使用者
# 補充：observed=True 表示只顯示資料中實際出現的分類，避免產生空的群組。



print(summary)

# 存檔，供下階段使用
summary.to_csv("journey_summary.csv", index=False, encoding='utf-8-sig')


