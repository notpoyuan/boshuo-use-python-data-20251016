# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 7-2_02_customer_segmentation.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd


# Step 1：載入與檢查資料
# 讀取上一階段完成的資料檔案
rfm_df = pd.read_csv('rfm_scoring.csv')

# 顯示前 5 筆資料，快速預覽欄位與內容
print(rfm_df.head())

# 顯示前 5 筆資料，快速預覽欄位與內容
print(rfm_df.dtypes)

# 將 R_score 等欄位的資料型態轉換為整數（int）
# 確保後續在進行條件判斷（如 >=、==）時，不會因為資料型態為字串造成錯誤
rfm_df['R_score'] = rfm_df['R_score'].astype(int)
rfm_df['F_score'] = rfm_df['F_score'].astype(int)
rfm_df['M_score'] = rfm_df['M_score'].astype(int)


# ------------------------------------------
# Step 2：RFM分群
# ------------------------------------------

# 定義一個函式 classify_customer，用來根據 RFM 分數分類顧客類型
def classify_customer(row):
    # 從每一列資料中取出 R、F、M 的分數
    r, f, m = row['R_score'], row['F_score'], row['M_score']
    
    # 將 R、F、M 分數組合為一個字串，方便比對完整組合（例如 '555'）
    rfm = f"{r}{f}{m}"
    # 如果 RFM 分數為 555，代表顧客非常新、很常來、貢獻高 → 超級 VIP 顧客
    if rfm == '555':
        return '超級VIP顧客'
    # 如果 R 分數是 5（最近來過），且 F、M 都在高分區（4 或 5）→ 高價值顧客
    elif r == 5 and f >= 4 and m >= 4:
        return '高價值顧客'
    # 如果 R 分數偏低（2 以下，表示久未來訪），但 F 分數高（常來過）→ 潛在流失顧客
    elif r <= 2 and f >= 4:
        return '潛在流失顧客'
    # 如果 R 分數為 1，代表非常久未消費 → 沉睡顧客
    elif r == 1:
        return '沉睡顧客'
    # 其他情況歸為中間值顧客 → 一般顧客
    else:
        return '一般顧客'

# 套用分類邏輯，將每位顧客依據 RFM 分數歸類為對應的客戶類型
# 使用 apply() 函數，逐列（axis=1）將 classify_customer 函數套用到 rfm_df 每一列
# classify_customer 是先前定義好的函式，會根據 R_score、F_score、M_score 回傳對應的「客戶類型」
# 最後將結果寫入新的欄位 customer_type，表示這位顧客屬於哪一類（如：超級VIP、高價值顧客...等）
rfm_df['customer_type'] = rfm_df.apply(classify_customer, axis=1)
print(rfm_df.head())


# 確認分群結果
print(rfm_df['customer_type'].value_counts())

# 依據 'customer_type' 欄位，將資料分組
for group_name, group_df in rfm_df.groupby('customer_type'):
    # 設定輸出檔案名稱，以群組名稱命名，例如：超級VIP顧客.csv
    filename = f"{group_name}.csv"
    
    # 將該群組的資料輸出成 CSV 檔案
    # index=False 表示不輸出 DataFrame 的索引欄位
    # encoding='utf-8-sig' 用來避免中文亂碼問題，特別是在 Windows 環境下
    group_df.to_csv(filename, index=False, encoding='utf-8-sig')
    
    # 印出訊息，提示使用者已成功匯出該檔案
    print(f"已匯出：{filename}")

# 匯出總分類
rfm_df.to_csv('rfm_customer_segmentation.csv', index=False, encoding='utf-8-sig')
