# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 13-4_01_predict_new_user.py
作者: PoYuan Cheng
==================================================
"""
import joblib
import pandas as pd


# 1.	載入已儲存的預測模型。

# 載入儲存的模型
model_pipeline = joblib.load('model.pkl')

# 我們的新用戶資料集
new_users_df = pd.read_csv('new_users.csv')  # 新使用者資料 (包含特徵如 recency, frequency, etc.)

# 顯示新用戶資料
print(new_users_df.head())

# 2.	預測新用戶是否會購買。
# 分離新用戶的特徵與用戶ID（不進行預測）
X_new = new_users_df.drop(columns=['user_id'])  # 特徵
y_pred = model_pipeline.predict(X_new)          # 預測結果（0 或 1）

# 將預測結果添加回新用戶資料
new_users_df['predicted_purchase'] = y_pred

# 顯示包含預測結果的新資料
print(new_users_df[['user_id', 'predicted_purchase']].head())


#%%

# 3.	將預測結果與用戶資料整合。
# 我們可以將預測結果與新用戶資料集結合，並創建一個完整的報表
report_df = new_users_df[['user_id', 'recency', 'frequency', 'monetary', 'added_to_cart', 'clicked', 'device', 'source', 'predicted_purchase']]

# 儲存結果為 CSV 文件，方便導出
report_df.to_csv('user_purchase_predictions.csv', index=False, encoding='utf-8-sig')

# 顯示報表的前幾行
print(report_df.head())


#%%

# 4. 輸出圖表
import matplotlib.pyplot as plt
import seaborn as sns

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

# 設定圖表風格
# sns.set(style="whitegrid")

# 顯示購買與未購買的用戶分佈
plt.figure(figsize=(10, 6))
sns.countplot(data=report_df, x='predicted_purchase', palette='Set2')
plt.title('預測用戶購買行為分佈', fontsize=16)
plt.xlabel('預測結果（0: 不購買，1: 購買）', fontsize=12)
plt.ylabel('用戶數量', fontsize=12)
plt.show()




