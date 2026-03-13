from fpdf import FPDF
import os

class PDF(FPDF):
    def header(self):
        # Title
        self.set_font('helvetica', 'B', 16)
        self.set_text_color(220, 53, 69)
        self.cell(0, 10, 'Ri Ben 5 Tian 4 Wan Xing Cheng Gong Lue', new_x="LMARGIN", new_y="NEXT", align='C')
        self.set_font('helvetica', '', 10)
        self.set_text_color(100, 100, 100)
        self.cell(0, 5, '2026 Nian 5 Yue 1 Ri - 5 Yue 5 Ri | Wu Yi Huang Jin Zhou', new_x="LMARGIN", new_y="NEXT", align='C')
        self.ln(5)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('helvetica', 'I', 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f'Di {self.page_no()} Ye', align='C')

    def chapter_title(self, title):
        self.set_font('helvetica', 'B', 14)
        self.set_text_color(220, 53, 69)
        self.cell(0, 10, title, new_x="LMARGIN", new_y="NEXT")
        self.ln(2)

    def section_title(self, title):
        self.set_font('helvetica', 'B', 12)
        self.set_text_color(0, 123, 255)
        self.cell(0, 8, title, new_x="LMARGIN", new_y="NEXT")
        self.ln(1)

    def body_text(self, text):
        self.set_font('helvetica', '', 10)
        self.set_text_color(0, 0, 0)
        self.multi_cell(0, 5, text)
        self.ln(2)

# Create PDF
pdf = PDF()
pdf.set_auto_page_break(auto=True, margin=15)
pdf.add_page()

# Flight Info
pdf.section_title('Hang Ban Xin Xi (Yi Que Ren)')
pdf.set_font('helvetica', '', 9)
pdf.set_fill_color(232, 245, 233)
pdf.cell(60, 6, 'HX608 - 5 Yue 1 Ri', border=1, align='C', fill=True)
pdf.cell(60, 6, '09:10 Xiang Gang -> 14:55 Cheng Tian', border=1, align='C', fill=True)
pdf.ln()
pdf.set_fill_color(255, 243, 224)
pdf.cell(60, 6, 'HX605 - 5 Yue 5 Ri', border=1, align='C', fill=True)
pdf.cell(60, 6, '14:50 Cheng Tian -> 18:45 Xiang Gang', border=1, align='C', fill=True)
pdf.ln(10)

# Day 1
pdf.chapter_title('Di 1 Tian | 5 Yue 1 Ri (Zhou Si) | Di Da Cheng Tian + Se Gu SKY')
pdf.set_text_color(255, 87, 34)
pdf.set_font('helvetica', 'B', 10)
pdf.cell(0, 6, 'Zhong Yao Ti Xing: Se Gu SKY Bi Xu Ti Qian 2 Zhou Yu Yue!', new_x="LMARGIN", new_y="NEXT")
pdf.set_text_color(0, 0, 0)
pdf.ln(2)

day1_data = [
    ['Shi Jian', 'Huo Dong', 'Xiang Qing'],
    ['14:55', 'Di Da Cheng Tian', 'Ru Jing (30-45 Fen Zhong)'],
    ['16:00', 'Gou Mai Suica Ka', 'Ya Jin 500 + Chong Zhi 2000 Ri Yuan'],
    ['16:30', 'Qian Wang Xin Su', 'Cheng Tian Te Kuai NEX (80 Fen Zhong, 3070 Ri Yuan)'],
    ['18:00', 'Jiu Dian Ru Zhu', 'Xin Su Qu Yu Jiu Dian'],
    ['19:00', 'Wan Can', 'Yi Lan La Mian Huo Yi Feng Tang'],
    ['20:30', 'SE GU SKY', 'Bi Qu! Ye Jing Chao Mei (1800 Ri Yuan)'],
    ['22:00', 'Fan Hui Jiu Dian', 'Zao Dian Xiu Xi'],
]
pdf.set_font('helvetica', 'B', 9)
pdf.set_fill_color(230, 230, 230)
pdf.cell(30, 6, 'Shi Jian', border=1, align='C', fill=True)
pdf.cell(45, 6, 'Huo Dong', border=1, align='C', fill=True)
pdf.cell(115, 6, 'Xiang Qing', border=1, align='C', fill=True)
pdf.ln()
for row in day1_data[1:]:
    pdf.set_font('helvetica', '', 9)
    pdf.cell(30, 6, row[0], border=1, align='C')
    pdf.cell(45, 6, row[1], border=1, align='L')
    pdf.cell(115, 6, row[2], border=1, align='L')
    pdf.ln()
pdf.ln(5)

# Day 2
pdf.chapter_title('Di 2 Tian | 5 Yue 2 Ri (Zhou Wu) | Fu Shi Shan Yi Ri You')
pdf.body_text('Ti Qian Zai Fei Zhu Yu Ding Fu Shi Shan Yi Ri You (500-800 Yuan/Ren). Xin Su Ji He.')

day2_data = [
    ['07:30', 'Xin Su', 'Yu Dao You Ji He'],
    ['09:00', 'He Kou Hu', 'Yuan Tiao Fu Shi Shan, Pai Zhao Da Ka'],
    ['10:30', 'Fu Shi Shan Wu He Mu', 'Hai Ba 2305 Mi'],
    ['12:00', 'Ren Ye Ba Hai', 'Ri Ben Ming Shui Bai Xuan, Chuan Tong Cun Luo'],
    ['14:30', 'Yu Dian Chang Outlet', 'Gou Wu Shi Jian'],
    ['18:30', 'Fan Hui Xin Su', 'Zi You Huo Dong'],
]
pdf.set_font('helvetica', 'B', 9)
pdf.set_fill_color(230, 230, 230)
pdf.cell(30, 6, 'Shi Jian', border=1, align='C', fill=True)
pdf.cell(45, 6, 'Jing Dian', border=1, align='C', fill=True)
pdf.cell(115, 6, 'Huo Dong', border=1, align='C', fill=True)
pdf.ln()
for row in day2_data:
    pdf.set_font('helvetica', '', 9)
    pdf.cell(30, 6, row[0], border=1, align='C')
    pdf.cell(45, 6, row[1], border=1, align='L')
    pdf.cell(115, 6, row[2], border=1, align='L')
    pdf.ln()
pdf.ln(5)

# Day 3
pdf.chapter_title('Di 3 Tian | 5 Yue 3 Ri (Zhou Liu) | Ming Zhi Shen Gong + Qian Cao Si')
day3_data = [
    ['08:00', 'MING ZHI SHEN GONG', 'Bi Qu! Shen Bai, Sen Lin Bu Dao'],
    ['10:30', 'Yuan Su', 'Zhu Xia Tong, Chao Pai Dian'],
    ['12:00', 'Wu Can', 'Yuan Su Te Se Can Ting'],
    ['14:00', 'QIAN CAO SI', 'Bi Qu! Lei Men, Zhong Jian Shi Tong'],
    ['16:00', 'Qing Kong Ta', 'Ke Xuan - Deng Ta Guan Jing'],
    ['18:00', 'Wan Can', 'Qian Cao Tian Fu Luo/Hu Mai Mian'],
    ['20:00', 'Xin Su', 'Yao Zhuang Dian Bu Huo'],
]
pdf.set_font('helvetica', 'B', 9)
pdf.set_fill_color(230, 230, 230)
pdf.cell(30, 6, 'Shi Jian', border=1, align='C', fill=True)
pdf.cell(45, 6, 'Jing Dian', border=1, align='C', fill=True)
pdf.cell(115, 6, 'Huo Dong', border=1, align='C', fill=True)
pdf.ln()
for row in day3_data:
    pdf.set_font('helvetica', '', 9)
    pdf.cell(30, 6, row[0], border=1, align='C')
    pdf.cell(45, 6, row[1], border=1, align='L')
    pdf.cell(115, 6, row[2], border=1, align='L')
    pdf.ln()
pdf.ln(5)

# Day 4
pdf.add_page()
pdf.chapter_title('Di 4 Tian | 5 Yue 4 Ri (Zhou Ri) | Jing Du Yi Ri You')
pdf.body_text('Zao Qi Chu Fa! Dong Jing-Jing Du Dang Ri Wang Fan. Xin Gan Xian Dan Cheng Yue 2.5 Xiao Shi.')

day4_data = [
    ['06:00', 'Qi Chuang', 'Bian Li Dian Zao Can'],
    ['07:00', 'Dong Jing Zhan', 'Gou Mai Xin Gan Xian Piao (Zhi Ding Xi 14200 Ri Yuan)'],
    ['07:30', 'Chu Fa', 'Xi Wang Hao -> Jing Du (2.5 Xiao Shi)'],
    ['10:30', 'Qing Shui Si', 'Jing Du Zhan -> Ba Shi 206 Lu'],
    ['12:30', 'Wu Can', 'Dou Fu Liao Li, Mo Cha Tian Pin'],
    ['13:30', 'Er Nian Ban/San Nian Ban', 'Chuan Tong Jie Dao, Pai Zhao'],
    ['15:00', 'Fu Jian Dao He Da She', 'Qian Ben Niao Ju Da Ka'],
    ['17:30', 'Fan Hui Dong Jing', 'Xin Gan Xian Fan Cheng'],
    ['20:00', 'Xin Su', 'Wan Can + Xiu Xi'],
]
pdf.set_font('helvetica', 'B', 9)
pdf.set_fill_color(230, 230, 230)
pdf.cell(30, 6, 'Shi Jian', border=1, align='C', fill=True)
pdf.cell(45, 6, 'Di Dian', border=1, align='C', fill=True)
pdf.cell(115, 6, 'Huo Dong', border=1, align='C', fill=True)
pdf.ln()
for row in day4_data:
    pdf.set_font('helvetica', '', 9)
    pdf.cell(30, 6, row[0], border=1, align='C')
    pdf.cell(45, 6, row[1], border=1, align='L')
    pdf.cell(115, 6, row[2], border=1, align='L')
    pdf.ln()
pdf.ln(5)

# Day 5
pdf.chapter_title('Di 5 Tian | 5 Yue 5 Ri (Zhou Yi) | Fan Hui Xiang Gang')
day5_data = [
    ['08:00', 'Qi Chuang', 'Jiu Dian Zao Can'],
    ['09:00', 'Zui Hou Gou Wu', 'Xin Su Yao Zhuang Dian Bu Huo'],
    ['11:00', 'Tui Fang', 'Jiu Dian Tui Fang'],
    ['11:30', 'Qian Wang Cheng Tian', 'Cheng Tian Te Kuai NEX (60 Fen Zhong)'],
    ['13:00', 'Di Da Ji Chang', 'Ban Li Zhi Ji, Chu Jing'],
    ['14:00', 'Ji Chang Gou Wu', 'Mian Shui Dian (Bai Se Lian Ren, Shu Tiao San Xiong Di)'],
    ['14:50', 'Qi Fei', 'Hang Ban HX605 Fan Hui Xiang Gang'],
    ['18:45', 'Di Da Xiang Gang', 'Xing Cheng Wan Jie!'],
]
pdf.set_font('helvetica', 'B', 9)
pdf.set_fill_color(230, 230, 230)
pdf.cell(30, 6, 'Shi Jian', border=1, align='C', fill=True)
pdf.cell(45, 6, 'Di Dian', border=1, align='C', fill=True)
pdf.cell(115, 6, 'Huo Dong', border=1, align='C', fill=True)
pdf.ln()
for row in day5_data:
    pdf.set_font('helvetica', '', 9)
    pdf.cell(30, 6, row[0], border=1, align='C')
    pdf.cell(45, 6, row[1], border=1, align='L')
    pdf.cell(115, 6, row[2], border=1, align='L')
    pdf.ln()
pdf.ln(10)

# Budget
pdf.chapter_title('Yu Suan Ming Xi (Mei Ren)')
budget_data = [
    ['Xiang Mu', 'Ren Min Bi', 'Shuo Ming'],
    ['Wang Fan Ji Piao', '4,000-6,000', 'Huang Jin Zhou Jia Ge'],
    ['Jiu Dian (4 Wan)', '4,000-6,000', '1,000 Yuan/Wan x 4'],
    ['Fu Shi Shan Yi Ri You', '500-800', 'Fei Zhu Can Tuan'],
    ['Xin Gan Xian', '1,400', 'Dong Jing-Jing Du Zhi Ding Xi'],
    ['Shi Nei Jiao Tong', '600-800', 'Di Tie, Ji Chang Jiao Tong'],
    ['Can Yin', '2,500-3,500', '500-700 Yuan/Tian'],
    ['Jing Dian Men Piao', '300-500', 'Se Gu SKY, Qing Kong Ta'],
    ['Gou Wu', 'Shi Ge Ren', 'Yao Zhuang, Ban Shou Li'],
    ['He Ji', '13,300-19,100', 'Bu Han Gou Wu'],
]
pdf.set_font('helvetica', 'B', 9)
pdf.set_fill_color(230, 230, 230)
pdf.cell(60, 6, 'Xiang Mu', border=1, align='C', fill=True)
pdf.cell(40, 6, 'Ren Min Bi', border=1, align='C', fill=True)
pdf.cell(90, 6, 'Shuo Ming', border=1, align='C', fill=True)
pdf.ln()
for i, row in enumerate(budget_data[1:], 1):
    is_total = (i == len(budget_data) - 1)
    pdf.set_font('helvetica', 'B' if is_total else '', 9)
    pdf.cell(60, 6, row[0], border=1, align='L')
    pdf.cell(40, 6, row[1], border=1, align='R')
    pdf.cell(90, 6, row[2], border=1, align='L')
    pdf.ln()
pdf.ln(10)

# Hotel recommendations
pdf.chapter_title('Jiu Dian Tui Jian (Xin Su Qu Yu)')
hotel_data = [
    ['Jiu Dian Ming Cheng', 'Can Kao Jia Ge', 'Te Dian'],
    ['Xin Su Wang Zi Da Jiu Dian', '900-1,000 Yuan/Wan', 'Ju Li Xin Su Zhan Bu Xing 5 Fen Zhong'],
    ['Xin Su Ge La Si Li Jiu Dian', '1,200-1,500 Yuan/Wan', 'Godzilla Zhu Ti, Wang Hong Jiu Dian'],
    ['Xin Su Dong Ji Stay', '800-1,000 Yuan/Wan', 'Xing Jia Bi Gao, Fang Jian Dai Xiao Chu Fang'],
    ['Jing Wang Guang Chang Jiu Dian', '1,000-1,300 Yuan/Wan', 'Xin Su Xi Kou, Gou Wu Fang Bian'],
]
pdf.set_font('helvetica', 'B', 9)
pdf.set_fill_color(230, 230, 230)
pdf.cell(60, 6, 'Jiu Dian Ming Cheng', border=1, align='C', fill=True)
pdf.cell(40, 6, 'Can Kao Jia Ge', border=1, align='C', fill=True)
pdf.cell(90, 6, 'Te Dian', border=1, align='C', fill=True)
pdf.ln()
for row in hotel_data[1:]:
    pdf.set_font('helvetica', '', 9)
    pdf.cell(60, 6, row[0], border=1, align='L')
    pdf.cell(40, 6, row[1], border=1, align='L')
    pdf.cell(90, 6, row[2], border=1, align='L')
    pdf.ln()
pdf.ln(10)

# Essential Apps
pdf.chapter_title('Bi Bei APP')
pdf.set_font('helvetica', '', 10)
apps = [
    'Google Maps - Dao Hang (Zui Zhun Que)',
    'Cheng Huan An Nei - Di Tie/Huo Che Huan Cheng Cha Xun',
    'Google Fan Yi - Pai Zhao Fan Yi, Dui Hua Fan Yi',
    'Ji Jian Hui Lv - Shi Shi Hui Lv Huan Suan',
    'Tabelog - Ri Ben Da Zhong Dian Ping',
]
for app in apps:
    pdf.cell(10, 6, '-', align='L')
    pdf.cell(0, 6, app, new_x="LMARGIN", new_y="NEXT", align='L')
pdf.ln(5)

# Reminders
pdf.chapter_title('Zhong Yao Ti Xing')
pdf.set_text_color(220, 53, 69)
pdf.set_font('helvetica', 'B', 11)
pdf.cell(0, 6, '1. Se Gu SKY Bi Xu Ti Qian 2 Zhou Yu Yue!', new_x="LMARGIN", new_y="NEXT")
pdf.set_text_color(0, 0, 0)
pdf.set_font('helvetica', '', 10)
reminders = [
    '2. Zhun Bei 5-10 Wan Ri Yuan Xian Jin (Bu Fen Xiao Dian Bu Shou Ka)',
    '3. Qing Bian Yun Dong Xie (Mei Tian Bu Xing 2 Wan Bu+)',
    '4. Zhe Die San (Ri Ben Tian Qi Duo Bian)',
    '5. Bo Wai Tao (5 Yue Zao Wan Wen Cha Jiao Da)',
]
for r in reminders:
    pdf.cell(0, 6, r, new_x="LMARGIN", new_y="NEXT")

# Save PDF
output_path = '/Users/jameslin/.openclaw/workspace/claude-code/日本5天行程优化版.pdf'
pdf.output(output_path)
print(f'PDF generated successfully: {output_path}')
