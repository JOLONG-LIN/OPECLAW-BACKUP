#!/usr/bin/env python3
"""
日本五一黄金周旅游行程 - 专业美化版 PPT
采用商务汇报风格，优化配色/字体/布局
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Cm
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor

# 专业配色方案
COLORS = {
    'primary': RGBColor(25, 55, 109),      # 深蓝主色 - 专业稳重
    'secondary': RGBColor(202, 43, 43),    # 红色强调 - 日本元素
    'accent': RGBColor(218, 165, 32),      # 金色点缀 - 高级感
    'light': RGBColor(245, 247, 250),      # 浅灰背景
    'dark': RGBColor(33, 37, 41),          # 深色文字
    'muted': RGBColor(108, 117, 125),      # 灰色辅助
    'white': RGBColor(255, 255, 255),
    'success': RGBColor(40, 167, 69),
}

def add_header(slide, title_text):
    """添加统一的页眉"""
    # 顶部色带
    header = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.33), Inches(0.8))
    header.fill.solid()
    header.fill.fore_color.rgb = COLORS['primary']
    header.line.fill.background()
    
    # 标题
    title = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(10), Inches(0.5))
    tf = title.text_frame
    tf.text = title_text
    p = tf.paragraphs[0]
    p.font.size = Pt(24)
    p.font.bold = True
    p.font.color.rgb = COLORS['white']
    
    # 装饰线
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(0.7), Inches(2), Inches(0.08))
    line.fill.solid()
    line.fill.fore_color.rgb = COLORS['accent']
    line.line.fill.background()

def add_footer(slide, page_num, total_pages):
    """添加统一的页脚"""
    footer = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(7.2), Inches(13.33), Inches(0.3))
    footer.fill.solid()
    footer.fill.fore_color.rgb = COLORS['dark']
    footer.line.fill.background()
    
    page_text = slide.shapes.add_textbox(Inches(12), Inches(7.25), Inches(1), Inches(0.2))
    tf = page_text.text_frame
    tf.text = f"{page_num} / {total_pages}"
    p = tf.paragraphs[0]
    p.font.size = Pt(10)
    p.font.color.rgb = COLORS['white']
    p.alignment = PP_ALIGN.RIGHT

def create_beautiful_card(slide, x, y, w, h, title, content, color=COLORS['primary']):
    """创建美观的信息卡片"""
    # 卡片背景
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    card.fill.solid()
    card.fill.fore_color.rgb = COLORS['white']
    card.line.color.rgb = color
    card.line.width = Pt(2)
    
    # 标题
    title_box = slide.shapes.add_textbox(x + Inches(0.2), y + Inches(0.15), w - Inches(0.4), Inches(0.4))
    tf = title_box.text_frame
    tf.text = title
    p = tf.paragraphs[0]
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = color
    
    # 内容
    content_box = slide.shapes.add_textbox(x + Inches(0.2), y + Inches(0.5), w - Inches(0.4), h - Inches(0.65))
    tf = content_box.text_frame
    tf.word_wrap = True
    tf.text = content
    for p in tf.paragraphs:
        p.font.size = Pt(11)
        p.font.color.rgb = COLORS['dark']
        p.space_after = Pt(4)

def create_japan_travel_beautiful_ppt(output_path="japan_golden_week_trip_pro.pptx"):
    prs = Presentation()
    blank = prs.slide_layouts[6]
    TOTAL_SLIDES = 10
    
    # ========== 幻灯片 1: 封面 ==========
    slide = prs.slides.add_slide(blank)
    
    # 背景渐变效果
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.33), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = COLORS['primary']
    bg.line.fill.background()
    
    # 装饰元素
    decor = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(6), Inches(13.33), Inches(1.5))
    decor.fill.solid()
    decor.fill.fore_color.rgb = COLORS['secondary']
    decor.line.fill.background()
    
    # 主标题
    title = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(11.33), Inches(1.5))
    tf = title.text_frame
    tf.text = "日本黄金周旅游行程"
    p = tf.paragraphs[0]
    p.font.size = Pt(48)
    p.font.bold = True
    p.font.color.rgb = COLORS['white']
    p.alignment = PP_ALIGN.CENTER
    
    # 副标题
    subtitle = slide.shapes.add_textbox(Inches(1), Inches(3.3), Inches(11.33), Inches(0.8))
    tf = subtitle.text_frame
    tf.text = "东京・京都・大阪 8 天 7 夜深度游"
    p = tf.paragraphs[0]
    p.font.size = Pt(20)
    p.font.color.rgb = COLORS['white']
    p.alignment = PP_ALIGN.CENTER
    
    # 信息条
    info_bg = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(2), Inches(4.5), Inches(9.33), Inches(1.2))
    info_bg.fill.solid()
    info_bg.fill.fore_color.rgb = COLORS['white']
    info_bg.line.fill.background()
    
    info = slide.shapes.add_textbox(Inches(2.3), Inches(4.6), Inches(8.8), Inches(1))
    tf = info.text_frame
    tf.text = "📅 2026 年 4 月 29 日 - 5 月 6 日  │  ✈️ 东京进・大阪出  │  🏨 7 晚精选酒店  │  💰 预算 1.5-2.5 万/人"
    p = tf.paragraphs[0]
    p.font.size = Pt(12)
    p.font.color.rgb = COLORS['dark']
    p.alignment = PP_ALIGN.CENTER
    
    add_footer(slide, 1, TOTAL_SLIDES)
    
    # ========== 幻灯片 2: 行程亮点 ==========
    slide = prs.slides.add_slide(blank)
    add_header(slide, "行程亮点")
    
    highlights = [
        ("🏯 文化体验", "清水寺、伏见稻荷大社、\n岚山竹林、金阁寺"),
        ("🎢 主题乐园", "东京迪士尼乐园、\n日本环球影城 USJ"),
        ("🍜 美食探索", "筑地市场、黑门市场、\n道顿堀美食街"),
        ("🛍️ 购物天堂", "银座、心斋桥、新宿、\n临空城 Outlet"),
    ]
    
    for i, (title, content) in enumerate(highlights):
        x = Inches(0.7 + (i % 2) * 6.2)
        y = Inches(1.5 + (i // 2) * 2.8)
        create_beautiful_card(slide, x, y, Inches(5.8), Inches(2.5), title, content, COLORS['primary'])
    
    add_footer(slide, 2, TOTAL_SLIDES)
    
    # ========== 幻灯片 3: 行程总览 ==========
    slide = prs.slides.add_slide(blank)
    add_header(slide, "行程总览")
    
    # 时间轴
    timeline_y = Inches(2)
    days = [
        ("D1", "4/29", "抵达东京", "新宿/涩谷"),
        ("D2", "4/30", "东京市区", "浅草・银座・东京塔"),
        ("D3", "5/1", "迪士尼", "全天游玩"),
        ("D4", "5/2", "东京→京都", "清水寺・祇园"),
        ("D5", "5/3", "京都深度", "岚山・伏见稻荷"),
        ("D6", "5/4", "京都→大阪", "大阪城・心斋桥"),
        ("D7", "5/5", "环球影城", "全天游玩"),
        ("D8", "5/6", "返程", "临空城 Outlet"),
    ]
    
    for i, (day, date, title, desc) in enumerate(days):
        y = timeline_y + Inches(i * 0.95)
        
        # 日期框
        date_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), y, Inches(1.2), Inches(0.7))
        date_box.fill.solid()
        date_box.fill.fore_color.rgb = COLORS['secondary'] if i < 4 else COLORS['accent']
        date_box.line.fill.background()
        
        date_text = slide.shapes.add_textbox(Inches(0.6), y + Inches(0.15), Inches(1), Inches(0.4))
        tf = date_text.text_frame
        tf.text = f"{day}\n{date}"
        for p in tf.paragraphs:
            p.font.size = Pt(11)
            p.font.bold = True
            p.font.color.rgb = COLORS['white']
            p.alignment = PP_ALIGN.CENTER
        
        # 内容框
        content_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(2), y, Inches(10.8), Inches(0.7))
        content_box.fill.solid()
        content_box.fill.fore_color.rgb = COLORS['light']
        content_box.line.fill.background()
        
        content_text = slide.shapes.add_textbox(Inches(2.3), y + Inches(0.15), Inches(10.3), Inches(0.4))
        tf = content_text.text_frame
        tf.text = f"{title}  │  {desc}"
        for p in tf.paragraphs:
            p.font.size = Pt(13)
            p.font.color.rgb = COLORS['dark']
    
    add_footer(slide, 3, TOTAL_SLIDES)
    
    # ========== 幻灯片 4: 每日详情 - 东京 ==========
    slide = prs.slides.add_slide(blank)
    add_header(slide, "Day 1-3 东京深度游")
    
    content = """
    ┌─────────────────────────────────────────────────────────────────────────────┐
    │  第 1 天 4/29  抵达东京                                                      │
    │  ├─ 14:00 成田机场入境 → N'EX 成田特快 (1 小时) → 东京站                    │
    │  ├─ 17:00 酒店入住 (新宿/上野区域)                                          │
    │  └─ 18:30 新宿拉面街晚餐 → 涩谷十字路口夜景                                 │
    ├─────────────────────────────────────────────────────────────────────────────┤
    │  第 2 天 4/30  东京市区观光                                                  │
    │  ├─ 09:00 浅草寺 (雷门→仲见世通→本堂)                                       │
    │  ├─ 11:00 皇居外苑・二重桥                                                  │
    │  ├─ 13:00 银座午餐 + 购物                                                   │
    │  └─ 15:00 筑地市场 → 东京塔/六本木观景台                                    │
    ├─────────────────────────────────────────────────────────────────────────────┤
    │  第 3 天 5/1  东京迪士尼乐园                                                 │
    │  ├─ 08:00 抵达乐园 (开园前排队)                                             │
    │  ├─ 09:00-20:00 全天游玩 (美女与野兽、飞溅山必玩)                           │
    │  └─ 20:00 夜间烟花游行 → 返回酒店                                           │
    └─────────────────────────────────────────────────────────────────────────────┘
    """
    
    info_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(12.33), Inches(4.5))
    tf = info_box.text_frame
    tf.text = content.strip()
    for p in tf.paragraphs:
        p.font.size = Pt(12)
        p.font.color.rgb = COLORS['dark']
        p.font.name = 'Microsoft YaHei'
    
    # 交通提示
    tip = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(5.8), Inches(12.33), Inches(1.2))
    tip.fill.solid()
    tip.fill.fore_color.rgb = COLORS['light']
    tip.line.color.rgb = COLORS['primary']
    tip.line.width = Pt(2)
    
    tip_text = slide.shapes.add_textbox(Inches(0.7), Inches(5.95), Inches(12), Inches(0.9))
    tf = tip_text.text_frame
    tf.text = "🚇 交通推荐：东京地铁 72 小时券 1500 日元 | Suica IC 卡 (押金 500 日元) | JR 山手线环游市区"
    for p in tf.paragraphs:
        p.font.size = Pt(11)
        p.font.color.rgb = COLORS['dark']
    
    add_footer(slide, 4, TOTAL_SLIDES)
    
    # ========== 幻灯片 5: 每日详情 - 京都 ==========
    slide = prs.slides.add_slide(blank)
    add_header(slide, "Day 4-5 京都文化之旅")
    
    content = """
    ┌─────────────────────────────────────────────────────────────────────────────┐
    │  第 4 天 5/2  东京→京都 移动日                                               │
    │  ├─ 08:00 东京站 → 京都站 (新干线希望号 2.5 小时/13320 日元)                   │
    │  ├─ 11:00 酒店寄存行李 → 京都站拉面小路午餐                                 │
    │  ├─ 14:00 清水寺 (二年坂→三年坂→清水舞台)                                   │
    │  └─ 17:00 祇园花见小路 → 先斗町鸭川纳凉床晚餐                               │
    ├─────────────────────────────────────────────────────────────────────────────┤
    │  第 5 天 5/3  京都深度游                                                     │
    │  ├─ 08:00 岚山 (竹林小径→天龙寺→渡月桥)                                     │
    │  ├─ 11:00 金阁寺 (鹿苑寺)                                                   │
    │  ├─ 13:00 龙安寺枯山水庭园                                                  │
    │  └─ 15:00 伏见稻荷大社千本鸟居 → 鸭川散步 → 四条河原町晚餐                  │
    └─────────────────────────────────────────────────────────────────────────────┘
    """
    
    info_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(12.33), Inches(4))
    tf = info_box.text_frame
    tf.text = content.strip()
    for p in tf.paragraphs:
        p.font.size = Pt(12)
        p.font.color.rgb = COLORS['dark']
    
    tip = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(5.3), Inches(12.33), Inches(1.5))
    tip.fill.solid()
    tip.fill.fore_color.rgb = COLORS['light']
    tip.line.color.rgb = COLORS['primary']
    tip.line.width = Pt(2)
    
    tip_text = slide.shapes.add_textbox(Inches(0.7), Inches(5.45), Inches(12), Inches(1.2))
    tf = tip_text.text_frame
    tf.text = "🚃 交通推荐：市巴士 1 日券 700 日元 | ICOCA IC 卡 | 新干线提前 1 月预约指定席\n💡 京都景点分散，建议购买巴士券 + 早起出行避开人流"
    for p in tf.paragraphs:
        p.font.size = Pt(11)
        p.font.color.rgb = COLORS['dark']
        p.space_after = Pt(4)
    
    add_footer(slide, 5, TOTAL_SLIDES)
    
    # ========== 幻灯片 6: 每日详情 - 大阪 ==========
    slide = prs.slides.add_slide(blank)
    add_header(slide, "Day 6-8 大阪美食购物")
    
    content = """
    ┌─────────────────────────────────────────────────────────────────────────────┐
    │  第 6 天 5/4  京都→大阪 移动日                                               │
    │  ├─ 09:00 京都站 → 大阪站 (JR 新快速 30 分钟/580 日元)                        │
    │  ├─ 11:00 大阪城公园天守阁                                                  │
    │  ├─ 13:00 黑门市场午餐 (海鲜/和牛/河豚)                                      │
    │  └─ 15:00 心斋桥购物 → 道顿堀晚餐 (章鱼烧/大阪烧/蟹道乐)                    │
    ├─────────────────────────────────────────────────────────────────────────────┤
    │  第 7 天 5/5  日本环球影城 USJ                                               │
    │  ├─ 07:30 抵达 USJ (开园前 1 小时排队)                                        │
    │  ├─ 09:00-21:00 全天游玩 (任天堂世界、哈利波特、飞天恐龙)                   │
    │  └─ 21:00 夜间游行 → 返回酒店                                               │
    ├─────────────────────────────────────────────────────────────────────────────┤
    │  第 8 天 5/6  返程日                                                         │
    │  ├─ 09:00 临空城 Premium Outlet 购物                                        │
    │  └─ 14:00 关西机场 → 17:00 航班返程                                          │
    └─────────────────────────────────────────────────────────────────────────────┘
    """
    
    info_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(12.33), Inches(4.2))
    tf = info_box.text_frame
    tf.text = content.strip()
    for p in tf.paragraphs:
        p.font.size = Pt(12)
        p.font.color.rb = COLORS['dark']
        p.font.color.rgb = COLORS['dark']
    
    tip = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(5.5), Inches(12.33), Inches(1.4))
    tip.fill.solid()
    tip.fill.fore_color.rgb = COLORS['light']
    tip.line.color.rgb = COLORS['primary']
    tip.line.width = Pt(2)
    
    tip_text = slide.shapes.add_textbox(Inches(0.7), Inches(5.65), Inches(12), Inches(1.1))
    tf = tip_text.text_frame
    tf.text = "🎫 USJ 推荐：快速通行证 4/7 项 (提前官网购买) | 任天堂园区需整理券\n🚇 交通：大阪周游卡 1 日 2800 日元 (含 40+ 景点) | 南海电铁至关西机场"
    for p in tf.paragraphs:
        p.font.size = Pt(11)
        p.font.color.rgb = COLORS['dark']
        p.space_after = Pt(4)
    
    add_footer(slide, 6, TOTAL_SLIDES)
    
    # ========== 幻灯片 7: 酒店推荐 ==========
    slide = prs.slides.add_slide(blank)
    add_header(slide, "精选酒店推荐")
    
    hotels = """
    ┌──────────────────┬─────────────────────────┬──────────────┬─────────────────────┐
    │  城市            │  酒店名称               │  参考价格    │  推荐理由           │
    ├──────────────────┼─────────────────────────┼──────────────┼─────────────────────┤
    │  🗼 东京         │  新宿格拉斯丽酒店       │  ¥1500/晚   │  新宿站直达， Godzilla│
    │  (3 晚)           │  新宿王子大酒店         │  ¥1200/晚   │  性价比高，位置便利  │
    │                  │  上野东急 Stay          │  ¥900/晚    │  成田机场直达，安静  │
    ├──────────────────┼─────────────────────────┼──────────────┼─────────────────────┤
    │  ⛩️ 京都         │  京都世纪酒店           │  ¥1200/晚   │  京都站步行 1 分钟     │
    │  (2 晚)           │  京都里士满酒店         │  ¥900/晚    │  简约现代，干净     │
    │                  │  十字酒店四条           │  ¥1500/晚   │  繁华商圈，购物便利  │
    ├──────────────────┼─────────────────────────┼──────────────┼─────────────────────┤
    │  🏯 大阪         │  大阪蒙特利格拉斯梅尔   │  ¥1300/晚   │  难波站直达，欧式风  │
    │  (2 晚)           │  心斋桥大和鲁内         │  ¥900/晚    │  心斋桥商圈核心     │
    │                  │  梅田东急 Stay          │  ¥1000/晚   │  梅田枢纽，交通方便  │
    └──────────────────┴─────────────────────────┴──────────────┴─────────────────────┘
    
    💡 五一黄金周酒店价格翻倍，建议提前 2-3 个月预订！选择车站附近可减少通勤时间。
    """
    
    info_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(12.33), Inches(5.5))
    tf = info_box.text_frame
    tf.text = hotels.strip()
    for p in tf.paragraphs:
        p.font.size = Pt(11)
        p.font.color.rgb = COLORS['dark']
    
    add_footer(slide, 7, TOTAL_SLIDES)
    
    # ========== 幻灯片 8: 预算明细 ==========
    slide = prs.slides.add_slide(blank)
    add_header(slide, "预算明细 (每人)")
    
    budget = """
    ┌──────────────────────────┬──────────────────┬─────────────────────────────────┐
    │  项目                    │  金额 (RMB)      │  说明                           │
    ├──────────────────────────┼──────────────────┼─────────────────────────────────┤
    │  ✈️ 往返机票             │  ¥4,000-8,000   │  五一高价，提前 2-3 月订红眼航班  │
    ├──────────────────────────┼──────────────────┼─────────────────────────────────┤
    │  🏨 酒店住宿 (7 晚)        │  ¥7,000-14,000  │  五一翻倍，平日¥500-1000/晚     │
    ├──────────────────────────┼──────────────────┼─────────────────────────────────┤
    │  🚃 交通 (含新干线)      │  ¥2,500-3,500   │  新干线¥650+ 市区交通+ 机场快线  │
    ├──────────────────────────┼──────────────────┼─────────────────────────────────┤
    │  🎫 景点门票             │  ¥1,500-2,500   │  迪士尼¥400+USJ¥500+ 其他       │
    ├──────────────────────────┼──────────────────┼─────────────────────────────────┤
    │  🍜 餐饮 (8 天)           │  ¥4,000-8,000   │  每日¥500-1000(丰俭由人)        │
    ├──────────────────────────┼──────────────────┼─────────────────────────────────┤
    │  💳 签证 + 保险          │  ¥500-1,000     │  单次签证 + 旅游意外险          │
    ├──────────────────────────┼──────────────────┼─────────────────────────────────┤
    │  💰 总计 (不含购物)      │  ¥19,500-37,000 │  经济型/舒适型/豪华型          │
    └──────────────────────────┴──────────────────┴─────────────────────────────────┘
    
    💡 省钱技巧：JR Pass 7 日券¥1400 (如行程包含长距离移动) | 便利店早餐 | 平价连锁店 (松屋/吉野家)
    """
    
    info_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(12.33), Inches(5.5))
    tf = info_box.text_frame
    tf.text = budget.strip()
    for p in tf.paragraphs:
        p.font.size = Pt(11)
        p.font.color.rgb = COLORS['dark']
    
    add_footer(slide, 8, TOTAL_SLIDES)
    
    # ========== 幻灯片 9: 实用信息 ==========
    slide = prs.slides.add_slide(blank)
    add_header(slide, "实用信息与贴士")
    
    tips = """
    ┌─────────────────────────────────────────────────────────────────────────────────┐
    │  📱 必备 APP                                                                     │
    │  Google Maps (导航) | 乘换案内 (交通) | Tabelog (美食) | Google 翻译             │
    │  Booking/Agoda (住宿) | Klook/KKday (门票) | 极简汇率                           │
    ├─────────────────────────────────────────────────────────────────────────────────┤
    │  💳 支付与货币                                                                   │
    │  现金：建议兑换 5-10 万日元 (很多小店只收现金)                                    │
    │  信用卡：Visa/Mastercard 通用                                                    │
    │  支付宝/微信：大商场/便利店/药妆店可用                                          │
    │  取现：7-11 ATM 可用银联卡取现 (汇率优)                                          │
    ├─────────────────────────────────────────────────────────────────────────────────┤
    │  🌐 网络通讯                                                                     │
    │  流量卡：¥50/7 天 (推荐) | 国际漫游：¥30/天 | WiFi 蛋：¥40/天                    │
    ├─────────────────────────────────────────────────────────────────────────────────┤
    │  📞 紧急电话                                                                     │
    │  报警 110 | 火警/急救 119 | 中国驻日使馆 03-3403-3065                           │
    └─────────────────────────────────────────────────────────────────────────────────┘
    """
    
    info_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(12.33), Inches(5.5))
    tf = info_box.text_frame
    tf.text = tips.strip()
    for p in tf.paragraphs:
        p.font.size = Pt(12)
        p.font.color.rgb = COLORS['dark']
        p.space_after = Pt(6)
    
    add_footer(slide, 9, TOTAL_SLIDES)
    
    # ========== 幻灯片 10: 注意事项 ==========
    slide = prs.slides.add_slide(blank)
    add_header(slide, "五一黄金周注意事项")
    
    warnings = """
    ┌─────────────────────────────────────────────────────────────────────────────────┐
    │  ⚠️ 人潮预警                                                                     │
    │  五一期间 (4/29-5/6) 是日本全国连休，人流量是平时的 3-5 倍！                        │
    │  热门景点排队 1-2 小时是常态，做好心理准备                                        │
    ├─────────────────────────────────────────────────────────────────────────────────┤
    │  🚃 交通预订                                                                     │
    │  新干线/特急列车：提前 1 个月预约指定席 (现场基本无票)                             │
    │  JR Pass：如购买需提前兑换划位                                                   │
    │  市区地铁：早晚高峰避开 (7:30-9:00, 17:30-19:00)                                │
    ├─────────────────────────────────────────────────────────────────────────────────┤
    │  🎫 门票预订                                                                     │
    │  迪士尼/USJ：提前官网购票，USJ 任天堂园区需预约整理券                            │
    │  热门餐厅：提前 1-2 周预约 (尤其是蟹道乐、高级寿司)                              │
    ├─────────────────────────────────────────────────────────────────────────────────┤
    │  🏨 住宿提醒                                                                     │
    │  五一价格翻倍，尽早预订！选择车站附近可减少通勤时间                              │
    │  推荐连锁：东横 INN、APA、多米、里士满 (品质稳定)                                │
    ├─────────────────────────────────────────────────────────────────────────────────┤
    │  🎒 其他建议                                                                     │
    │  早起出行 (8 点前到达热门景点) | 带现金 | 穿舒适鞋 | 带折叠伞                    │
    └─────────────────────────────────────────────────────────────────────────────────┘
    """
    
    info_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(12.33), Inches(5.5))
    tf = info_box.text_frame
    tf.text = warnings.strip()
    for p in tf.paragraphs:
        p.font.size = Pt(11)
        p.font.color.rgb = COLORS['dark']
        p.space_after = Pt(6)
    
    add_footer(slide, 10, TOTAL_SLIDES)
    
    # 保存
    prs.save(output_path)
    print(f"✅ 精美版日本旅游 PPT 已生成：{output_path}")
    return output_path

if __name__ == "__main__":
    create_japan_travel_beautiful_ppt()
