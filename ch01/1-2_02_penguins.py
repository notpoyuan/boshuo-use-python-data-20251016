# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 1-2_02_penguins.py
作者: PoYuan Cheng
==================================================
"""

import seaborn as sns

df = sns.load_dataset("penguins")
df.dropna(inplace=True)  # 去除缺失值
df.head()





import matplotlib.pyplot as plt
from scipy.stats import f_oneway

# 比較問題（Comparison）
# 箱型圖
sns.boxplot(x="species", y="body_mass_g", data=df)
plt.show()

# ANOVA 檢定
adelie = df[df['species']=='Adelie']['body_mass_g']
chinstrap = df[df['species']=='Chinstrap']['body_mass_g']
gentoo = df[df['species']=='Gentoo']['body_mass_g']

f_stat, p_val = f_oneway(adelie, chinstrap, gentoo)
print(f"ANOVA p-value: {p_val:.5f}")

#%%
# 關聯問題（Association/Correlation）

# 散點圖
sns.scatterplot(x="bill_length_mm", y="bill_depth_mm", hue="species", data=df)
plt.show()

# 計算相關係數
corr = df['bill_length_mm'].corr(df['bill_depth_mm'])
print(f"Bill length vs Bill depth correlation: {corr:.2f}")

#%%
# 關聯問題（Association/Correlation）
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# 特徵與目標
X = df[['bill_length_mm','bill_depth_mm','flipper_length_mm','body_mass_g']]
y = df['species']

# 分割資料
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# 建模
model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

print(f"Accuracy: {accuracy_score(y_test, y_pred):.2f}")
