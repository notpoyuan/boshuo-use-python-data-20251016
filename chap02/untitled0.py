# -*- coding: utf-8 -*-
"""
Created on Fri Sep 26 17:17:31 2025

@author: user
"""
'''
重點特徵
特徵	操作說明
缺失值	隨機在數值欄（購買金額、年齡）、類別欄（促銷渠道）與日期欄（購買日期）中注入 NaN
離群值	在部分交易中加入極高或極低的購買金額
可用欄位	含有：交易ID、性別、年齡、年齡層、促銷渠道、購買金額、購買日期等

'''
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

np.random.seed()  # 重現結果
n_customers = 1000
transaction_counter = 1

# 建立基本顧客資料
client_ids = [f'C{i+1:04}' for i in range(n_customers)]
genders = np.random.choice(['男', '女'], size=n_customers)
ages = np.random.randint(18, 66, size=n_customers)
regions = np.random.choice(['北部', '中部', '南部', '東部'], size=n_customers)
educations = np.random.choice(['高中', '專科', '大學', '研究所'], size=n_customers)

customers = pd.DataFrame({
    'clientID': client_ids,
    'gender': genders,
    'age': ages,
    'region': regions,
    'education': educations
})

# 建立交易紀錄
records = []

for i, row in customers.iterrows():
    n_orders = np.random.randint(3, 6)  # 每人 3~5 筆交易
    for _ in range(n_orders):
        if row['gender'] == '男':
            amount = np.random.normal(800, 50)
        else:
            amount = np.random.normal(760, 60)

        # 注入離群值（約 1%）
        if np.random.rand() < 0.01:
            amount *= np.random.choice([0.3, 5])

        days_offset = np.random.randint(0, 730)
        order_date = datetime(2023, 1, 1) + timedelta(days=days_offset)
        promo = '有使用折扣' if np.random.rand() < 0.3 else '無使用折扣'

        records.append({
            '交易ID': f'T{transaction_counter:06}',
            '客戶ID': row['clientID'],
            '性別': row['gender'],
            '年齡': row['age'],
            '居住地': row['region'],
            '教育程度': row['education'],
            '購買金額': round(amount, 2),
            '購買日期': order_date,
            '促銷渠道': promo
        })
        transaction_counter += 1

df = pd.DataFrame(records)

# ➤ 加入「年齡層」欄位（用於後續分群分析）
def categorize_age(age):
    if pd.isnull(age): return np.nan
    elif age <= 30: return '青年組'
    elif age <= 50: return '壯年組'
    else: return '熟齡組'

#df['年齡層'] = df['年齡'].apply(categorize_age)

# -------- 注入缺失值 --------
# 年齡 5% 缺失
df.loc[df.sample(frac=0.05).index, '年齡'] = np.nan

# 購買金額 3% 缺失
df.loc[df.sample(frac=0.03).index, '購買金額'] = np.nan

# 購買日期 2% 缺失
df.loc[df.sample(frac=0.02).index, '購買日期'] = pd.NaT

# 促銷渠道 4% 缺失
df.loc[df.sample(frac=0.04).index, '促銷渠道'] = np.nan

# -------- 資料預覽與輸出 --------
df = df.sort_values(by='購買日期')
df.to_csv('ex_data_with_missing_outliers.csv', index=False, encoding='utf-8-sig')
print(df.head())



