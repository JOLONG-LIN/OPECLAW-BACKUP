#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.units import cm
import os

# Register Chinese fonts
try:
    # Try system Chinese fonts
    font_paths = [
        '/System/Library/Fonts/PingFang.ttc',  # macOS PingFang
        '/System/Library/Fonts/STHeiti Light.ttc',  # macOS Heiti
        '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',  # Linux WenQuanYi
        'C:/Windows/Fonts/simhei.ttf',  # Windows SimHei
    ]
    
    font_registered = False
    for font_path in font_paths:
        if os.path.exists(font_path):
            try:
                pdfmetrics.registerFont(TTFont('ChineseFont', font_path))
                font_registered = True
                print(f"Registered font: {font_path}")
                break
            except Exception as e:
                print(f"Failed to register {font_path}: {e}")
                continue
    
    if not font_registered:
        print("Warning: No Chinese font found, using default Helvetica")
        
except Exception as e:
    print(f"Font registration error: {e}")

# Create PDF
output_path = '/Users/jameslin/.openclaw/workspace/claude-code/日本5天行程优化版.pdf'
doc = SimpleDocTemplate(output_path, pagesize=A4,
                        rightMargin=2*cm, leftMargin=2*cm,
                        topMargin=2*cm, bottomMargin=2*cm)

# Container for elements
story = []

# Styles
styles = getSampleStyleSheet()

# Check if Chinese font is available
try:
    pdfmetrics.getFont('ChineseFont')
    chinese_font = 'ChineseFont'
except:
    chinese_font = 'Helvetica'

title_style = ParagraphStyle(
    'ChineseTitle',
    parent=styles['Heading1'],
    fontName=chinese_font,
    fontSize=20,
    textColor=colors.HexColor('#DC3545'),
    alignment=1,  # Center
    spaceAfter=12,
)

subtitle_style = ParagraphStyle(
    'ChineseSubtitle',
    parent=styles['Normal'],
    fontName=chinese_font,
    fontSize=12,
    textColor=colors.HexColor('#666666'),
    alignment=1,
    spaceAfter=20,
)

heading_style = ParagraphStyle(
    'ChineseHeading',
    parent=styles['Heading2'],
    fontName=chinese_font,
    fontSize=14,
    textColor=colors.HexColor('#DC3545'),
    spaceAfter=10,
)

subheading_style = ParagraphStyle(
    'ChineseSubheading',
    parent=styles['Heading3'],
    fontName=chinese_font,
    fontSize=12,
    textColor=colors.HexColor('#007BFF'),
    spaceAfter=8,
)

normal_style = ParagraphStyle(
    'ChineseNormal',
    parent=styles['Normal'],
    fontName=chinese_font,
    fontSize=10,
    spaceAfter=6,
)

table_header_style = ParagraphStyle(
    'TableHeader',
    parent=styles['Normal'],
    fontName=chinese_font,
    fontSize=9,
    textColor=colors.white,
    alignment=1,
)

table_cell_style = ParagraphStyle(
    'TableCell',
    parent=styles['Normal'],
    fontName=chinese_font,
    fontSize=9,
)

warning_style = ParagraphStyle(
    'Warning',
    parent=styles['Normal'],
    fontName=chinese_font,
    fontSize=11,
    textColor=colors.HexColor('#FF5722'),
)

# Title
story.append(Paragraph('日本5天4晚行程攻略', title_style))
story.append(Paragraph('2026年5月1日 - 5月5日 | 五一黄金周', subtitle_style))
story.append(Spacer(1, 0.5*cm))

# Flight Info
story.append(Paragraph('航班信息（已确认）', subheading_style))
flight_data = [
    [Paragraph('<b>航班</b>', table_header_style), 
     Paragraph('<b>日期</b>', table_header_style), 
     Paragraph('<b>时间</b>', table_header_style), 
     Paragraph('<b>航段</b>', table_header_style)],
    [Paragraph('HX608', table_cell_style), 
     Paragraph('5月1日', table_cell_style), 
     Paragraph('09:10→14:55', table_cell_style), 
     Paragraph('香港→成田', table_cell_style)],
    [Paragraph('HX605', table_cell_style), 
     Paragraph('5月5日', table_cell_style), 
     Paragraph('14:50→18:45', table_cell_style), 
     Paragraph('成田→香港', table_cell_style)],
]
flight_table = Table(flight_data, colWidths=[3*cm, 3*cm, 4*cm, 5*cm])
flight_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#007BFF')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
    ('FONTNAME', (0, 0), (-1, 0), chinese_font),
    ('FONTSIZE', (0, 0), (-1, 0), 10),
    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
    ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#F8F9FA')),
    ('GRID', (0, 0), (-1, -1), 1, colors.grey),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
]))
story.append(flight_table)
story.append(Spacer(1, 0.5*cm))

# Day 1
story.append(Paragraph('第1天 | 5月1日（周四）| 抵达成田→涩谷SKY', heading_style))
story.append(Paragraph('<b>⚠️ 重要提醒：涩谷SKY必须提前2周预约！</b>', warning_style))
story.append(Spacer(1, 0.3*cm))

day1_data = [
    [Paragraph('<b>时间</b>', table_header_style), 
     Paragraph('<b>活动</b>', table_header_style), 
     Paragraph('<b>详情</b>', table_header_style)],
    [Paragraph('14:55', table_cell_style), 
     Paragraph('抵达成田', table_cell_style), 
     Paragraph('入境手续（30-45分钟）', table_cell_style)],
    [Paragraph('16:00', table_cell_style), 
     Paragraph('购买Suica卡', table_cell_style), 
     Paragraph('押金500+充值2000日元', table_cell_style)],
    [Paragraph('16:30', table_cell_style), 
     Paragraph('前往新宿', table_cell_style), 
     Paragraph('成田特快N\'EX（80分钟，3070日元）', table_cell_style)],
    [Paragraph('18:00', table_cell_style), 
     Paragraph('酒店入住', table_cell_style), 
     Paragraph('新宿区域酒店', table_cell_style)],
    [Paragraph('19:00', table_cell_style), 
     Paragraph('晚餐', table_cell_style), 
     Paragraph('一兰拉面或一风堂', table_cell_style)],
    [Paragraph('20:30', table_cell_style), 
     Paragraph('<b>涩谷SKY</b>', table_cell_style), 
     Paragraph('<b>必去！夜景绝美（1800日元）</b>', table_cell_style)],
    [Paragraph('22:00', table_cell_style), 
     Paragraph('返回酒店', table_cell_style), 
     Paragraph('早点休息', table_cell_style)],
]
day1_table = Table(day1_data, colWidths=[2.5*cm, 4*cm, 8.5*cm])
day1_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#DC3545')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (0, -1), 'CENTER'),
    ('ALIGN', (1, 0), (1, -1), 'LEFT'),
    ('ALIGN', (2, 0), (2, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (-1, 0), chinese_font),
    ('FONTSIZE', (0, 0), (-1, 0), 10),
    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
    ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#FFF3F3')),
    ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
]))
story.append(day1_table)
story.append(Spacer(1, 0.5*cm))

# Day 2
story.append(Paragraph('第2天 | 5月2日（周五）| 富士山一日游', heading_style))
story.append(Paragraph('飞猪参团（强烈推荐），提前预订费用约500-800元/人', normal_style))
story.append(Spacer(1, 0.3*cm))

day2_data = [
    [Paragraph('<b>时间</b>', table_header_style), 
     Paragraph('<b>景点</b>', table_header_style), 
     Paragraph('<b>活动</b>', table_header_style)],
    [Paragraph('07:30', table_cell_style), 
     Paragraph('新宿集合', table_cell_style), 
     Paragraph('导游确认名单，乘车出发', table_cell_style)],
    [Paragraph('09:00', table_cell_style), 
     Paragraph('河口湖', table_cell_style), 
     Paragraph('远眺富士山，拍照打卡（约40分钟）', table_cell_style)],
    [Paragraph('10:30', table_cell_style), 
     Paragraph('富士山五合目', table_cell_style), 
     Paragraph('海拔2305米，近距离感受富士山（约60分钟）', table_cell_style)],
    [Paragraph('12:00', table_cell_style), 
     Paragraph('忍野八海', table_cell_style), 
     Paragraph('日本名水百选，传统村落+富士山背景', table_cell_style)],
    [Paragraph('13:00', table_cell_style), 
     Paragraph('午餐', table_cell_style), 
     Paragraph('团餐或自理（富士山特色面食）', table_cell_style)],
    [Paragraph('14:30', table_cell_style), 
     Paragraph('御殿场Outlet', table_cell_style), 
     Paragraph('购物时间', table_cell_style)],
    [Paragraph('18:30', table_cell_style), 
     Paragraph('新宿解散', table_cell_style), 
     Paragraph('自由活动', table_cell_style)],
]
day2_table = Table(day2_data, colWidths=[2.5*cm, 4*cm, 8.5*cm])
day2_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#28A745')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (0, -1), 'CENTER'),
    ('ALIGN', (1, 0), (1, -1), 'LEFT'),
    ('ALIGN', (2, 0), (2, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (-1, 0), chinese_font),
    ('FONTSIZE', (0, 0), (-1, 0), 10),
    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
    ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#F0FFF0')),
    ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
]))
story.append(day2_table)
story.append(Spacer(1, 0.5*cm))

# Day 3
story.append(Paragraph('第3天 | 5月3日（周六）| 明治神宫+浅草寺', heading_style))
story.append(Spacer(1, 0.3*cm))

day3_data = [
    [Paragraph('<b>时间</b>', table_header_style), 
     Paragraph('<b>景点</b>', table_header_style), 
     Paragraph('<b>活动</b>', table_header_style)],
    [Paragraph('08:00', table_cell_style), 
     Paragraph('<b>明治神宫</b>', table_cell_style), 
     Paragraph('<b>必去！</b>参拜、森林步道', table_cell_style)],
    [Paragraph('10:30', table_cell_style), 
     Paragraph('原宿逛街', table_cell_style), 
     Paragraph('竹下通、潮牌店', table_cell_style)],
    [Paragraph('12:00', table_cell_style), 
     Paragraph('午餐', table_cell_style), 
     Paragraph('原宿特色餐厅', table_cell_style)],
    [Paragraph('14:00', table_cell_style), 
     Paragraph('<b>浅草寺</b>', table_cell_style), 
     Paragraph('<b>必去！</b>雷门、仲见世通', table_cell_style)],
    [Paragraph('16:00', table_cell_style), 
     Paragraph('晴空塔（可选）', table_cell_style), 
     Paragraph('登塔观景', table_cell_style)],
    [Paragraph('18:00', table_cell_style), 
     Paragraph('晚餐', table_cell_style), 
     Paragraph('浅草天妇罗/荞麦面', table_cell_style)],
    [Paragraph('20:00', table_cell_style), 
     Paragraph('返回新宿', table_cell_style), 
     Paragraph('药妆店补货', table_cell_style)],
]
day3_table = Table(day3_data, colWidths=[2.5*cm, 4*cm, 8.5*cm])
day3_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#FFC107')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
    ('ALIGN', (0, 0), (0, -1), 'CENTER'),
    ('ALIGN', (1, 0), (1, -1), 'LEFT'),
    ('ALIGN', (2, 0), (2, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (-1, 0), chinese_font),
    ('FONTSIZE', (0, 0), (-1, 0), 10),
    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
    ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#FFFBF0')),
    ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
]))
story.append(day3_table)
story.append(Spacer(1, 0.5*cm))

# New page for Day 4 and 5
story.append(PageBreak())

# Day 4
story.append(Paragraph('第4天 | 5月4日（周日）| 京都一日游', heading_style))
story.append(Paragraph('时间紧张，早起出发！新干线单程约2.5小时，往返5小时', normal_style))
story.append(Spacer(1, 0.3*cm))

day4_data = [
    [Paragraph('<b>时间</b>', table_header_style), 
     Paragraph('<b>安排</b>', table_header_style), 
     Paragraph('<b>详情</b>', table_header_style)],
    [Paragraph('06:00', table_cell_style), 
     Paragraph('起床+早餐', table_cell_style), 
     Paragraph('酒店早餐或便利店', table_cell_style)],
    [Paragraph('06:30', table_cell_style), 
     Paragraph('前往东京站', table_cell_style), 
     Paragraph('新宿→东京站（JR山手线，约15分钟）', table_cell_style)],
    [Paragraph('07:00', table_cell_style), 
     Paragraph('购买新干线票', table_cell_style), 
     Paragraph('指定席14200日元（推荐）', table_cell_style)],
    [Paragraph('07:30', table_cell_style), 
     Paragraph('新干线出发', table_cell_style), 
     Paragraph('希望号/光号前往京都', table_cell_style)],
    [Paragraph('10:00', table_cell_style), 
     Paragraph('抵达京都站', table_cell_style), 
     Paragraph('约2.5小时车程', table_cell_style)],
    [Paragraph('10:30', table_cell_style), 
     Paragraph('清水寺', table_cell_style), 
     Paragraph('京都站→清水寺（巴士206路，约20分钟）', table_cell_style)],
    [Paragraph('12:30', table_cell_style), 
     Paragraph('午餐', table_cell_style), 
     Paragraph('清水寺周边（汤豆腐、抹茶甜品）', table_cell_style)],
    [Paragraph('13:30', table_cell_style), 
     Paragraph('二年坂三年坂', table_cell_style), 
     Paragraph('传统街道拍照，约1小时', table_cell_style)],
    [Paragraph('15:00', table_cell_style), 
     Paragraph('伏见稻荷大社', table_cell_style), 
     Paragraph('千本鸟居打卡（约1.5小时）', table_cell_style)],
    [Paragraph('17:00', table_cell_style), 
     Paragraph('返回京都站', table_cell_style), 
     Paragraph('准备返程', table_cell_style)],
    [Paragraph('17:30', table_cell_style), 
     Paragraph('新干线返程', table_cell_style), 
     Paragraph('京都→东京', table_cell_style)],
    [Paragraph('20:00', table_cell_style), 
     Paragraph('抵达新宿', table_cell_style), 
     Paragraph('晚餐+休息', table_cell_style)],
]
day4_table = Table(day4_data, colWidths=[2.5*cm, 4*cm, 8.5*cm])
day4_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#6F42C1')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (0, -1), 'CENTER'),
    ('ALIGN', (1, 0), (1, -1), 'LEFT'),
    ('ALIGN', (2, 0), (2, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (-1, 0), chinese_font),
    ('FONTSIZE', (0, 0), (-1, 0), 10),
    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
    ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#F8F0FF')),
    ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
]))
story.append(day4_table)
story.append(Spacer(1, 0.5*cm))

# Day 5
story.append(Paragraph('第5天 | 5月5日（周一）| 返程香港', heading_style))
story.append(Spacer(1, 0.3*cm))

day5_data = [
    [Paragraph('<b>时间</b>', table_header_style), 
     Paragraph('<b>安排</b>', table_header_style), 
     Paragraph('<b>详情</b>', table_header_style)],
    [Paragraph('08:00', table_cell_style), 
     Paragraph('起床+早餐', table_cell_style), 
     Paragraph('酒店早餐', table_cell_style)],
    [Paragraph('09:00', table_cell_style), 
     Paragraph('最后购物', table_cell_style), 
     Paragraph('新宿药妆店补货（松本清、大国药妆）', table_cell_style)],
    [Paragraph('11:00', table_cell_style), 
     Paragraph('酒店退房', table_cell_style), 
     Paragraph('寄存行李或随身携带', table_cell_style)],
    [Paragraph('11:30', table_cell_style), 
     Paragraph('前往机场', table_cell_style), 
     Paragraph('新宿→成田机场（成田特快N\'EX，约60分钟）', table_cell_style)],
    [Paragraph('13:00', table_cell_style), 
     Paragraph('抵达机场', table_cell_style), 
     Paragraph('办理值机、出境手续', table_cell_style)],
    [Paragraph('14:00', table_cell_style), 
     Paragraph('机场购物', table_cell_style), 
     Paragraph('免税店最后采购（白色恋人、薯条三兄弟）', table_cell_style)],
    [Paragraph('14:50', table_cell_style), 
     Paragraph('登机', table_cell_style), 
     Paragraph('返程香港', table_cell_style)],
    [Paragraph('18:45', table_cell_style), 
     Paragraph('抵达香港', table_cell_style), 
     Paragraph('行程结束！', table_cell_style)],
]
day5_table = Table(day5_data, colWidths=[2.5*cm, 4*cm, 8.5*cm])
day5_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#17A2B8')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (0, -1), 'CENTER'),
    ('ALIGN', (1, 0), (1, -1), 'LEFT'),
    ('ALIGN', (2, 0), (2, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (-1, 0), chinese_font),
    ('FONTSIZE', (0, 0), (-1, 0), 10),
    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
    ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#F0F9FF')),
    ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
]))
story.append(day5_table)
story.append(Spacer(1, 0.5*cm))

# Budget
story.append(Paragraph('预算明细（每人）', heading_style))
budget_data = [
    [Paragraph('<b>项目</b>', table_header_style), 
     Paragraph('<b>金额</b>', table_header_style), 
     Paragraph('<b>说明</b>', table_header_style)],
    [Paragraph('机票往返', table_cell_style), 
     Paragraph('¥4,000-6,000', table_cell_style), 
     Paragraph('五一期间价格', table_cell_style)],
    [Paragraph('酒店4晚', table_cell_style), 
     Paragraph('¥4,000-6,000', table_cell_style), 
     Paragraph('¥1000/晚×4晚', table_cell_style)],
    [Paragraph('富士山一日游', table_cell_style), 
     Paragraph('¥500-800', table_cell_style), 
     Paragraph('飞猪参团费用', table_cell_style)],
    [Paragraph('新干线往返', table_cell_style), 
     Paragraph('¥1,400', table_cell_style), 
     Paragraph('东京-京都指定席', table_cell_style)],
    [Paragraph('市内交通', table_cell_style), 
     Paragraph('¥600-800', table_cell_style), 
     Paragraph('地铁、机场交通', table_cell_style)],
    [Paragraph('餐饮', table_cell_style), 
     Paragraph('¥2,500-3,500', table_cell_style), 
     Paragraph('¥500-700/天', table_cell_style)],
    [Paragraph('门票', table_cell_style), 
     Paragraph('¥300-500', table_cell_style), 
     Paragraph('涩谷SKY、晴空塔等', table_cell_style)],
    [Paragraph('购物', table_cell_style), 
     Paragraph('视个人', table_cell_style), 
     Paragraph('药妆、伴手礼等', table_cell_style)],
    [Paragraph('<b>合计</b>', table_cell_style), 
     Paragraph('<b>¥13,300-19,100</b>', table_cell_style), 
     Paragraph('<b>不含购物</b>', table_cell_style)],
]
budget_table = Table(budget_data, colWidths=[4*cm, 3*cm, 8*cm])
budget_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#343A40')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (0, -1), 'LEFT'),
    ('ALIGN', (1, 0), (1, -1), 'RIGHT'),
    ('ALIGN', (2, 0), (2, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (-1, 0), chinese_font),
    ('FONTSIZE', (0, 0), (-1, 0), 10),
    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
    ('BACKGROUND', (0, 1), (-1, -2), colors.HexColor('#F8F9FA')),
    ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor('#FFE5E5')),
    ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
]))
story.append(budget_table)
story.append(Spacer(1, 0.5*cm))

# Hotel recommendations
story.append(Paragraph('酒店推荐（新宿区域）', heading_style))
hotel_data = [
    [Paragraph('<b>酒店名称</b>', table_header_style), 
     Paragraph('<b>参考价格</b>', table_header_style), 
     Paragraph('<b>特点</b>', table_header_style)],
    [Paragraph('新宿王子大酒店', table_cell_style), 
     Paragraph('¥900-1100/晚', table_cell_style), 
     Paragraph('位置极佳，新宿站步行5分钟', table_cell_style)],
    [Paragraph('新宿格拉斯丽酒店', table_cell_style), 
     Paragraph('¥1200-1500/晚', table_cell_style), 
     Paragraph('Godzilla主题，网红酒店', table_cell_style)],
    [Paragraph('新宿东急Stay', table_cell_style), 
     Paragraph('¥800-1000/晚', table_cell_style), 
     Paragraph('性价比高，房间带小厨房', table_cell_style)],
    [Paragraph('京王广场酒店', table_cell_style), 
     Paragraph('¥1000-1300/晚', table_cell_style), 
     Paragraph('新宿西口，购物方便', table_cell_style)],
]
hotel_table = Table(hotel_data, colWidths=[5*cm, 3.5*cm, 6.5*cm])
hotel_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#20C997')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (0, -1), 'LEFT'),
    ('ALIGN', (1, 0), (1, -1), 'CENTER'),
    ('ALIGN', (2, 0), (2, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (-1, 0), chinese_font),
    ('FONTSIZE', (0, 0), (-1, 0), 10),
    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
    ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#F0FFF4')),
    ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
]))
story.append(hotel_table)
story.append(Spacer(1, 0.5*cm))

# Essential Apps
story.append(Paragraph('必备APP', heading_style))
apps_text = '''
• <b>Google Maps</b> - 导航（最准确）<br/>
• <b>乘换案内</b> - 日本地铁/电车换乘查询<br/>
• <b>Google翻译</b> - 拍照翻译、对话翻译<br/>
• <b>极简汇率</b> - 实时汇率换算<br/>
• <b>Tabelog</b> - 日本大众点评（找餐厅）<br/>
'''
story.append(Paragraph(apps_text, normal_style))
story.append(Spacer(1, 0.3*cm))

# Reminders
story.append(Paragraph('重要提醒', heading_style))
reminders_text = '''
<font color="#FF5722"><b>1. 涩谷SKY务必提前2周预约！</b></font><br/>
2. 准备5-10万日元现金，部分小店不接受刷卡<br/>
3. 轻便运动鞋（每天步行2万步+）<br/>
4. 折叠伞（日本天气多变）<br/>
5. 薄外套（5月初早晚温差大）<br/>
'''
story.append(Paragraph(reminders_text, normal_style))

# Footer
story.append(Spacer(1, 1*cm))
story.append(Paragraph('<font size="8" color="#999999">祝您日本之行愉快！ | 文档生成时间：2026-03-12</font>', 
                       ParagraphStyle('footer', parent=styles['Normal'], alignment=1)))

# Build PDF
doc.build(story)
print(f'PDF generated successfully: {output_path}')
print(f'Font used: {chinese_font}')
