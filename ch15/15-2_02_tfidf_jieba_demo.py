# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 15-2_02_tfidf_jieba_demo.py
作者: PoYuan Cheng
==================================================
"""
import pandas as pd
import jieba
# !pip install jieba
# 步驟 1：準備文本資料（Documents）

docs = [
    "我喜歡喝咖啡，也喜歡拿鐵的香味。",
    "早上喝一杯咖啡讓我精神很好。",
    "茶的味道清香，我每天都會喝一壺綠茶。"
]


# 步驟 2：匯入並建立 TF-IDF 向量器
from sklearn.feature_extraction.text import TfidfVectorizer


# === 搭配 jieba 斷詞 ===
# 定義一個自訂的分詞函式，供 TfidfVectorizer 使用
def jieba_tokenizer(text):
    # 使用 jieba.lcut() 將輸入的中文文字切分成詞語列表
    # 例如："我喜歡喝咖啡" → ["我", "喜歡", "喝", "咖啡"]
    return jieba.cut(text, cut_all=False)

# 建立 TF-IDF 向量器，並指定分詞方法為 jieba_tokenizer
# 預設情況下，TfidfVectorizer 會以空白分詞（適合英文）
# 這裡改用 jieba 分詞，讓中文能正確切分成詞語
vectorizer = TfidfVectorizer(tokenizer=jieba_tokenizer)

# 對文件集 (docs) 執行 TF-IDF 計算
# 1. fit()：學習整個語料庫中的詞彙（建立字典）
# 2. transform()：計算每篇文件中每個詞的 TF-IDF 權重
# 結果會回傳一個文件 × 詞彙的矩陣 (tfidf_matrix)
tfidf_matrix = vectorizer.fit_transform(docs)


# 步驟 3：計算 TF-IDF 值

tfidf_matrix = vectorizer.fit_transform(docs)

# 步驟 4：查看結果（詞彙與權重）
# 取得詞彙清單
words = vectorizer.get_feature_names_out()

# 轉為表格查看
df_tfidf = pd.DataFrame(tfidf_matrix.toarray(), columns=words)
print(df_tfidf)



