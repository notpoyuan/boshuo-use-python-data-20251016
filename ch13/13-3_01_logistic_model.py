# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 13-3_01_logistic_model.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
from sklearn.pipeline import Pipeline

from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
# 讀取資料
df = pd.read_csv('users_features_multiclass.csv')

# 移除識別欄位
df = df.drop(columns=['user_id'])

# 分離特徵與目標
X = df.drop(columns=['label'])
y = df['label']
X.columns
# 數值欄位與類別欄位定義
num_features = ['recency', 'frequency', 'monetary', 'added_to_cart', 'clicked']
cat_features = ['device', 'source']


import joblib

# 載入 之前定義的preprocessor
preprocessor = joblib.load('preprocessor.pkl')


# 建立 Pipeline (前處理 + Logistic Regression)
model_pipeline = Pipeline([
    ('preprocessing', preprocessor),
    ('classifier', LogisticRegression(class_weight='balanced', random_state=42))
])

#%%

# Step 1：切分訓練與測試集
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Step 2：訓練模型
# 使用訓練資料進行整體Pipeline的訓練（包括前處理和模型擬合）。
result = model_pipeline.fit(X_train, y_train)

# Step 3：對測試集進行預測
# 對尚未見過的測試資料執行預測，取得模型的預測標籤。
y_pred = model_pipeline.predict(X_test)

# Step 4：評估預測結果
# 使用classification_report輸出模型在測試集上的精確度、召回率、F1分數等評估指標。
print(classification_report(y_test, y_pred))

# 取得 classification_report 的字典格式
report_dict = classification_report(y_test, y_pred, output_dict=True)

#%%
# 轉成 DataFrame
report_df = pd.DataFrame(report_dict).transpose()
# 儲存成 CSV 檔
report_df.to_csv('LogisticReport_df.csv', index=True, encoding='utf-8-sig')


#%%



