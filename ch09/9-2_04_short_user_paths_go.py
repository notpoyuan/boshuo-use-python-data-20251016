# -*- coding: utf-8 -*-
"""

@author: user2
"""

import pandas as pd


import plotly.graph_objects as go
import plotly.io as pio
pio.renderers.default = 'browser'
# 這段程式會根據你提供的 Top 5 簡化路徑，畫出用戶行為流程的視覺化圖像，適合用來呈現轉換節點與流量分佈。你可以自由替換 data 中的路徑與數量以符合你實際的分析結果。需要幫你轉成互動式網頁或 PDF 圖表也可以告訴我。 




# 範例資料
data = {
    'short_path': [
        'visit > visit > visit',
        'visit > search > visit',
        'visit > add_to_cart > checkout',
        'visit > visit > view_product',
        'visit > visit > search'
    ],
    'frequency': [21, 15, 9, 8, 8]
}

df = pd.DataFrame(data)

# 將 path 拆成步驟
all_steps = []
for path in df['short_path']:
    steps = path.split(' > ')
    all_steps.extend(steps)

# 去除重複並保留順序
labels = list(dict.fromkeys(all_steps))

# 建立 source 和 target
sources = []
targets = []
values = []

for _, row in df.iterrows():
    steps = row['short_path'].split(' > ')
    freq = row['frequency']
    for i in range(len(steps) - 1):
        source = labels.index(steps[i])
        target = labels.index(steps[i + 1])
        sources.append(source)
        targets.append(target)
        values.append(freq)

# 畫出 Sankey 圖
fig = go.Figure(data=[go.Sankey(
    node=dict(
        pad=15,
        thickness=20,
        line=dict(color="black", width=0.5),
        label=labels
    ),
    link=dict(
        source=sources,
        target=targets,
        value=values
    ))])

fig.update_layout(title_text="簡化用戶行為路徑的 Sankey 圖", font_size=12)
fig.show()


