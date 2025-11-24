# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 13-2_03_model_pipeline.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression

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


# 建立 pipeline，加入邏輯迴歸分類器
# 以LogisticRegression為例
model = Pipeline([
    ('preprocessor', preprocessor),
    ('classifier', LogisticRegression())
])




#%%
