# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 1-2_01_method.py
作者: PoYuan Cheng
==================================================
"""

import seaborn as sns
import matplotlib.pyplot as plt
from scipy.stats import ttest_ind

# 設定中文顯示（避免圖中文字變成亂碼）
plt.rcParams['font.sans-serif'] = ['Microsoft JhengHei']  # 微軟正黑體
plt.rcParams['axes.unicode_minus'] = False  # 正確顯示負號

# 載入資料
titanic = sns.load_dataset('titanic')


# 1-2-1比較問題（Comparison）

# 計算男性與女性的存活率
survival_rate = titanic.groupby('sex')['survived'].mean()
print(survival_rate)

# 畫圖
sns.barplot(x='sex', y='survived', data=titanic)
plt.title("男性 vs 女性的存活率")
plt.show()

# t-test 檢定
male_survived = titanic[titanic['sex']=='male']['survived']
female_survived = titanic[titanic['sex']=='female']['survived']
t_stat, p_val = ttest_ind(male_survived, female_survived)
print("t-statistic:", t_stat, "p-value:", p_val)

#%%
# 1-2-2關聯問題（Association / Correlation）

# 箱形圖：年齡 vs 存活
sns.boxplot(x='survived', y='age', data=titanic)
plt.title("年齡與存活率關聯")
plt.show()

# 計算相關係數
corr = titanic[['age', 'survived']].corr()
print(corr)

#%%
# 1-2-3預測問題（Prediction / Forecasting）
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix

# 選取特徵
features = ['pclass', 'sex', 'age']
titanic_model = titanic[features].copy()
titanic_model['sex'] = titanic_model['sex'].map({'male':0, 'female':1})
titanic_model = titanic_model.fillna(titanic_model.mean())

X = titanic_model
y = titanic['survived']

# 分割訓練/測試集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# 建立模型
model = LogisticRegression()
model.fit(X_train, y_train)

# 預測
y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))

