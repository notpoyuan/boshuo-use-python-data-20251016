# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 2_3_02_missingValueReport.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd


# 加入建議處理方式欄位（根據缺失比例給建議）
def suggest_action(pct):
    if pct == 0:
        return '無缺失'
    elif pct < 1:
        return '比例極低，通常可忽略'
    elif pct < 5:
        return '建議補值或加缺失標記'
    elif pct < 10:
        return '中度缺失，需補值 + 建缺失標記欄'
    else:
        return '高比例缺失，建議進一步分析處理'

# 修改csv檔名
df = pd.read_csv('demo_data_with_missing_outliers.csv')

# 建立缺失值報告 DataFrame
missing_report = pd.DataFrame({
    '欄位名稱': df.columns,
    '缺失筆數': df.isnull().sum().values,
    '缺失比例 (%)': (df.isnull().mean().values * 100).round(2)
})

missing_report['建議處理方式'] = missing_report['缺失比例 (%)'].apply(suggest_action)

# 顯示報告表
print(missing_report)

# 存成 CSV 檔（UTF-8 編碼，Excel 讀取不會亂碼）
missing_report.to_csv('缺失值報告表.csv', index=False, encoding='utf-8-sig')
