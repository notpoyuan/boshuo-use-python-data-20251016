# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 15-2_03_tfidf_cleanText.py
作者: PoYuan Cheng
==================================================
"""
import pandas as pd
import jieba

# 步驟 1：準備文本資料（Documents）

docs = [
    "我喜歡喝咖啡，也喜歡拿鐵的香味。",
    "早上喝一杯咖啡讓我精神很好。",
    "茶的味道清香，我每天都會喝一壺綠茶。"
]


# 步驟 2：匯入並建立 TF-IDF 向量器
from sklearn.feature_extraction.text import TfidfVectorizer

import re

def clean_text(text):
    """
    清理中文文本：
    1. 移除標點符號（中英文）
    2. 移除全形符號與特殊字元
    3. 移除多餘空白、換行、emoji
    """
    # 移除中英文標點符號、全形符號
    text = re.sub(r"[^\u4e00-\u9fa5a-zA-Z0-9\s]", "", text)

    # 移除全形空白與多餘空格、換行、制表符等
    text = re.sub(r"\s+", " ", text).strip()

    # 移除常見表情符號或特殊符號（例如 💕😂🤣）
    emoji_pattern = re.compile(
        "["
        "\U0001F600-\U0001F64F"  # 表情符號 (😀 - 😏)
        "\U0001F300-\U0001F5FF"  # 符號 & 圖形 (🌸 - 🌀)
        "\U0001F680-\U0001F6FF"  # 交通 & 地圖符號 (🚗 - 🚀)
        "\U0001F1E0-\U0001F1FF"  # 國旗 (🇹🇼 - 🇯🇵)
        "]+",
        flags=re.UNICODE
    )
    text = emoji_pattern.sub("", text)

    return text

# 使用外部詞典檔（自訂專有詞彙）
jieba.load_userdict("my_dict.txt")

# === 搭配 jieba 斷詞 ===
# 定義一個自訂的分詞函式，供 TfidfVectorizer 使用
def jieba_tokenizer(text):
    # 使用 jieba.lcut() 將輸入的中文文字切分成詞語列表
    # 例如："我喜歡喝咖啡" → ["我", "喜歡", "喝", "咖啡"]
    return jieba.cut(text, cut_all=False)


# 建立 TF-IDF 向量器（文字特徵轉換器）
# 參數說明：
# tokenizer：指定自訂的中文斷詞函式（這裡使用 jieba_tokenizer）
# stop_words：指定停用詞（從 stopwords.txt 讀入，移除無意義詞，如「的」「是」「也」等）
vectorizer = TfidfVectorizer(
    tokenizer=jieba_tokenizer,
    stop_words=open("stopwords.txt", encoding="utf-8").read().splitlines()
)

# 將文件集 (docs) 轉換成 TF-IDF 矩陣
# fit_transform() 做了兩件事：
# fit()：學習整個語料庫的詞彙（建立字典）
# transform()：計算每篇文件中各詞的 TF-IDF 權重
# 最終輸出為一個稀疏矩陣 (sparse matrix)，
# 其中每一列代表一篇文件，每一欄代表一個詞的 TF-IDF 分數。
tfidf_matrix = vectorizer.fit_transform(docs)




# 步驟 3：計算 TF-IDF 值

tfidf_matrix = vectorizer.fit_transform(docs)

# 步驟 4：查看結果（詞彙與權重）
# 取得詞彙清單
words = vectorizer.get_feature_names_out()

# 轉為表格查看
df_tfidf = pd.DataFrame(tfidf_matrix.toarray(), columns=words)
print(df_tfidf)



