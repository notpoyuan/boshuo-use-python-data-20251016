# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 15-1_01_jieba_demo.py
作者: PoYuan Cheng
==================================================
"""

# !pip install jieba
import jieba  # 匯入 jieba 中文斷詞模組

# 要進行斷詞的原始文字
text = "我想了解營業時間和付款方式"

# 模式一：精確模式（cut_all=False）
# 精確模式：將句子精確地切開，通常用於分析文本內容（預設模式）
words_precise = jieba.cut(text, cut_all=False)
print("精確模式斷詞結果：", "/ ".join(words_precise))

# 模式二：全模式（cut_all=True）
# 全模式：找出句子中所有可能出現的詞語（包含重複）
words_full = jieba.cut(text, cut_all=True)
print("全模式斷詞結果：", "/ ".join(words_full))


#%%

text = "我想從市政府站出發去信義區"
words = jieba.cut(text)
print("未自訂詞彙：", "/ ".join(words))

# 加入自訂詞後：
jieba.add_word("市政府站")

words = jieba.cut(text)
print("已加入自訂詞：", "/ ".join(words))

#%%
# 載入自訂詞典檔（需是 UTF-8 編碼）

# 必須在第一次 cut() 前載入自訂詞典
# 需關閉檔案，再重新啟動執行
jieba.load_userdict("my_dict.txt")
text = "市政府站的營業時間與付款方式是？"
words = jieba.cut(text)
print("已加入自訂詞：", "/ ".join(words))



