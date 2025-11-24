# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 10-4_02_device_graph.py
作者: PoYuan Cheng
==================================================
"""


import pandas as pd
import matplotlib.pyplot as plt
import pickle
# 設定中文字型（以 Windows 的「微軟正黑體」為例）
plt.rcParams['font.family'] = 'Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False  # 避免負號顯示錯誤
# 設定整體字體大小
plt.rcParams.update({
    'font.size': 14,        # 基本字體大小
    'axes.titlesize': 18,   # 標題字體大小
    'axes.labelsize': 16,   # x 和 y 軸標籤字體大小
    'xtick.labelsize': 14,  # x 軸刻度字體
    'ytick.labelsize': 14   # y 軸刻度字體
})


# 載入
with open("funnel_by_device.pkl", "rb") as f:
    funnel_by_device = pickle.load(f)


#%%

# 三裝置統一視覺化：用長條圖比對漏斗表現
# 假設你前面已經用這段程式碼產出了每個裝置的漏斗統計：

funnel_by_device = {
    'PC': funnel_by_device['PC'],
    'Tablet': funnel_by_device['Tablet'],
    'Mobile': funnel_by_device['Mobile']
}
# 你可以這樣合併成一張長表：
# 合併所有 device_type 的漏斗結果
combined_funnel_df = pd.concat(
    [df.reset_index().assign(device=device) for device, df in funnel_by_device.items()],
    axis=0
)

# 假設 reset_index() 後的欄位是 'event_type'，改成 'Stage'
combined_funnel_df.rename(columns={"event_type": "Stage"}, inplace=True)

print(combined_funnel_df.columns)  # 確認欄位名稱



# 步驟二：用分組長條圖比較三種裝置的表現
# 我們使用 Seaborn 的 barplot() 繪製分組長條圖，比較各裝置在每個漏斗階段的使用者數：

import seaborn as sns
import matplotlib.pyplot as plt

# 準備繪圖資料
plot_df = combined_funnel_df[['device', 'Stage', 'Users']]

plt.figure(figsize=(10,6))
sns.barplot(data=plot_df, x='Stage', y='Users', hue='device')
plt.title('各裝置類型的漏斗階段使用者數比較')
plt.ylabel("使用者人數")
plt.xlabel("漏斗階段")
plt.legend(title='Device Type')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

