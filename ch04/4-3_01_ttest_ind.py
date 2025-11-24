# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 4-3_01_ttest_ind.py
作者: PoYuan Cheng
==================================================
"""

from scipy.stats import ttest_ind
import pandas as pd

# 假設已經有模擬資料 df_orders，格式包含 'gender', 'amount'
# 讀入 CSV 檔案
df_orders = pd.read_csv('purchase_data.csv')
# 查看前幾筆資料確認讀入成功
print(df_orders.head())

# 收集消費資料，包含消費者性別、消費金額等欄位
# 篩選兩個群組，男性的購物金額，及女性的購物金額
group_male = df_orders[df_orders['性別'] == '男']['購買金額']
group_female = df_orders[df_orders['性別'] == '女']['購買金額']
print(group_male)
print(group_female)
type(group_male)

# 計算平均值
# 一般會對比平均值的數據
# 初步觀察組間的差異
mean_male = group_male.mean()
mean_female = group_female.mean()
print(mean_male)
print(mean_female)

# 透過獨立樣本 t 檢定，比較男性與女性的平均消費金額
# 執行獨立樣本 t 檢定 (Welch's t-test)
# 報行結果會產生t_stat 代表 t值，p_value 則是 p值
t_stat, p_value = ttest_ind(group_male, group_female, equal_var=False)

print(f"男性平均消費金額: {mean_male:.2f}")
print(f"女性平均消費金額: {mean_female:.2f}")
print(f"t 值: {t_stat:.3f}")
print(f"p 值: {p_value:.4f}")

# 依據t值跟p值判斷差異是否顯著。	制定後續行銷策略建議
# 判斷是否有顯著差異
alpha = 0.05
if p_value < alpha:
    print("結論：男性與女性消費金額存在顯著差異。")
    print("建議：可考慮針對消費較高的性別設計差異化促銷策略。")
else:
    print("結論：男性與女性消費金額差異不顯著。")
    print("建議：促銷策略可統一規劃，無需分性別細分。")
