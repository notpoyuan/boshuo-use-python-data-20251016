# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 13-2_01_data_preprocessed.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd

# 1 載入資料
# 從資料庫或本地檔案載入資料，確認格式與欄位正確。
file_path = 'users_features_multiclass.csv'
df = pd.read_csv(file_path)

# 檢視資料基本資訊
print(df.head())        # 顯示前5筆資料
print(df.info())        # 查看欄位資料型態及缺值狀況
print(df.describe())    # 數值欄位的基本統計描述
print(df.dtypes)        # 查看欄位的類型


# 2 處理缺值

# 填補缺失值（如用均值、中位數、眾數填補）或刪除缺失資料，確保模型能正常運作。
from sklearn.impute import SimpleImputer
import numpy as np

# 假設 df 是資料集（包含缺值）

# 數值欄位的缺值填補（以中位數）
# 指定數值型欄位
num_features = ['recency', 'frequency', 'monetary']
# 建立中位數填補器並套用
num_imputer = SimpleImputer(strategy='median')
df[num_features] = num_imputer.fit_transform(df[num_features])

# 類別欄位的缺值填補（以眾數為例）
# 指定類別型欄位
cat_features = ['device', 'source']
# 建立眾數填補器並套用
cat_imputer = SimpleImputer(strategy='most_frequent')
df[cat_features] = cat_imputer.fit_transform(df[cat_features])

# 其他做法：刪除缺值比例過高的資料
# 若缺值過多，填補不具意義或可能導致偏差，可考慮刪除整筆資料或整欄變數：
# 刪除含有缺值的資料列（視情況使用）
# df = df.dropna()

# 驗證缺值是否已處理完成
print(df.isnull().sum())  # 檢查缺值是否已處理


# 3 異常值處理
# 偵測並處理離群值，常用方法包括 IQR 範圍法和 Z-score 方法，以減少極端值對模型的影響。
# 程式碼範例（IQR 方法）
# 假設 df 是資料集，針對數值欄位進行異常值偵測與處理
num_features = ['recency', 'frequency', 'monetary']

for col in num_features:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    # 將異常值設定為上下界限
    df[col] = np.where(df[col] < lower_bound, lower_bound, df[col])
    df[col] = np.where(df[col] > upper_bound, upper_bound, df[col])

print(df[num_features].describe())


# 4 類別型欄位轉換

# 將文字類別資料轉換成數值型態，常用方法有 One-hot Encoding 和 Label Encoding，方便模型理解。
# device，source這兩個欄位
# One-hot Encoding，推薦用法
# 注意：

# One-hot 編碼不會引入數字大小的錯誤意義，適合大多數模型。

# Label 編碼會將類別轉成整數，可能隱含大小關係，適合樹狀模型（Decision Tree、Random Forest）使用。
# 使用 pandas 的 get_dummies 進行 One-hot Encoding
test_df = df.copy()  # 預留給 Label Encoding 測試用
df = pd.get_dummies(df, columns=['device', 'source'])

print(df.head())


from sklearn.preprocessing import LabelEncoder


# Label Encoding，注意有序性問題
temp_df = test_df #以複本測試
le_device = LabelEncoder()

temp_df['device_encoded'] = le_device.fit_transform(temp_df['device'])

le_source = LabelEncoder()
temp_df['source_encoded'] = le_source.fit_transform(temp_df['source'])

print(temp_df[['device', 'device_encoded', 'source', 'source_encoded']].head())

# 5,特徵工程,建立衍生變數或轉換行為欄位（如互動次數、平均單價）,
# 假設：新增一個RFM的分數欄位
# 你可以用這個分數作為模型的特徵之一，反映用戶價值。

import pandas as pd
import numpy as np

# 假設 df 已載入並且有 recency, frequency, monetary 欄位

# 對 recency 分數越低分數越高，因此先反向排序後分數化
df['recency_score'] = pd.qcut(df['recency'], 4, labels=[4,3,2,1]).astype(int)

# frequency 和 monetary 分數越大越好，直接分成4等份給分
df['frequency_score'] = pd.qcut(df['frequency'], 4, labels=[1,2,3,4]).astype(int)
df['monetary_score'] = pd.qcut(df['monetary'], 4, labels=[1,2,3,4]).astype(int)

# 計算綜合RFM分數 (簡單加總)
df['RFM_score'] = df['recency_score'] + df['frequency_score'] + df['monetary_score']

print(df[['recency', 'frequency', 'monetary', 'recency_score', 'frequency_score', 'monetary_score', 'RFM_score']].head())


# 6 移除識別欄位

# 如 user_id 僅用於識別，應排除在模型訓練資料中，以避免對模型造成干擾。

# 假設 df 是已讀取的資料集
# 將 user_id 欄位從特徵中移除
X = df.drop(columns=['user_id', 'label'])  # 只移除 user_id，如果要同時準備特徵和目標變數
y = df['label']  # 目標變數保留

print(X.head())  # 確認 user_id 已被移除
print(y.head())  # 目標欄位


# 7 切分訓練與測試集

# 將資料劃分為訓練集與測試集，以評估模型在未見資料上的表現，避免資料洩漏。通常用 sklearn 的 train_test_split 函數。

from sklearn.model_selection import train_test_split

# 將資料分成訓練集與測試集，並保持 y 的類別比例一致
# X 為特徵矩陣，y 為目標欄位
X_train, X_test, y_train, y_test = train_test_split(
    X, y, 
    test_size=0.2,          # 測試集佔 20%，也可以是0.3
    random_state=42,        # 固定亂數種子以便重現結果
    stratify=y              # 維持類別分布比例（對分類問題非常重要）
)


print(f'訓練集大小: {X_train.shape[0]}')
print(f'測試集大小: {X_test.shape[0]}')


# 8 處理類別不平衡
# 在資料中若某類別（如再購=1）比例過低，可能導致模型偏向多數類別，需透過過採樣（Over Sampling）、欠採樣（Under Sampling）或調整類別權重（Class Weight）改善。

# Over Sampling，用SMOTE
from imblearn.over_sampling import SMOTE

# X 為特徵矩陣，y 為目標
# 建立 SMOTE 物件
smote = SMOTE(random_state=42)
# 對資料進行過採樣
X_resampled, y_resampled = smote.fit_resample(X_train, y_train)

print('原始資料類別分布：', y.value_counts())
print('SMOTE後類別分布：', y_resampled.value_counts())

# 9 數值標準化/正規化
# 將數值型特徵縮放到相同尺度，避免某些特徵因量級較大而主導模型學習。常用方法有標準化（StandardScaler）與正規化（MinMaxScaler）。
# StandardScaler

from sklearn.preprocessing import StandardScaler

# 定義數值型特徵欄位
num_features = ['recency', 'frequency', 'monetary']

# 建立 StandardScaler 物件
scaler = StandardScaler()

# 套用標準化（平均值 0，標準差 1）
X[num_features] = scaler.fit_transform(X[num_features])

print(X[num_features].head())

# MinMaxScaler

from sklearn.preprocessing import MinMaxScaler

scaler = MinMaxScaler()
X[num_features] = scaler.fit_transform(X[num_features])

print(X[num_features].head())

