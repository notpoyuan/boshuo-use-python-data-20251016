# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 3_3_01_distribution.py
作者: PoYuan Cheng
==================================================
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 設定字型為微軟正黑體，避免顯示亂碼
plt.rcParams['font.family'] = 'Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False


# 讀取 CSV 檔案
df = pd.read_csv('sales_data.csv')
df.head(5)
print(df.columns)

#%%
# 資料集中的「購買金額」有離群值，去除後再繪製
# 你可以比較去除前 df，跟去除後 df_cleaned 的統計圖

Q1 = df['購買金額'].quantile(0.25)
Q3 = df['購買金額'].quantile(0.75)
IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

df_cleaned = df[(df['購買金額'] >= lower_bound) & (df['購買金額'] <= upper_bound)]

#%%

# 繪製範例：查看顧客的購買金額的分佈情況。

# 使用 Seaborn 繪製直方圖（Histogram）
# 可使用df資料集觀察分佈差異
sns.histplot(
    df_cleaned['購買金額'],   # 資料來源：df 資料框中的「購買金額」欄位
    bins=5,           # 分成 5 個區間（直方圖的柱狀數量）
    kde=True,         # 加上 Kernel Density Estimation（核密度曲線），幫助觀察分布趨勢
    color='skyblue'   # 設定直方圖的顏色為天藍色
)

plt.title('購買金額分佈 - 直方圖')  # 設定圖表標題
plt.xlabel('購買金額')
plt.ylabel('頻數')
# 儲存圖檔（副檔名決定格式，這裡儲存為 PNG）
plt.savefig('purchase_amount_hist.png', dpi=300, bbox_inches='tight')
plt.show()

#%%
# 2. 箱型圖（Box Plot）

# 箱型圖是一種統計圖表，用來展示數據的四分位數範圍、異常值（outliers）以及資料的集中趨勢。
# 箱型圖通過顯示中位數、四分位數和極值來幫助我們理解數據的變異性和對稱性。

# 使用 Seaborn 繪製箱型圖
# 可使用df資料集觀察分佈差異
sns.boxplot(
    y=df_cleaned['購買金額'],       # 指定 x 軸資料來源為 df 的「購買金額」欄位，直向箱形圖
    #y=df_cleaned['購買金額'],       # 指定 y 軸資料來源為 df 的「購買金額」欄位，橫向箱形圖    
    color='lightgreen'       # 設定箱型圖的顏色
)

# 設定圖表標題和 x 軸標籤
plt.title('購買金額分佈 - 箱型圖')   # 圖表的主標題
plt.xlabel('購買金額')             # x 軸的標籤名稱

# 儲存圖形為 PNG 檔案（300 dpi 高解析度）
plt.savefig('boxplot_purchase_amount.png', dpi=300, bbox_inches='tight')

# 顯示圖表
plt.show()

#%%

# 3. 小提琴圖（Violin Plot）
# 小提琴圖結合了箱型圖和核密度圖，它不僅展示了資料的分佈範圍，還能顯示資料的密度分佈。
# 這使得它成為檢視多個類別資料分佈的理想選擇，特別適合於比較不同類別之間的資料分佈。

# 使用 Seaborn 繪製小提琴圖
# 可使用df資料集觀察分佈差異
sns.violinplot(
    x='促銷渠道',            # 分類變數顯示在 x 軸（促銷渠道，如 Email、廣告、直銷等）
    y='購買金額',            # 數值變數顯示在 y 軸（要分析的購買金額）
    data=df_cleaned,                # 資料來源是 df 資料框（需包含上述欄位）
    palette='muted'         # 使用 Seaborn 提供的 muted 調色盤，讓圖表色彩柔和不刺眼
)

# 設定圖表標題
plt.title('不同促銷渠道的購買金額分佈 - 小提琴圖')

# 顯示圖表
plt.show()

# 儲存圖形為 PNG 檔案，解析度 300dpi，避免邊界被裁切
plt.savefig('violinplot_促銷渠道_購買金額.png', dpi=300, bbox_inches='tight')







