#!/usr/bin/env python3
"""
日本五一黄金周旅游行程 - PPT 生成器
8 天 7 夜 东京→京都→大阪
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

# 配色
MAIN_BLUE = RGBColor(37, 99, 235)
GREY3 = RGBColor(107, 114, 128)
LINE = RGBColor(209, 213, 219)
WHITE = RGBColor(255, 255, 255)
LIGHT_BG = RGBColor(243, 244, 246)
GREEN = RGBColor(34, 197, 94)
ORANGE = RGBColor(249, 115, 22)

def create_japan_travel_ppt(output_path="japan_golden_week_trip.pptx"):
    prs = Presentation()
    blank = prs.slide_layouts[6]
    
    # ========== 幻灯片 1: 封面 ==========
    slide = prs.slides.add_slide(blank)
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.33), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = LIGHT_BG
    bg.line.fill.background()
    
    title = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(11.33), Inches(1))
    tf = title.text_frame
    tf.text = "🇯🇵 日本五一黄金周旅游行程"
    p = tf.paragraphs[0]
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = MAIN_BLUE
    p.alignment = PP_ALIGN.CENTER
    
    subtitle = slide.shapes.add_textbox(Inches(1), Inches(3), Inches(11.33), Inches(0.8))
    tf = subtitle.text_frame
    tf.text = "8 天 7 夜 东京→京都→大阪 完整攻略"
    p = tf.paragraphs[0]
    p.font.size = Pt(20)
    p.font.color.rgb = GREY3
    p.alignment = PP_ALIGN.CENTER
    
    info = slide.shapes.add_textbox(Inches(1), Inches(4), Inches(11.33), Inches(2))
    tf = info.text_frame
    tf.text = """
📅 时间：2026 年 4 月 29 日 - 5 月 6 日（黄金周）
✈️ 路线：东京进・大阪出
🏨 住宿：东京 3 晚 + 京都 2 晚 + 大阪 2 晚
💰 预算：约 15000-25000 元/人（不含购物）
"""
    for p in tf.paragraphs:
        p.font.size = Pt(14)
        p.font.color.rgb = GREY3
    
    # ========== 幻灯片 2: 行程总览 ==========
    slide = prs.slides.add_slide(blank)
    title = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.33), Inches(0.6))
    tf = title.text_frame
    tf.text = "📋 行程总览"
    p = tf.paragraphs[0]
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = MAIN_BLUE
    
    content = slide.shapes.add_textbox(Inches(0.5), Inches(1), Inches(12.33), Inches(5.5))
    tf = content.text_frame
    tf.text = """
┌────────┬────────────────────────────────────────────────────────────────────┐
│  日期  │  行程安排                                                          │
├────────┼────────────────────────────────────────────────────────────────────┤
│ 第 1 天  │  抵达东京 → 酒店入住 → 新宿/涩谷逛街                               │
│ 4/29   │  交通：成田机场→市区 (N'EX 约 3000 日元/1 小时)                       │
├────────┼────────────────────────────────────────────────────────────────────┤
│ 第 2 天  │  浅草寺→皇居→银座→东京塔                                         │
│ 4/30   │  交通：地铁银座线/丸之内线 (24 小时券 800 日元)                      │
├────────┼────────────────────────────────────────────────────────────────────┤
│ 第 3 天  │  东京迪士尼乐园 全天                                             │
│ 5/1    │  门票：成人 7900-9400 日元 (提前官网购买)                            │
├────────┼────────────────────────────────────────────────────────────────────┤
│ 第 4 天  │  东京→京都 (新干线约 2.5 小时) → 清水寺→祇园                       │
│ 5/2    │  交通：JR 新干线 自由席 13320 日元 / 指定席 14320 日元              │
├────────┼────────────────────────────────────────────────────────────────────┤
│ 第 5 天  │  岚山→天龙寺→伏见稻荷大社→鸭川                                   │
│ 5/3    │  交通：京都市巴士 1 日券 700 日元                                   │
├────────┼────────────────────────────────────────────────────────────────────┤
│ 第 6 天  │  京都→大阪 (JR 约 30 分钟) → 大阪城→心斋桥→道顿堀                   │
│ 5/4    │  交通：JR 京都线 新快速 580 日元                                    │
├────────┼────────────────────────────────────────────────────────────────────┤
│ 第 7 天  │  日本环球影城 (USJ) 全天                                         │
│ 5/5    │  门票：成人 8600-9800 日元 (含任天堂园区需购快速券)                │
├────────┼────────────────────────────────────────────────────────────────────┤
│ 第 8 天  │  临空城 Outlet→关西机场→返程                                     │
│ 5/6    │  交通：南海电铁 难波→关西机场 930 日元/45 分钟                      │
└────────┴────────────────────────────────────────────────────────────────────┘
"""
    for p in tf.paragraphs:
        p.font.size = Pt(10)
        p.font.color.rgb = GREY3
    
    # ========== 幻灯片 3: 每日详细行程 - 东京 ==========
    slide = prs.slides.add_slide(blank)
    title = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.33), Inches(0.6))
    tf = title.text_frame
    tf.text = "🗼 第 1-3 天：东京行程详解"
    p = tf.paragraphs[0]
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = MAIN_BLUE
    
    content = slide.shapes.add_textbox(Inches(0.5), Inches(1), Inches(6.5), Inches(5.5))
    tf = content.text_frame
    tf.text = """
【第 1 天 4/29 抵达东京】
├─ 14:00 抵达成田机场，办理入境
├─ 15:30 搭乘 N'EX 成田特快→东京站 (约 1 小时)
├─ 17:00 酒店入住 (推荐新宿/上野区域)
├─ 18:30 晚餐：新宿拉面街/寿司
└─ 20:00 逛涩谷十字路口/涩谷 SKY 观景台

【第 2 天 4/30 东京市区】
├─ 09:00 浅草寺 (雷门→仲见世通→本堂)
├─ 11:00 皇居外苑 (二重桥拍照)
├─ 13:00 银座 午餐+逛街
├─ 15:00 筑地市场/丰洲市场
├─ 17:00 东京塔/六本木新城观景台
└─ 19:00 新宿/歌舞伎町 晚餐

【第 3 天 5/1 迪士尼】
├─ 08:00 抵达东京迪士尼乐园 (开园前排队)
├─ 09:00-20:00 游玩 (必看：美女与野兽、飞溅山)
├─ 12:00 园区内午餐 (推荐：皇后心餐厅)
├─ 18:00 夜间游行/烟花
└─ 21:00 返回酒店
"""
    for p in tf.paragraphs:
        p.font.size = Pt(11)
        p.font.color.rgb = GREY3
    
    # 交通信息
    traffic = slide.shapes.add_textbox(Inches(7.2), Inches(1), Inches(5.8), Inches(2.5))
    tf = traffic.text_frame
    tf.text = """
🚇 东京交通指南

【推荐票券】
├─ 东京地铁 24 小时券：800 日元
├─ 东京地铁 48 小时券：1200 日元
├─ 东京地铁 72 小时券：1500 日元
└─ Suica/Pasmo IC 卡：押金 500 日元

【主要线路】
├─ 银座线 (橙色)：浅草→银座→涩谷
├─ 丸之内线 (红色)：东京→新宿
├─ 大江户线 (紫色)：环状线
└─ JR 山手线 (绿色)：环状 JR 线
"""
    for p in tf.paragraphs:
        p.font.size = Pt(10)
        p.font.color.rgb = GREY3
    
    # 酒店推荐
    hotel = slide.shapes.add_textbox(Inches(7.2), Inches(3.7), Inches(5.8), Inches(2.5))
    tf = hotel.text_frame
    tf.text = """
🏨 东京酒店推荐

【新宿区域】⭐推荐
├─ 新宿格拉斯丽酒店：约 1500 元/晚
├─ 新宿王子大酒店：约 1200 元/晚
└─ 新宿东急 Stay：约 1000 元/晚

【上野区域】
├─ 上野东急 Stay：约 900 元/晚
└─ 三井花园饭店上野：约 1100 元/晚

💡 五一价格翻倍，尽早预订!
"""
    for p in tf.paragraphs:
        p.font.size = Pt(10)
        p.font.color.rgb = GREY3
    
    # ========== 幻灯片 4: 每日详细行程 - 京都 ==========
    slide = prs.slides.add_slide(blank)
    title = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.33), Inches(0.6))
    tf = title.text_frame
    tf.text = "⛩️ 第 4-5 天：京都行程详解"
    p = tf.paragraphs[0]
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = MAIN_BLUE
    
    content = slide.shapes.add_textbox(Inches(0.5), Inches(1), Inches(6.5), Inches(5.5))
    tf = content.text_frame
    tf.text = """
【第 4 天 5/2 东京→京都】
├─ 08:00 东京站→京都站 (新干线希望号 2.5 小时)
├─ 11:00 酒店寄存行李
├─ 12:00 京都站拉面小路 午餐
├─ 14:00 清水寺 (二年坂→三年坂→清水寺)
├─ 17:00 祇园/花见小路 (艺伎街)
└─ 19:00 先斗町 晚餐 (鸭川纳凉床)

【第 5 天 5/3 京都深度游】
├─ 08:00 岚山 (竹林小径→天龙寺→渡月桥)
├─ 11:00 金阁寺
├─ 13:00 龙安寺 (枯山水庭园)
├─ 15:00 伏见稻荷大社 (千本鸟居)
├─ 17:00 鸭川散步
└─ 19:00 四条河原町 晚餐+逛街
"""
    for p in tf.paragraphs:
        p.font.size = Pt(11)
        p.font.color.rgb = GREY3
    
    # 交通
    traffic = slide.shapes.add_textbox(Inches(7.2), Inches(1), Inches(5.8), Inches(2.5))
    tf = traffic.text_frame
    tf.text = """
🚃 京都交通指南

【推荐票券】
├─ 市巴士 1 日券：700 日元
├─ 地铁+巴士 2 日券：2000 日元
└─ ICOCA IC 卡：押金 500 日元

【新干线 东京→京都】
├─ 自由席：13320 日元 (约 650 元)
├─ 指定席：14320 日元 (约 700 元)
├─ 绿色车厢：19000 日元 (约 930 元)
└─ 车程：2 小时 30 分钟

💡 黄金周新干线爆满，提前 1 月预订!
"""
    for p in tf.paragraphs:
        p.font.size = Pt(10)
        p.font.color.rgb = GREY3
    
    # 酒店
    hotel = slide.shapes.add_textbox(Inches(7.2), Inches(3.7), Inches(5.8), Inches(2.5))
    tf = hotel.text_frame
    tf.text = """
🏨 京都酒店推荐

【京都站区域】⭐推荐 (交通便利)
├─ 京都世纪酒店：约 1200 元/晚
├─ 京都里士满酒店：约 900 元/晚
└─ 东横 INN 京都站：约 700 元/晚

【四条河原町】
├─ 十字酒店京都：约 1500 元/晚
└─ 京都祇园赛莱斯顿：约 1800 元/晚

【特色日式旅馆】
└─ 岚山温泉旅馆：约 3000 元/晚

💡 五一价格翻倍，尽早预订!
"""
    for p in tf.paragraphs:
        p.font.size = Pt(10)
        p.font.color.rgb = GREY3
    
    # ========== 幻灯片 5: 每日详细行程 - 大阪 ==========
    slide = prs.slides.add_slide(blank)
    title = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.33), Inches(0.6))
    tf = title.text_frame
    tf.text = "🏯 第 6-8 天：大阪行程详解"
    p = tf.paragraphs[0]
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = MAIN_BLUE
    
    content = slide.shapes.add_textbox(Inches(0.5), Inches(1), Inches(6.5), Inches(5.5))
    tf = content.text_frame
    tf.text = """
【第 6 天 5/4 京都→大阪】
├─ 09:00 京都站→大阪站 (JR 新快速 30 分钟)
├─ 10:00 酒店寄存行李
├─ 11:00 大阪城公园 (天守阁)
├─ 13:00 黑门市场 午餐 (海鲜/和牛)
├─ 15:00 心斋桥 购物
├─ 18:00 道顿堀 晚餐 (章鱼烧/大阪烧)
└─ 20:00 难波/心斋桥 逛街

【第 7 天 5/5 环球影城】
├─ 07:30 抵达 USJ (开园前 1 小时排队)
├─ 09:00-21:00 游玩
├─ 必玩：任天堂世界、哈利波特、飞天恐龙
├─ 12:00 园区内午餐
├─ 18:00 夜间游行
└─ 22:00 返回酒店

【第 8 天 5/6 返程】
├─ 09:00 临空城 Premium Outlet 购物
├─ 12:00 临空城 午餐
├─ 14:00 前往关西机场
└─ 17:00 航班返程
"""
    for p in tf.paragraphs:
        p.font.size = Pt(11)
        p.font.color.rgb = GREY3
    
    # 交通
    traffic = slide.shapes.add_textbox(Inches(7.2), Inches(1), Inches(5.8), Inches(2.5))
    tf = traffic.text_frame
    tf.text = """
🚇 大阪交通指南

【推荐票券】
├─ 大阪周游卡 1 日：2800 日元 (含景点)
├─ 大阪周游卡 2 日：3600 日元
├─ 大阪地铁 1 日券：800 日元
└─ ICOCA IC 卡：押金 500 日元

【京都→大阪】
├─ JR 新快速：580 日元/30 分钟
├─ 阪急电车：400 日元/45 分钟
└─ 京阪电车：410 日元/50 分钟

【市区→关西机场】
├─ 南海电铁 特急：1450 日元/35 分钟
├─ 南海电铁 快速：930 日元/45 分钟
└─ JR 关空快速：1210 日元/50 分钟
"""
    for p in tf.paragraphs:
        p.font.size = Pt(10)
        p.font.color.rgb = GREY3
    
    # 酒店
    hotel = slide.shapes.add_textbox(Inches(7.2), Inches(3.7), Inches(5.8), Inches(2.5))
    tf = hotel.text_frame
    tf.text = """
🏨 大阪酒店推荐

【难波/心斋桥】⭐推荐 (吃喝玩乐方便)
├─ 大阪蒙特利格拉斯梅尔：约 1300 元/晚
├─ 难波东方酒店：约 1100 元/晚
└─ 心斋桥大和鲁内酒店：约 900 元/晚

【梅田区域】(交通枢纽)
├─ 大阪希尔顿酒店：约 1800 元/晚
├─ 新阪急酒店：约 1200 元/晚
└─ 东急 Stay 梅田：约 1000 元/晚

💡 五一价格翻倍，尽早预订!
"""
    for p in tf.paragraphs:
        p.font.size = Pt(10)
        p.font.color.rgb = GREY3
    
    # ========== 幻灯片 6: 预算明细 ==========
    slide = prs.slides.add_slide(blank)
    title = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.33), Inches(0.6))
    tf = title.text_frame
    tf.text = "💰 预算明细 (每人)"
    p = tf.paragraphs[0]
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = MAIN_BLUE
    
    content = slide.shapes.add_textbox(Inches(0.5), Inches(1), Inches(12.33), Inches(5.5))
    tf = content.text_frame
    tf.text = """
┌──────────────────────┬─────────────────────┬─────────────────────────────────┐
│  项目                │  金额 (人民币)      │  备注                           │
├──────────────────────┼─────────────────────┼─────────────────────────────────┤
│ ✈️ 往返机票          │  4000-8000 元       │  五一期间价格高，提前 2-3 月订购  │
├──────────────────────┼─────────────────────┼─────────────────────────────────┤
│ 🏨 酒店住宿 (7 晚)     │  7000-14000 元      │  五一价格翻倍，平日 500-1000/晚  │
├──────────────────────┼─────────────────────┼─────────────────────────────────┤
│ 🚃 交通 (含新干线)    │  2500-3500 元       │  新干线 650 元 + 市区交通          │
├──────────────────────┼─────────────────────┼─────────────────────────────────┤
│ 🎫 门票              │  1500-2500 元       │  迪士尼 400 元+USJ500 元 + 其他    │
├──────────────────────┼─────────────────────┼─────────────────────────────────┤
│ 🍜 餐饮 (8 天)        │  4000-8000 元       │  每日 500-1000 元 (丰俭由人)       │
├──────────────────────┼─────────────────────┼─────────────────────────────────┤
│ 🛍️ 购物              │  视个人情况         │  药妆/电器/伴手礼               │
├──────────────────────┼─────────────────────┼─────────────────────────────────┤
│ 💳 其他 (签证/保险)   │  500-1000 元        │  单次签证 + 旅游险              │
├──────────────────────┼─────────────────────┼─────────────────────────────────┤
│ ✅ 总计 (不含购物)    │  19500-37000 元     │  经济型/舒适型/豪华型          │
└──────────────────────┴─────────────────────┴─────────────────────────────────┘

💡 省钱提示:
├─ 机票：提前 2-3 个月预订，选择红眼航班
├─ 酒店：选择商务酒店 (东横 INN/ APA/ 多米)
├─ 交通：购买 JR Pass 7 日券 29000 日元 (约 1400 元) 可能更划算
├─ 餐饮：便利店早餐 + 平价餐厅 (松屋/吉野家/一兰)
└─ 门票：提前官网预订有折扣
"""
    for p in tf.paragraphs:
        p.font.size = Pt(10)
        p.font.color.rgb = GREY3
    
    # ========== 幻灯片 7: 实用信息 ==========
    slide = prs.slides.add_slide(blank)
    title = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.33), Inches(0.6))
    tf = title.text_frame
    tf.text = "📱 实用信息与 APP 推荐"
    p = tf.paragraphs[0]
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = MAIN_BLUE
    
    content = slide.shapes.add_textbox(Inches(0.5), Inches(1), Inches(12.33), Inches(5.5))
    tf = content.text_frame
    tf.text = """
【必备 APP】
├─ 🗺️ 导航：Google Maps (最准确)
├─ 🚃 交通：乘换案内 (换乘查询)、JR 西日本 APP
├─ 🍜 美食：Tabelog (日本大众点评)、食べログ
├─ 🏨 住宿：Booking.com、Agoda、携程
├─ 💱 汇率：极简汇率
├─ 🗣️ 翻译：Google 翻译 (可离线)
└─ 🎫 门票：Klook、KKday、景点官网

【网络通讯】
├─ 选项 1：国内开通国际漫游 (约 30 元/天)
├─ 选项 2：日本流量卡 (约 50 元/7 天)
└─ 选项 3：租赁 WiFi 蛋 (约 40 元/天)

【货币支付】
├─ 现金：建议兑换 5-10 万日元 (很多小店只收现金)
├─ 信用卡：Visa/Mastercard 通用
├─ 支付宝/微信：大商场/便利店可用
└─ 取现：7-11 ATM 可用银联卡取现

【五一黄金周注意事项】⚠️
├─ ⚠️ 人流量是平时的 3-5 倍，景点排队时间长
├─ ⚠️ 新干线/特急列车务必提前预约座位
├─ ⚠️ 热门餐厅需提前 1-2 周预约
├─ ⚠️ 迪士尼/USJ 建议购买快速通行证
├─ ⚠️ 酒店价格翻倍，尽早预订
└─ ⚠️ 4 月 29 日 -5 月 6 日是全国连休，避开高峰出行

【紧急电话】
├─ 🚨 报警：110
├─ 🚒 火警/急救：119
├─ 🏥 急救咨询：#7119
└─ 🇨🇳 中国驻日本使馆：03-3403-3065
"""
    for p in tf.paragraphs:
        p.font.size = Pt(10)
        p.font.color.rgb = GREY3
    
    # 保存
    prs.save(output_path)
    print(f"✅ 日本五一旅游行程 PPT 已生成：{output_path}")
    return output_path

if __name__ == "__main__":
    from pptx.enum.shapes import MSO_SHAPE
    create_japan_travel_ppt()
