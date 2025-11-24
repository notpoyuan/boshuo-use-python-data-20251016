# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 13-3_03_XGB.py
作者: PoYuan Cheng
==================================================
"""
# !pip install xgboost

import pandas as pd
from sklearn.pipeline import Pipeline

# from sklearn.ensemble import RandomForestClassifier
# from sklearn.linear_model import LogisticRegression
from xgboost import XGBClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report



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

#%%

# 建立 Pipeline（前處理 + XGBoost 分類器）
model_pipeline = Pipeline([
    ('preprocessing', preprocessor),
    ('classifier', XGBClassifier(
        random_state=42,
        eval_metric='logloss'     # 指定評估指標
    ))
])


# Step 1：切分訓練與測試集
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Step 2：訓練模型
result = model_pipeline.fit(X_train, y_train)

# Step 3：對測試集進行預測
y_pred = model_pipeline.predict(X_test)

# Step 4：評估預測結果
print(classification_report(y_test, y_pred))



#%%
# 儲存模型
import joblib
joblib.dump(model_pipeline, 'model.pkl')


# 載入
model = joblib.load('model.pkl')
