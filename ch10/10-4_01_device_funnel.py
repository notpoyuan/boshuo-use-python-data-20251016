# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 10-4_01_device_funnel.py
作者: PoYuan Cheng
==================================================
"""


import pandas as pd

# 假設你已經有 sales_df 資料集
# 並包含欄位：customer_id, event_type, date

df = pd.read_csv('sales_df_01.csv')

df['device_type'].unique()
# array(['PC', 'Tablet', 'Mobile'], dtype=object)

df['event_time'] = pd.to_datetime(df['event_time'])

# 漏斗步驟
funnel_steps = ['visit', 'view_product', 'add_to_cart', 'checkout', 'payment_success']

# 去重：每位使用者每個事件只計一次
df_unique = df.drop_duplicates(subset=['user_id', 'event_type'])

#%%
# 按裝置類型（device_type）和事件類型（event_type）分組，計算每個階段的獨立使用者數量
# unstack() 將 event_type 由 index 轉成欄位，形成每個裝置下各階段的人數矩陣
# fillna(0) 將缺失值補成 0（表示該階段無使用者）
device_groups = df_unique.groupby(['device_type', 'event_type'])['user_id'].nunique().unstack().fillna(0)

# 重新排序欄位，確保欄位順序與漏斗步驟 funnel_steps 一致
# 若漏斗步驟 funnel_steps 裡有某些事件在資料中缺失，也用 0 補齊
device_groups = device_groups.reindex(columns=funnel_steps, fill_value=0).astype(int)
print(device_groups)


# 定義計算漏斗統計數據的函數
def calc_funnel_stats(series):
    total = series.iloc[0]  # 漏斗第一階段的人數（基準值）
    
    # 計算整體轉換率：每個階段人數除以第一階段人數，保留三位小數
    conversion = (series / total).round(3)
    
    # 計算步驟轉換率：當前階段相較前一階段的變化百分比
    # pct_change() 計算變化率，add(1) 是因為 pct_change() 會給 -1 表示沒有變化，需要加回1
    step_conversion = series.pct_change().add(1).round(3)
    
    # 計算每個階段的流失人數：前一階段人數減去當前階段人數
    dropoff = series.shift(1) - series
    
    # 流失率：流失人數除以前一階段人數，保留三位小數
    dropoff_rate = (dropoff / series.shift(1)).round(3)
    
    # 回傳包含所有指標的 DataFrame
    return pd.DataFrame({
        'Users': series,
        'Step Conversion Rate': step_conversion,
        'Overall Conversion Rate': conversion,
        'Drop-off Count': dropoff,
        'Drop-off Rate': dropoff_rate
    })

# 建立一個字典，針對每種裝置類型分別計算漏斗統計數據
funnel_by_device = {}
for device in device_groups.index:
    funnel_by_device[device] = calc_funnel_stats(device_groups.loc[device])

# 範例：印出 Mobile 裝置使用者的漏斗分析結果
print("Mobile 使用者的漏斗分析結果：")
print(funnel_by_device['Mobile'])
# funnel_by_device['Mobile'].to_csv("funnel_by_Mobile.csv", encoding='utf-8-sig')

# 若要看 PC 結果就換成：
# print(funnel_by_device['PC'])


# 儲存 成pickle，供下一階段使用  到檔案

import pickle

# 把 dict 存成 pickle 檔（用 pandas 或 pickle）
# 儲存
with open("funnel_by_device.pkl", "wb") as f:
    pickle.dump(funnel_by_device, f)



