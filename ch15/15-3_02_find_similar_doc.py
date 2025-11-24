# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 15-3_02_find_similar_doc.py
作者: PoYuan Cheng
==================================================
"""

import jieba
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

# === Step 1. 自訂 jieba 分詞器 ===
def jieba_tokenizer(text):
    return jieba.lcut(text)

# === Step 2. 建立文件集（模擬客服常見問題） ===
docs = [
    "我想查詢今天的營業時間",
    "請問付款方式有哪些",
    "怎麼前往市政府站",
    "有提供外送服務嗎",
    "營業時間是早上九點到晚上九點"
]

# === Step 3. 將文件轉換為 TF-IDF 向量 ===
vectorizer = TfidfVectorizer(tokenizer=jieba_tokenizer)
tfidf_matrix = vectorizer.fit_transform(docs)

# === Step 4. 使用者輸入查詢句 ===
query = "營業時間到幾點"

# 將查詢句轉換成 TF-IDF 向量
query_vec = vectorizer.transform([query])

# === Step 5. 計算查詢與文件之間的相似度 ===
cosine_sim = cosine_similarity(query_vec, tfidf_matrix).flatten()

# === Step 6. 找出最高分的文件 ===
best_match_index = cosine_sim.argmax()
best_score = cosine_sim[best_match_index]

# === Step 7. 顯示結果 ===
print("使用者查詢：", query)
print("\n各文件相似度分數：")
for i, score in enumerate(cosine_sim):
    print(f"文件{i+1}: {score:.3f} → {docs[i]}")

print("\n最相似文件：")
print(f"【文件{best_match_index+1}】({best_score:.3f})：{docs[best_match_index]}")
