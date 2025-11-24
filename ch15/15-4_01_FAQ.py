# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 15-4_01_FAQ.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import jieba
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# === 1. 載入 FAQ 資料集 ===
faq_df = pd.read_csv("faq_dataset_expanded.csv")
questions = faq_df["question"].tolist()
answers = faq_df["answer"].tolist()

# === 2. 載入自訂詞典與停用詞 ===
jieba.load_userdict("my_dict.txt")  # 自訂詞典
with open("stopwords.txt", encoding="utf-8") as f:
    stopwords = set(line.strip() for line in f)

# === 3. 定義斷詞函式 ===
def tokenize(text):
    words = jieba.cut(text)
    return " ".join([w for w in words if w.strip() and w not in stopwords])

# 對 FAQ 問題斷詞並預處理
tokenized_questions = [tokenize(q) for q in questions]

# === 4. TF-IDF 建模 ===
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(tokenized_questions)

# === 5. 定義回答函式 ===
def get_answer(user_input, threshold=0.2):
    input_tok = tokenize(user_input)
    input_vec = vectorizer.transform([input_tok])
    sims = cosine_similarity(input_vec, tfidf_matrix)
    best_idx = sims.argmax()
    score = sims[0, best_idx]
    if score > threshold:
        return answers[best_idx]
    else:
        return "抱歉，我還無法理解這個問題，請換個方式問問看！"

# === 6. 問題互動測試 ===
while True:
    user_q = input("請輸入您的問題（輸入 exit 結束）：")
    if user_q.lower() in ["exit", "quit"]:
        break
    reply = get_answer(user_q)
    print("答覆：", reply)
