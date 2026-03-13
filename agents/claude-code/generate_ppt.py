#!/usr/bin/env python3
"""
生成示例 PPT 演示文稿
使用 python-pptx 库
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN

def create_sample_pptx(output_path="sample_presentation.pptx"):
    # 创建演示文稿
    prs = Presentation()
    
    # 幻灯片 1: 标题页
    slide_layout = prs.slide_layouts[0]  # 标题幻灯片布局
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "欢迎使用 AI 助手"
    subtitle.text = "由千机阁和 AI 助手联合呈现\n2026 年 3 月"
    
    # 幻灯片 2: 内容页
    slide_layout = prs.slide_layouts[1]  # 标题和内容布局
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    content = slide.placeholders[1]
    title.text = "我们的能力"
    tf = content.text_frame
    tf.text = "AI 助手服务范围"
    
    p = tf.add_paragraph()
    p.text = "📊 数据分析与报告"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "📝 文档处理与生成"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "🔍 信息检索与研究"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "🤖 自动化任务执行"
    p.level = 1
    
    # 幻灯片 3: 结束页
    slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "谢谢观看"
    subtitle.text = "有任何任务请随时吩咐！"
    
    # 保存
    prs.save(output_path)
    print(f"✅ PPT 已生成：{output_path}")
    return output_path

if __name__ == "__main__":
    create_sample_pptx()
