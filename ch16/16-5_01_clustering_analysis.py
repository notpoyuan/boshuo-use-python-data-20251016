# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 16-5_01_clustering_analysis.py
作者: PoYuan Cheng
==================================================
"""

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

# 重新讀取.pkl並用df.info()檢查格式是否一致
df = pd.read_pickle("tips_cleaned.pkl")
df.info()


# 三、特徵工程與標準化
# 為避免不同變數尺度影響聚類效果，需先進行數值欄位的標準化處理（Z-score）。

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# 選擇關鍵數值欄位
X = df[["total_bill", "tip_pct", "size"]]

# 標準化處理
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)


# 建立 KMeans 模型
kmeans = KMeans(n_clusters=3, random_state=42)
df["cluster"] = kmeans.fit_predict(X_scaled)


# 進行 KMeans 聚類分析
# 先以K=3為例，進行初步聚類，並將結果加回原始資料框。

# 各群的平均特徵
df.groupby("cluster")[["total_bill", "tip_pct", "size"]].mean().to_csv("aa.csv")


# 繪製各變數在不同群的箱形圖
fig, axes = plt.subplots(1, 3, figsize=(18, 5))

sns.boxplot(x="cluster", y="total_bill", data=df, ax=axes[0])
axes[0].set_title("各群顧客的總消費分布")
axes[0].set_xlabel("Cluster")
axes[0].set_ylabel("Total Bill")

sns.boxplot(x="cluster", y="tip_pct", data=df, ax=axes[1])
axes[1].set_title("各群顧客的小費比例分布")
axes[1].set_xlabel("Cluster")
axes[1].set_ylabel("Tip Percentage")

sns.boxplot(x="cluster", y="size", data=df, ax=axes[2])
axes[2].set_title("各群顧客的用餐人數分布")
axes[2].set_xlabel("Cluster")
axes[2].set_ylabel("Size")

plt.tight_layout()
plt.show()

#%%

# 以分群建議，標註各群組，並產是分組名單


# 命名各群組
cluster_labels = {
    0: "A群 - 小額高比型",
    1: "B群 - 穩定聚餐型",
    2: "C群 - 高消低比型"
}

df["cluster_label"] = df["cluster"].map(cluster_labels)

# 各群的平均特徵摘要
group_summary = df.groupby("cluster_label")[["total_bill", "tip_pct", "size"]].mean().round(2)
print("各群平均特徵：")
print(group_summary)

# 顯示部分分群名單
print("\n分群名單（前10筆）：")
print(df[["total_bill", "tip_pct", "size", "cluster_label"]].head(10))


# 將分群資料儲存為 Excel 檔案
df.to_excel("tips_clustered.xlsx", index=False)

print("已成功儲存為 tips_clustered.xlsx")



