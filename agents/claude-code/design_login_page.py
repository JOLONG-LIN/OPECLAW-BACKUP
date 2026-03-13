#!/usr/bin/env python3
"""
登录页面 UI 设计 - PPT 生成器
基于 MasterGo 设计规范
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor

# 定义 MasterGo 设计规范的配色
MAIN_BLUE = RGBColor(37, 99, 235)      # #2563EB
GREY3 = RGBColor(107, 114, 128)        # #6B7280
LINE = RGBColor(209, 213, 219)         # #D1D5DB
WHITE = RGBColor(255, 255, 255)        # #FFFFFF
LIGHT_BG = RGBColor(243, 244, 246)     # #F3F4F6

def create_login_design_ppt(output_path="login_page_design.pptx"):
    prs = Presentation()
    blank = prs.slide_layouts[6]  # 空白布局
    
    # ========== 幻灯片 1: 封面 ==========
    slide = prs.slides.add_slide(blank)
    
    # 背景
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.33), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = LIGHT_BG
    bg.line.fill.background()
    
    # 标题
    title = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(11.33), Inches(1))
    tf = title.text_frame
    tf.text = "登录页面 UI 设计"
    p = tf.paragraphs[0]
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = MAIN_BLUE
    p.alignment = PP_ALIGN.CENTER
    
    # 副标题
    sub = slide.shapes.add_textbox(Inches(1), Inches(3.5), Inches(11.33), Inches(0.5))
    tf = sub.text_frame
    tf.text = "基于 MasterGo 设计规范"
    p = tf.paragraphs[0]
    p.font.size = Pt(18)
    p.font.color.rgb = GREY3
    p.alignment = PP_ALIGN.CENTER
    
    # ========== 幻灯片 2: 设计规范 ==========
    slide = prs.slides.add_slide(blank)
    
    title = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.33), Inches(0.8))
    tf = title.text_frame
    tf.text = "📐 设计规范"
    p = tf.paragraphs[0]
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = MAIN_BLUE
    
    # 色彩系统
    colors_title = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(6), Inches(0.5))
    tf = colors_title.text_frame
    tf.text = "🎨 色彩系统"
    p = tf.paragraphs[0]
    p.font.size = Pt(18)
    p.font.bold = True
    
    colors = [
        ('主蓝色', MAIN_BLUE, '#2563EB'),
        ('灰色', GREY3, '#6B7280'),
        ('线条色', LINE, '#D1D5DB'),
        ('白色', WHITE, '#FFFFFF'),
        ('浅灰背景', LIGHT_BG, '#F3F4F6'),
    ]
    
    y = 1.8
    for name, color, hex_code in colors:
        box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(y), Inches(1.5), Inches(0.8))
        box.fill.solid()
        box.fill.fore_color.rgb = color
        box.line.color.rgb = LINE
        
        txt = slide.shapes.add_textbox(Inches(2.2), Inches(y), Inches(4), Inches(0.8))
        tf = txt.text_frame
        tf.text = f"{name}\n{hex_code}"
        p = tf.paragraphs[0]
        p.font.size = Pt(12)
        p.font.color.rgb = GREY3
        y += 1
    
    # 文字系统
    font_title = slide.shapes.add_textbox(Inches(7), Inches(1.2), Inches(6), Inches(0.5))
    tf = font_title.text_frame
    tf.text = "📝 文字系统"
    p = tf.paragraphs[0]
    p.font.size = Pt(18)
    p.font.bold = True
    
    fonts = [('Heading', 24), ('Medium', 18), ('Regular', 16), ('Default', 14)]
    y = 1.8
    for name, size in fonts:
        txt = slide.shapes.add_textbox(Inches(7), Inches(y), Inches(6), Inches(0.7))
        tf = txt.text_frame
        tf.text = f"{name} - {size}pt"
        p = tf.paragraphs[0]
        p.font.size = Pt(size)
        p.font.color.rgb = GREY3
        y += 0.9
    
    # ========== 幻灯片 3: 登录页面预览 ==========
    slide = prs.slides.add_slide(blank)
    
    title = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.33), Inches(0.8))
    tf = title.text_frame
    tf.text = "📱 登录页面设计"
    p = tf.paragraphs[0]
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = MAIN_BLUE
    
    # 手机外框
    px, py, pw, ph = Inches(4), Inches(1.2), Inches(3.5), Inches(5.5)
    phone = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, px, py, pw, ph)
    phone.fill.solid()
    phone.fill.fore_color.rgb = WHITE
    phone.line.color.rgb = LINE
    phone.line.width = Pt(2)
    
    # 屏幕内边距
    sx, sy, sw, sh = px + Inches(0.15), py + Inches(0.15), pw - Inches(0.3), ph - Inches(0.3)
    
    # Logo
    logo = slide.shapes.add_shape(MSO_SHAPE.OVAL, sx + sw/2 - Inches(0.4), sy + Inches(0.5), Inches(0.8), Inches(0.8))
    logo.fill.solid()
    logo.fill.fore_color.rgb = MAIN_BLUE
    logo.line.fill.background()
    
    # 欢迎文字
    welcome = slide.shapes.add_textbox(sx, sy + Inches(1.4), sw, Inches(0.5))
    tf = welcome.text_frame
    tf.text = "欢迎登录"
    p = tf.paragraphs[0]
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = MAIN_BLUE
    p.alignment = PP_ALIGN.CENTER
    
    # 用户名输入框
    iy = sy + Inches(2.2)
    user_box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, sx + Inches(0.2), iy, sw - Inches(0.4), Inches(0.5))
    user_box.fill.solid()
    user_box.fill.fore_color.rgb = LIGHT_BG
    user_box.line.color.rgb = LINE
    user_txt = slide.shapes.add_textbox(sx + Inches(0.3), iy, sw - Inches(0.5), Inches(0.5))
    tf = user_txt.text_frame
    tf.text = "用户名/邮箱"
    p = tf.paragraphs[0]
    p.font.size = Pt(12)
    p.font.color.rgb = GREY3
    
    # 密码输入框
    py2 = iy + Inches(0.6)
    pwd_box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, sx + Inches(0.2), py2, sw - Inches(0.4), Inches(0.5))
    pwd_box.fill.solid()
    pwd_box.fill.fore_color.rgb = LIGHT_BG
    pwd_box.line.color.rgb = LINE
    pwd_txt = slide.shapes.add_textbox(sx + Inches(0.3), py2, sw - Inches(0.5), Inches(0.5))
    tf = pwd_txt.text_frame
    tf.text = "🔒 密码"
    p = tf.paragraphs[0]
    p.font.size = Pt(12)
    p.font.color.rgb = GREY3
    
    # 登录按钮
    by = py2 + Inches(0.7)
    btn = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, sx + Inches(0.2), by, sw - Inches(0.4), Inches(0.5))
    btn.fill.solid()
    btn.fill.fore_color.rgb = MAIN_BLUE
    btn.line.fill.background()
    btn_txt = slide.shapes.add_textbox(sx + Inches(0.2), by, sw - Inches(0.4), Inches(0.5))
    tf = btn_txt.text_frame
    tf.text = "登 录"
    p = tf.paragraphs[0]
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    
    # 忘记密码
    fy = by + Inches(0.6)
    forgot = slide.shapes.add_textbox(sx, fy, sw, Inches(0.3))
    tf = forgot.text_frame
    tf.text = "忘记密码？"
    p = tf.paragraphs[0]
    p.font.size = Pt(11)
    p.font.color.rgb = GREY3
    p.alignment = PP_ALIGN.CENTER
    
    # 注册链接
    ry = fy + Inches(0.3)
    register = slide.shapes.add_textbox(sx, ry, sw, Inches(0.3))
    tf = register.text_frame
    tf.text = "还没有账号？立即注册"
    p = tf.paragraphs[0]
    p.font.size = Pt(11)
    p.font.color.rgb = MAIN_BLUE
    p.alignment = PP_ALIGN.CENTER
    
    # 设计说明
    desc = slide.shapes.add_textbox(Inches(8), Inches(2), Inches(5), Inches(4))
    tf = desc.text_frame
    tf.text = """设计要点：

✅ 极简白色背景
✅ 蓝色主色调品牌感
✅ 圆角输入框友好
✅ 清晰的视觉层次
✅ 明确的操作引导
✅ 响应式布局

尺寸：375x667pt (移动端)"""
    p = tf.paragraphs[0]
    p.font.size = Pt(12)
    p.font.color.rgb = GREY3
    
    # ========== 幻灯片 4: 组件规格 ==========
    slide = prs.slides.add_slide(blank)
    
    title = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.33), Inches(0.8))
    tf = title.text_frame
    tf.text = "🧩 组件规格"
    p = tf.paragraphs[0]
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = MAIN_BLUE
    
    specs = """
【输入框规格】
├─ 高度：44pt
├─ 圆角：8pt
├─ 背景：#F3F4F6
├─ 边框：1pt #D1D5DB
├─ 文字：14pt #6B7280
└─ 内边距：左右 16pt

【按钮规格】
├─ 高度：44pt
├─ 圆角：8pt
├─ 背景：#2563EB (主蓝)
├─ 文字：14pt 加粗 白色
└─ 悬停：#1D4ED8 (深蓝)

【间距规范】
├─ 元素间距：16pt
├─ 组间距：24pt
├─ 页边距：16pt
└─ 安全区：顶部 44pt

【交互状态】
🔵 默认 - 输入框浅灰背景
🟢 聚焦 - 蓝色边框
✅ 成功 - 绿色按钮
❌ 错误 - 红色边框"""
    
    spec_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(12.33), Inches(5.5))
    tf = spec_box.text_frame
    tf.text = specs
    for p in tf.paragraphs:
        p.font.size = Pt(13)
        p.font.color.rgb = GREY3
    
    prs.save(output_path)
    print(f"✅ 登录页面设计 PPT 已生成：{output_path}")
    return output_path

if __name__ == "__main__":
    create_login_design_ppt()
