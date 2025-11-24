# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 13-2_02_demo_pipeline.py
作者: PoYuan Cheng
==================================================
"""

from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer


# 1 載入資料
# 從資料庫或本地檔案載入資料，確認格式與欄位正確。


# Step 2：定義數值與類別欄位
# 定義數值型欄位與類別型欄位，後續會針對不同型態做不同的前處理


# Step 3：建立欄位處理流程
# 建立數值欄位的前處理流程：
# 1. 用中位數填補缺值
# 2. 將數值標準化（轉換成平均值為 0，標準差為 1 的分佈）
num_transformer = Pipeline([
    ('imputer', SimpleImputer(strategy='median')),  # 缺值補中位數
    ('scaler', StandardScaler())                    # 標準化：轉換為平均值0、標準差1
])


# 類別欄位處理：填補缺值 + One-hot 編碼
# 建立類別欄位的前處理流程：
# 1. 將缺失值填補為 'missing'（一個固定字串）
# 2. 使用 OneHotEncoder 將類別轉換為數值（獨熱編碼），並忽略未見過的類別
cat_transformer = Pipeline([
    ('imputer', SimpleImputer(strategy='constant', fill_value='missing')),  # 缺值補上 'missing'
    ('onehot', OneHotEncoder(handle_unknown='ignore'))                      # One-hot 編碼
])

# tep 4：組合欄位處理流程
# 使用 ColumnTransformer 組合數值與類別欄位的處理流程
# 將數值與類別欄位的前處理流程整合成一個 ColumnTransformer：
# 對指定欄位應用指定的處理方式，其他欄位預設不處理
# 數值型欄位，要對應未來要使用的欄位

import pandas as pd

# 1 載入資料
# 從資料庫或本地檔案載入資料，確認格式與欄位正確。
file_path = 'users_features_multiclass.csv'
df = pd.read_csv(file_path)
print(df.columns)   
#未來的資料集欄位有：
# Index(['user_id', 'recency', 'frequency', 'monetary', 'added_to_cart',
#        'clicked', 'device', 'source', 'label'],
#       dtype='object')

# 數值欄位與類別欄位定義
num_features = ['recency', 'frequency', 'monetary', 'added_to_cart', 'clicked']

# 類別型欄位，要對應未來要使用的欄位
cat_features = ['device', 'source']

preprocessor = ColumnTransformer([
    ('num', num_transformer, num_features),  # 對數值欄位使用數值處理流程
    ('cat', cat_transformer, cat_features)   # 對類別欄位使用類別處理流程
])

# 是的！到這一步你已經完成了：
# 建立好數值與類別欄位的獨立處理流程
# 統一封裝成 preprocessor，可後續直接串接到 Pipeline 中進行模型訓練

import joblib

# 儲存 preprocessor
# 供下一個範例使用
joblib.dump(preprocessor, 'preprocessor.pkl')
