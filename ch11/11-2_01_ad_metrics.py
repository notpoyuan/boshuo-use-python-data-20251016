# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 11-2_01_ad_metrics.py
作者: PoYuan Cheng
==================================================
"""

# 1. 匯入套件
import pandas as pd


# 1. 載入資料
df = pd.read_csv('ad_performance_data.csv')
df.columns

# CTR（點擊率）= 點擊次數 ÷ 曝光次數 × 100%
df['CTR'] = (df['clicks'] / df['impressions']) * 100

# CPC（每次點擊成本）= 廣告費用 ÷ 點擊次數
df['CPC'] = df['ad_cost'] / df['clicks']

# CPA（每次轉換成本）= 廣告費用 ÷ 轉換次數
df['CPA'] = df['ad_cost'] / df['conversions']

# ROI（投資報酬率）= (營收 - 廣告費) ÷ 廣告費 × 100%
df['ROI'] = ((df['revenue'] - df['ad_cost']) / df['ad_cost']) * 100

# 避免出現無限大或 NaN（例如 clicks 或 conversions 為 0）
df.replace([float('inf'), -float('inf')], pd.NA, inplace=True)
df.fillna(0, inplace=True)


# 顯示前幾筆計算結果
print(df[['ad_id', 'platform', 'CTR', 'CPC', 'CPA', 'ROI']].head())

