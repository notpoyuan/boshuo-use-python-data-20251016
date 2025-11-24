# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 15-2_01_tfidf_demo.py
作者: PoYuan Cheng
==================================================
"""
import pandas as pd

# 步驟 1：準備文本資料（Documents）

docs = [
    "我喜歡喝咖啡，也喜歡拿鐵的香味。",
    "早上喝一杯咖啡讓我精神很好。",
    "茶的味道清香，我每天都會喝一壺綠茶。"
]


# 步驟 2：匯入並建立 TF-IDF 向量器
from sklearn.feature_extraction.text import TfidfVectorizer
vectorizer = TfidfVectorizer()

# 步驟 3：計算 TF-IDF 值

tfidf_matrix = vectorizer.fit_transform(docs)

# 步驟 4：查看結果（詞彙與權重）
# 取得詞彙清單
words = vectorizer.get_feature_names_out()

# 轉為表格查看
df_tfidf = pd.DataFrame(tfidf_matrix.toarray(), columns=words)
print(df_tfidf)



