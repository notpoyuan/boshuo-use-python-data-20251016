# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 9-1_01_preprocessing.py
作者: PoYuan Cheng
==================================================
"""


import pandas as pd

# 範例原始資料（模擬）
data = {
    'user_id': ['U001', 'U001', 'U002', 'U001', 'U002', 'U003', 'U003'],
    'timestamp': [
        '2025-10-01 10:05:01', '2025-10-01 10:06:15', '2025-10-01 11:00:00',
        '2025-10-01 10:07:00', '2025-10-01 11:05:00', '2025-10-02 09:00:00',
        '2025-10-02 09:00:01'
    ],
    'event': ['page_view', 'add_to_cart', 'page_view', 'purchase', 'add_to_cart', 'page_view', 'page_view'],
    'product_id': ['P100', 'P100', 'P200', 'P100', 'P200', 'P300', 'P300']
}

# 1. 轉換 timestamp 成 datetime 格式
# 讓 timestamp 欄位變成 pandas 的 datetime 型別，方便後續時間運算與排序
df = pd.DataFrame(data)
df.info()  # 顯示資料摘要，確認轉換是否成功

# 補缺值與標準化
# 有些事件沒有填 product_id、price，要補上或捨棄
# 統一事件名稱（有的資料可能寫 pageview 有的寫 page_view）
# 時間格式轉成 datetime，後面分析才不會錯亂
df['timestamp'] = pd.to_datetime(df['timestamp'])
df.info()
print("缺失值檢查：")
print(df.isnull().sum())


# 把資料照時間排好
# 2. 按 user_id 和 timestamp 排序，還原事件時間序列
# 先依照 user_id 升冪排序，再依照 timestamp 升冪排序, 確保事件是依照發生先後順序排列
# 接著使用 reset_index(drop=True) 來重設索引，並移除舊的索引欄位
df = df.sort_values(by=['user_id', 'timestamp']).reset_index(drop=True)

#%%

# 簡單分群示範，判斷用戶活躍度
# 依 user_id 統計事件數，例如：事件數>=3 的視為活躍用戶
# 統計每個 user_id 出現的次數（也就是該用戶的事件數）
# groupby('user_id') 會依照 user_id 分組，size() 計算每組的資料筆數
activity_counts = df.groupby('user_id').size()

# 篩選出事件數大於等於 3 的用戶，視為「活躍用戶」
# 取得符合條件的 user_id 清單
active_users = activity_counts[activity_counts >= 3].index.tolist()

# 建立一個新欄位 'user_group'
# 對每個 user_id 判斷：如果屬於 active_users，標記為 'active'，否則為 'inactive'
df['user_group'] = df['user_id'].apply(lambda x: 'active' if x in active_users else 'inactive')
print(df[['user_id', 'user_group']] )

# 4. 過濾重複或疑似雜訊事件
# 標記在同一秒同一用戶對同一事件與商品的重複紀錄，通常是系統重複記錄或誤差
df['dup_flag'] = df.duplicated(subset=['user_id', 'timestamp', 'event', 'product_id'])
# 移除被標記為重複的資料，留下乾淨的事件序列
df_clean = df[~df['dup_flag']].drop(columns=['dup_flag'])

# 5. 篩選有效事件
# 假設我們只關心頁面瀏覽、加入購物車、購買三種事件，將其他事件剔除
valid_events = ['page_view', 'add_to_cart', 'purchase']
df_clean = df_clean[df_clean['event'].isin(valid_events)]



# 最終整理結果
print("\n整理後的旅程資料：")
print(df_clean)


