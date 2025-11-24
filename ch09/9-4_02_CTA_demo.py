# -*- coding: utf-8 -*-
"""
==================================================
檔案名稱: 9-4_02_CTA_demo.py
作者: PoYuan Cheng
==================================================
"""

import time

# 模擬即時事件流（user_id, event_type）
events_stream = [
    {'user_id': 1, 'event_type': 'visit'},
    {'user_id': 2, 'event_type': 'view_product'},
    {'user_id': 3, 'event_type': 'add_to_cart'},
    {'user_id': 4, 'event_type': 'search'},
    {'user_id': 5, 'event_type': 'purchase'}
]

# CTA 對應表（沿用前章邏輯）
cta_map = {
    'visit': '看看熱門商品',
    'view_product': '加入購物車',
    'add_to_cart': '立即結帳',
    'search': '猜你想找',
    'purchase': '再逛逛更多推薦'
}

# 模擬推播函式
def trigger_cta_push(user_id, event_type):
    cta_message = cta_map.get(event_type, '繼續探索')
    print(f"[推播訊息] 使用者 {user_id} ：{cta_message}")

# 模擬即時事件流處理
for event in events_stream:
    print(f"\n偵測到事件：User {event['user_id']} --> {event['event_type']}")
    trigger_cta_push(event['user_id'], event['event_type'])
    time.sleep(1)  # 模擬延遲
