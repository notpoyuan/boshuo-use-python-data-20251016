# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 9-4_01_caseStudy.py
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

df = pd.read_csv('user_journey_events.csv')
df.info()
df['event_time'] = pd.to_datetime(df['event_time'])

df.columns

#%%

# 旅程長度分布分析
# 1. 旅程長度分布：每位用戶事件數量分布
journey_lengths = df.groupby('user_id').size()

# 畫出旅程長度的直方圖
plt.figure(figsize=(8,4))
# 每個 bin 代表一種旅程長度
plt.hist(journey_lengths, bins=range(1, 15), alpha=0.7, color='skyblue')
plt.title("旅程分析圖")
plt.xlabel("事件數")
plt.ylabel("使用者人數")
plt.show()

#%%


# 2. 常見路徑統計（只取前三個事件組成的簡化路徑）
# Step 1：將每位使用者的事件依時間順序合併成一個 list
user_journeys = (
    df.groupby('user_id')['event_type']  # 以 user_id 分組，取出每位用戶的事件類型欄位
    .apply(list)                         # 把每位用戶的事件序列轉成 list（依時間排序的事件流程）
    .reset_index(name='journey')         # 重設索引，並將結果命名為 'journey'
)

# Step 2：從完整的事件清單中，取前三個事件當作「簡化路徑」
user_journeys['short_path'] = user_journeys['journey'].apply(
    lambda x: ' > '.join(x[:3])          # 取前三個事件，並以 " > " 串接成字串
)

# Step 3：計算各種簡化路徑（short_path）出現的頻率，並找出最常見的 Top 10

top_paths = (
    user_journeys['short_path']          # 取出簡化路徑欄位
    .value_counts()                      # 統計每條路徑出現次數
    .reset_index()                       # 將路徑字串從索引轉為欄位
    .rename(columns={                    # 重新命名欄位：
        'index': 'path',                 # 原索引改為 'path'（路徑內容）
        'short_path': 'frequency'        # 原本的次數欄改為 'frequency'
    })
    .head(10)                            # 取出出現次數最多的前 10 條路徑
)

# Step 4：列印結果
print("Top 10 常見路徑:")
print(top_paths)


#%%

# 停留時間分析

# 1. 計算用戶每個事件間的停留時間（以分鐘為單位）
def calculate_dwell_times(df):
    # 1. 計算用戶每個事件間的停留時間（以分鐘為單位）
    df = df.sort_values(['user_id', 'event_time'])
    
    # 取得每位用戶的「下一個事件時間」
    df['next_event_time'] = df.groupby('user_id')['event_time'].shift(-1)
    
    # 計算兩個事件之間的時間差（以秒為單位），再換算為分鐘
    df['dwell_time'] = (df['next_event_time'] - df['event_time']).dt.total_seconds() / 60
    
    # 最後一個事件停留時間設為NaN或0
    df['dwell_time'] = df['dwell_time'].fillna(0)
    return df

# 執行停留時間計算
df = calculate_dwell_times(df)
print(df)



# 4. 各事件類型平均停留時間
# 以 'event_type' 分組，計算每種事件的平均 'dwell_time'（停留時間）
avg_dwell_by_event = (
    df.groupby('event_type')['dwell_time']
    .mean()                      # 計算平均值
    .sort_values(ascending=False)  # 依平均停留時間由大到小排序
)

# 列印各事件類型的平均停留時間
print("\nAverage Dwell Time (minutes) by Event Type:")
print(avg_dwell_by_event)

# 5. 繪製條形圖：顯示各事件類型的平均停留時間
plt.figure(figsize=(8,4))                 # 設定圖表大小 (寬8吋，高4吋)
avg_dwell_by_event.plot(kind='bar',       # 繪製條形圖
                        color='coral')    # 條形顏色設定為珊瑚紅色

plt.title("各事件的停留時間(分)")  # 圖表標題
plt.ylabel("平均時間")            # Y軸標籤：平均停留時間（分鐘）
plt.xlabel("事件種類")                 # X軸標籤：事件類型
plt.show()                              # 顯示圖表

#%%
# 個別用戶最後事件推薦CTA
# 6. 推薦下一步 CTA：根據用戶最後事件
def recommend_cta(last_event):
    cta_map = {
        'view_product': '加入購物車',
        'add_to_cart': '立即結帳',
        'remove_from_cart': '找相似商品',
        'search': '猜你想找',
        'checkout': '填寫運送資料',
        'visit': '看看熱門商品',
        'purchase': '再逛逛更多推薦',
    }
    return cta_map.get(last_event, '繼續探索')

# 從原始資料中取出每位使用者的最後一個事件
last_event_df = df.sort_values(['user_id', 'event_time']).groupby('user_id').tail(1)

# 加入 CTA 建議欄位
last_event_df['suggested_cta'] = last_event_df['event_type'].apply(recommend_cta)

# 顯示前幾筆
print("\nSample CTA Recommendations by Last Event:")
print(last_event_df[['user_id', 'event_type', 'suggested_cta']].head())
