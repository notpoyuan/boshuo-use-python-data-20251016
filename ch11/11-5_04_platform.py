# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 11-5_04_platform.py
作者: PoYuan Cheng
==================================================
"""

# 1. 匯入套件
import pandas as pd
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


# 2. 載入資料
df = pd.read_csv('ab_test_data_ads.csv')

# ROI（投資報酬率）= (營收 - 廣告費) ÷ 廣告費 × 100%
df['ROI'] = ((df['revenue'] - df['ad_cost']) / df['ad_cost']) * 100

# 避免出現無限大或 NaN（例如 clicks 或 conversions 為 0）
df.replace([float('inf'), -float('inf')], pd.NA, inplace=True)
df.fillna(0, inplace=True)

#%%
# 轉換率差異只是運氣？還是真有影響？
from scipy.stats import ttest_ind
# 分平台做 T 檢定
ttest_results = {}
for platform in df['platform'].unique():
    a_roi = df[(df['platform'] == platform) & (df['ab_version'] == 'A')]['ROI']
    b_roi = df[(df['platform'] == platform) & (df['ab_version'] == 'B')]['ROI']
    t_stat, p_value = ttest_ind(a_roi, b_roi, equal_var=False)
    ttest_results[platform] = {
        "t統計量": round(t_stat, 2),
        "p值": round(p_value, 4)
    }

# 顯示結果
summary_df = pd.DataFrame(ttest_results).T
summary_df.index.name = "平台"
print(summary_df)


# ROI 分布圖：不同平台 + A/B版本
g = sns.FacetGrid(df, col="platform", hue="ab_version", height=4, aspect=1.2)
g.map(sns.kdeplot, "ROI", fill=True, alpha=0.5).add_legend()
plt.suptitle("不同平台下 A/B 版本 ROI 分布比較", y=1.05)
plt.tight_layout()
plt.show()


