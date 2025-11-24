# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 9-3_04_time_segmentation.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd

# Step 1：載入與檢查資料
# 讀取資料
df = pd.read_csv('user_journey_events.csv')
df.info()

# 假設 df 已經有 event_time 欄位，轉換成 datetime 格式
df['event_time'] = pd.to_datetime(df['event_time'])

# 第一步：新增 hour 和 time_slot
# 衍生出「事件發生的時段」欄位
df['hour'] = df['event_time'].dt.hour

# 將小時分類為時段（早上、中午、下午、晚上、深夜）
def map_time_slot(hour):
    if 5 <= hour < 11:
        return '早上'
    elif 11 <= hour < 14:
        return '中午'
    elif 14 <= hour < 18:
        return '下午'
    elif 18 <= hour < 23:
        return '晚上'
    else:
        return '深夜'

df['time_slot'] = df['hour'].apply(map_time_slot)

# 第二步：每個時段的行為統計（常見事件）
# 觀察每個時段內常見的行為路徑或轉換表現
time_slot_summary = df.groupby('time_slot')['event_type'].value_counts().unstack().fillna(0)

print(time_slot_summary)


# 第三步：每位使用者是否轉換

# 是否有發生購買
df['is_purchase'] = df['event_type'] == 'purchase'

# 每位使用者是否轉換
purchase_flag = df.groupby('user_id')['is_purchase'].any().reset_index()
purchase_flag['has_purchase'] = purchase_flag['is_purchase'].astype(int)
purchase_flag.drop(columns='is_purchase', inplace=True)


# 第四步：每位使用者的「主要活躍時段」

# 先只取每位用戶的行為時間
user_time_slot = df.groupby('user_id')['time_slot'] \
                   .agg(lambda x: x.mode().iloc[0]) \
                   .reset_index(name='main_time_slot')

# 合併轉換標記
user_time_slot = user_time_slot.merge(purchase_flag, on='user_id')

# 第五步：依時段統計轉換率
# 各主要時段的平均轉換率
time_slot_conversion = user_time_slot.groupby('main_time_slot').agg(
    conversion_rate=('has_purchase', 'mean'),
    user_count=('user_id', 'count')
).reset_index()

print(time_slot_conversion)



#%%
# 繪製統計圖
import seaborn as sns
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


# 長條圖
sns.barplot(data=time_slot_conversion, x='main_time_slot', y='conversion_rate', palette='Blues_d')

# 加標題與標籤
plt.title('各時段用戶的平均轉換率', fontsize=16)
plt.xlabel('主要活躍時段', fontsize=14)
plt.ylabel('轉換率（有購買的比例）', fontsize=14)

# 顯示數值標籤
for i, row in time_slot_conversion.iterrows():
    plt.text(i, row['conversion_rate'] + 0.01, f"{row['conversion_rate']:.2%}", 
             ha='center', va='bottom', fontsize=12)

plt.ylim(0, 0.4)  # 設定 Y 軸上限，讓文字不會重疊
plt.tight_layout()
plt.show()

