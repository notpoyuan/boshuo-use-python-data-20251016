# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 7-3_01_customer_profile_summary.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd


# Step 1：載入與檢查資料
# 讀取上一階段完成的資料檔案
rfm_df = pd.read_csv('rfm_customer_segmentation.csv')

# 顯示前 5 筆資料，快速預覽欄位與內容
print(rfm_df.head())

# 查看 customer_type 欄位的唯一值
# ['一般顧客' '沉睡顧客' '潛在流失顧客' '高價值顧客' '超級VIP顧客']
unique_types = rfm_df['customer_type'].unique()
print(unique_types)

# 假設 rfm_df 已經存在且包含你提供的欄位
# 計算總顧客數，我們的資料是500個顧客
total_customers = rfm_df.shape[0]
print(total_customers)

# 群組彙總
# 使用 groupby() 依照 'customer_type' 分群，計算各群組的彙總統計指標
summary = rfm_df.groupby('customer_type').agg(
    顧客數量=('customer_id', 'count'),        # 計算每個客群的顧客人數
    平均消費金額=('monetary', 'mean'),        # 計算每個客群的平均消費金額
    平均最近購買日=('recency', 'mean'),       # 計算每個客群的平均「距離最近一次購買的天數」
    平均購買次數=('frequency', 'mean')        # 計算每個客群的平均購買次數（交易頻率）
).reset_index()  # 將分群結果轉回 DataFrame 格式，方便後續操作
print(summary)

# 取小數點 2 位
summary[['平均消費金額', '平均最近購買日', '平均購買次數']] = summary[
    ['平均消費金額', '平均最近購買日', '平均購買次數']
].round(2)
print(summary)


# 計算占比（百分比）
summary['占比'] = (summary['顧客數量'] / total_customers * 100).round(2).astype(str) + '%'

# 針對平均最近購買日做簡單格式化（四捨五入整數天）
summary['平均最近購買日'] = summary['平均最近購買日'].round().astype(int).astype(str) + ' 天前'

# 格式化平均消費金額，加上千分位及$符號
summary['平均消費金額'] = summary['平均消費金額'].apply(lambda x: f"${x:,.0f}").round()

# 平均購買次數四捨五入保留一位小數
summary['平均購買次數'] = summary['平均購買次數'].round(1)

# 新增策略建議欄位（可依照實際業務調整）
strategy_dict = {
    '超級VIP顧客': '高價值維繫、升級服務',
    '高價值顧客': '持續經營，提升忠誠度',
    '潛在流失顧客': '發送喚醒促銷，挽回客戶',
    '沉睡顧客': '汰除或進行再行銷',
    '一般顧客': '提升互動頻率，增加回購'
}

# 根據客戶類型（customer_type）對應(map)策略建議(strategy_dict字典)
# 將對應的策略建議新增到summary DataFrame的'策略建議'欄位
# 若某些類型沒有對應策略，則用空字串填補（fillna('')）
summary['策略建議'] = summary['customer_type'].map(strategy_dict).fillna('')

# 重新取出需要的欄位
summary = summary[['customer_type', 
                   '顧客數量', 
                   '占比', 
                   '平均消費金額', 
                   '平均最近購買日', 
                   '平均購買次數', 
                   '策略建議']]

# 輸出結果
print(summary)

# 儲存報告
summary.to_csv('customer_summary.csv', index=False, encoding='utf-8-sig')

