# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 1-1_02_titanic.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import seaborn as sns

# 讀取 Titanic 資料集
df = sns.load_dataset('titanic')

# 檢視欄位與資料
print(df.head())
print(df.info())

#%%
# Step 2：確認目標
# 目標欄位
target = 'survived'

# 特徵欄位
features = ['pclass', 'sex', 'age', 'fare', 'sibsp', 'parch']


# 查看生存人數分布
print(df['survived'].value_counts())

# 計算平均年齡、票價
print(df[['age', 'fare']].mean())


#%%
# Step 3：擬定分析計畫
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.impute import SimpleImputer

# 填補缺失值
imputer = SimpleImputer(strategy='median')
df['age'] = imputer.fit_transform(df[['age']])

# 編碼類別欄位
le = LabelEncoder()
df['sex'] = le.fit_transform(df['sex'])


# 特徵與目標
X = df[features]
y = df[target]

# 分割訓練/測試集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)


# Step4：資料處理與分析

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# 1.	資料清理與轉換
# 2.	探索性分析（EDA）

# 3.	建模與評估
# 建立邏輯迴歸模型
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# 預測
y_pred = model.predict(X_test)

# 模型評估
print("Accuracy:", accuracy_score(y_test, y_pred))
print(confusion_matrix(y_test, y_pred))
print(classification_report(y_test, y_pred))


coefficients = pd.DataFrame({
    'Feature': X.columns,
    'Coefficient': model.coef_[0]
})
print(coefficients.sort_values(by='Coefficient', ascending=False))






