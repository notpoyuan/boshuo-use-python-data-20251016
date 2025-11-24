# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 15-3_03_find_vote_result.py
作者: PoYuan Cheng
==================================================
"""
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import matplotlib.pyplot as plt
# 各選區預測結果

# 設定中文顯示（避免圖中文字變成亂碼）
plt.rcParams['font.sans-serif'] = ['Microsoft JhengHei']  # 微軟正黑體
plt.rcParams['axes.unicode_minus'] = False  # 正確顯示負號

# -------------------------------
# Step 1: 讀取資料
# -------------------------------
districts = pd.read_csv("vote.csv")

# 印出前幾筆資料，確認欄位名稱與格式是否正確
print(districts.head())

# -------------------------------
# Step 2: 設定全國最終實際得票率
# -------------------------------
# 建立一個 DataFrame，代表全國三位候選人的最終得票率比例
actual = pd.DataFrame({
    "候選人": ["A", "B", "C"],
    "得票率": [0.45, 0.35, 0.20]
})

# 將全國得票率轉成向量，方便後續計算餘弦相似度（reshape成 2D 陣列）
actual_vec = actual["得票率"].values.reshape(1, -1)

# -------------------------------
# Step 3: 計算各選區與全國實際得票率的餘弦相似度
# -------------------------------
results = []

# vote.csv 有10個選區，逐一計算相似度
# 使用 for 迴圈，逐一處理每一個選區的資料
# range(districts.shape[0]) 表示從第 0 筆跑到最後一筆（根據資料筆數自動決定）
for i in range(districts.shape[0]):

    # 取出第 i 筆資料（第 i 個選區）中，A、B、C 三位候選人的得票率
    # 並 reshape(1, -1) 成為二維向量，以符合 cosine_similarity 的輸入格式
    district_vec = districts.loc[i, ["A", "B", "C"]].values.reshape(1, -1)

    # 計算全國得票率向量 actual_vec 與當前選區向量 district_vec 的餘弦相似度
    # cosine_similarity 會輸出一個 1x1 的矩陣，因此取 [0, 0] 取得實際數值
    sim = cosine_similarity(actual_vec, district_vec)[0, 0]

    # 將選區名稱與對應的相似度組成字典並存入 results 清單
    results.append({
        "選區": districts.loc[i, "選區"],   # 選區名稱
        "餘弦相似度": sim                   # 該選區與全國結果的相似度
    })

# 將結果轉成 DataFrame，方便後續操作與顯示    
similarity_df = pd.DataFrame(results)

# -------------------------------
# Step 4: 找出前5個最接近全國得票率的選區
# -------------------------------
top5 = similarity_df.sort_values(by="餘弦相似度", ascending=False).head(5)

print("前5個最接近全國得票率的選區與餘弦相似度：")
print(top5)

# 找出相似度最高的選區（章魚里）
best_match = similarity_df.loc[similarity_df["餘弦相似度"].idxmax(), "選區"]

# 顯示所有選區的相似度及最接近的章魚里選區名稱
print(similarity_df)
print("\n最接近全國實際結果的選區：")
print(best_match)


# -------------------------------
# Step 5: 視覺化呈現結果
# -------------------------------
plt.figure(figsize=(10, 6))

# 繪製條形圖，X軸為選區名稱，Y軸為餘弦相似度
bars = plt.bar(similarity_df["選區"], similarity_df["餘弦相似度"], color="skyblue")

# 將最接近的選區（章魚里）柱子顏色改為橘色並標記
# 突顯章魚里選區
for bar, district in zip(bars, similarity_df["選區"]):
    if district == best_match:
        bar.set_color("orange")
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.0002,
                 f"章魚里 → {district}", ha="center", fontsize=10, color="red")

# 設定圖表標題與軸標籤
plt.title("各選區與全國實際得票率的餘弦相似度", fontsize=14)
plt.xlabel("選區")
plt.ylabel("餘弦相似度")
# 限制 Y 軸範圍使差異更明顯
plt.ylim(0.997, 1)
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.tight_layout() # 自動調整排版
plt.show()



