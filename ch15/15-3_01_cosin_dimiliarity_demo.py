# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 15-3_01_cosin_dimiliarity_demo.py
作者: PoYuan Cheng
==================================================
"""

from sklearn.metrics.pairwise import cosine_similarity

import pandas as pd

data = {
    "商品": ["熱銷商品", "商品A", "商品B"],
    "價格": [0.8, 0.7, 0.2],
    "品質評分": [0.9, 0.85, 0.4],
    "顧客滿意度": [0.7, 0.65, 0.9]
}

df = pd.DataFrame(data)
print(df)

features = df[["價格", "品質評分", "顧客滿意度"]]
# 取熱銷商品作為 baseline
baseline = features.iloc[0].values.reshape(1, -1)
df["與熱銷商品相似度"] = cosine_similarity(features, baseline)

print(df)
