from fpdf import FPDF
import os

class PDF(FPDF):
    def header(self):
        # Title
        self.set_font('helvetica', 'B', 16)
        self.set_text_color(220, 53, 69)
        self.cell(0, 10, 'Japan 5-Day Trip Itinerary', new_x="LMARGIN", new_y="NEXT", align='C')
        self.set_font('helvetica', '', 10)
        self.set_text_color(100, 100, 100)
        self.cell(0, 5, 'May 1-5, 2026 | Golden Week', new_x="LMARGIN", new_y="NEXT", align='C')
        self.ln(5)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('helvetica', 'I', 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f'Page {self.page_no()}', align='C')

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
pdf.section_title('FLIGHT INFORMATION (Confirmed)')
pdf.set_font('helvetica', '', 9)
pdf.set_fill_color(232, 245, 233)
pdf.cell(60, 6, 'HX608 - May 1', border=1, align='C', fill=True)
pdf.cell(60, 6, '09:10 HK -> 14:55 NRT', border=1, align='C', fill=True)
pdf.ln()
pdf.set_fill_color(255, 243, 224)
pdf.cell(60, 6, 'HX605 - May 5', border=1, align='C', fill=True)
pdf.cell(60, 6, '14:50 NRT -> 18:45 HK', border=1, align='C', fill=True)
pdf.ln(10)

# Day 1
pdf.chapter_title('DAY 1 | May 1 (Thu) | Arrival & Shibuya Sky')
pdf.set_text_color(255, 87, 34)
pdf.set_font('helvetica', 'B', 10)
pdf.cell(0, 6, 'IMPORTANT: Book Shibuya Sky 2 weeks in advance!', new_x="LMARGIN", new_y="NEXT")
pdf.set_text_color(0, 0, 0)
pdf.ln(2)

day1_data = [
    ['Time', 'Activity', 'Details'],
    ['14:55', 'Arrive NRT', 'Immigration (30-45 min)'],
    ['16:00', 'Buy Suica Card', 'Deposit 500 + Charge 2000 yen'],
    ['16:30', 'To Shinjuku', 'N\'EX train (80 min, 3070 yen)'],
    ['18:00', 'Hotel Check-in', 'Shinjuku area hotel'],
    ['19:00', 'Dinner', 'Ichiran Ramen or Ippudo'],
    ['20:30', 'SHIBUYA SKY', 'Must-see! Night view (1800 yen)'],
    ['22:00', 'Return Hotel', 'Rest for tomorrow'],
]
pdf.set_font('helvetica', 'B', 9)
pdf.set_fill_color(230, 230, 230)
pdf.cell(25, 6, 'Time', border=1, align='C', fill=True)
pdf.cell(50, 6, 'Activity', border=1, align='C', fill=True)
pdf.cell(115, 6, 'Details', border=1, align='C', fill=True)
pdf.ln()
for row in day1_data[1:]:
    pdf.set_font('helvetica', '', 9)
    pdf.cell(25, 6, row[0], border=1, align='C')
    pdf.cell(50, 6, row[1], border=1, align='L')
    pdf.cell(115, 6, row[2], border=1, align='L')
    pdf.ln()
pdf.ln(5)

# Day 2
pdf.chapter_title('DAY 2 | May 2 (Fri) | Mt. Fuji Day Trip')
pdf.body_text('Book Fuji day tour on Fliggy (500-800 RMB/person). Meet at Shinjuku.')

day2_data = [
    ['07:30', 'Shinjuku', 'Meet tour group'],
    ['09:00', 'Lake Kawaguchi', 'Mt. Fuji view & photos'],
    ['10:30', 'Mt. Fuji 5th Station', 'Altitude 2305m'],
    ['12:00', 'Oshino Hakkai', 'Traditional village'],
    ['14:30', 'Gotemba Outlet', 'Shopping time'],
    ['18:30', 'Return Shinjuku', 'Free time'],
]
pdf.set_font('helvetica', 'B', 9)
pdf.set_fill_color(230, 230, 230)
pdf.cell(25, 6, 'Time', border=1, align='C', fill=True)
pdf.cell(50, 6, 'Location', border=1, align='C', fill=True)
pdf.cell(115, 6, 'Activity', border=1, align='C', fill=True)
pdf.ln()
for row in day2_data:
    pdf.set_font('helvetica', '', 9)
    pdf.cell(25, 6, row[0], border=1, align='C')
    pdf.cell(50, 6, row[1], border=1, align='L')
    pdf.cell(115, 6, row[2], border=1, align='L')
    pdf.ln()
pdf.ln(5)

# Day 3
pdf.chapter_title('DAY 3 | May 3 (Sat) | Meiji Shrine + Asakusa')
day3_data = [
    ['08:00', 'MEIJI SHRINE', 'Must-see! Forest walk, pray'],
    ['10:30', 'Harajuku', 'Takeshita Street, trendy shops'],
    ['12:00', 'Lunch', 'Harajuku cafe/restaurant'],
    ['14:00', 'ASAKUSA', 'Must-see! Senso-ji, Nakamise'],
    ['16:00', 'Tokyo Skytree', 'Optional - great views'],
    ['18:00', 'Dinner', 'Tempura or soba in Asakusa'],
    ['20:00', 'Shinjuku', 'Drugstore shopping'],
]
pdf.set_font('helvetica', 'B', 9)
pdf.set_fill_color(230, 230, 230)
pdf.cell(25, 6, 'Time', border=1, align='C', fill=True)
pdf.cell(50, 6, 'Location', border=1, align='C', fill=True)
pdf.cell(115, 6, 'Activity', border=1, align='C', fill=True)
pdf.ln()
for row in day3_data:
    pdf.set_font('helvetica', '', 9)
    pdf.cell(25, 6, row[0], border=1, align='C')
    pdf.cell(50, 6, row[1], border=1, align='L')
    pdf.cell(115, 6, row[2], border=1, align='L')
    pdf.ln()
pdf.ln(5)

# Day 4
pdf.add_page()
pdf.chapter_title('DAY 4 | May 4 (Sun) | Kyoto Day Trip')
pdf.body_text('Early start! Tokyo-Kyoto round trip. Shinkansen takes 2.5 hours each way.')

day4_data = [
    ['06:00', 'Wake up', 'Convenience store breakfast'],
    ['07:00', 'Tokyo Station', 'Buy Shinkansen ticket (14200 yen reserved)'],
    ['07:30', 'Depart', 'Nozomi to Kyoto (2.5 hrs)'],
    ['10:30', 'Kiyomizu-dera', 'Kyoto Station -> Bus 206'],
    ['12:30', 'Lunch', 'Tofu dishes, matcha sweets'],
    ['13:30', 'Ninenzaka/Sannenzaka', 'Traditional streets, photos'],
    ['15:00', 'Fushimi Inari', 'Thousand torii gates'],
    ['17:30', 'Return Tokyo', 'Shinkansen back'],
    ['20:00', 'Shinjuku', 'Dinner & rest'],
]
pdf.set_font('helvetica', 'B', 9)
pdf.set_fill_color(230, 230, 230)
pdf.cell(25, 6, 'Time', border=1, align='C', fill=True)
pdf.cell(50, 6, 'Location', border=1, align='C', fill=True)
pdf.cell(115, 6, 'Activity', border=1, align='C', fill=True)
pdf.ln()
for row in day4_data:
    pdf.set_font('helvetica', '', 9)
    pdf.cell(25, 6, row[0], border=1, align='C')
    pdf.cell(50, 6, row[1], border=1, align='L')
    pdf.cell(115, 6, row[2], border=1, align='L')
    pdf.ln()
pdf.ln(5)

# Day 5
pdf.chapter_title('DAY 5 | May 5 (Mon) | Return to Hong Kong')
day5_data = [
    ['08:00', 'Wake up', 'Hotel breakfast'],
    ['09:00', 'Shopping', 'Last-minute drugstore purchases'],
    ['11:00', 'Check-out', 'Hotel check-out'],
    ['11:30', 'To NRT', 'N\'EX train (60 min)'],
    ['13:00', 'Arrive NRT', 'Check-in, immigration'],
    ['14:00', 'Shopping', 'Duty free (Shiroi Koibito)'],
    ['14:50', 'Depart', 'Flight HX605 to HK'],
    ['18:45', 'Arrive HK', 'Trip complete!'],
]
pdf.set_font('helvetica', 'B', 9)
pdf.set_fill_color(230, 230, 230)
pdf.cell(25, 6, 'Time', border=1, align='C', fill=True)
pdf.cell(50, 6, 'Location', border=1, align='C', fill=True)
pdf.cell(115, 6, 'Activity', border=1, align='C', fill=True)
pdf.ln()
for row in day5_data:
    pdf.set_font('helvetica', '', 9)
    pdf.cell(25, 6, row[0], border=1, align='C')
    pdf.cell(50, 6, row[1], border=1, align='L')
    pdf.cell(115, 6, row[2], border=1, align='L')
    pdf.ln()
pdf.ln(10)

# Budget
pdf.chapter_title('BUDGET BREAKDOWN (Per Person)')
budget_data = [
    ['Item', 'RMB', 'Notes'],
    ['Round-trip flights', '4,000-6,000', 'Golden Week pricing'],
    ['Hotel (4 nights)', '4,000-6,000', '1,000/night x 4'],
    ['Mt. Fuji tour', '500-800', 'Fliggy group tour'],
    ['Shinkansen', '1,400', 'Tokyo-Kyoto reserved seat'],
    ['Local transport', '600-800', 'Metro, airport trains'],
    ['Food', '2,500-3,500', '500-700/day'],
    ['Attractions', '300-500', 'Shibuya Sky, Skytree'],
    ['Shopping', 'Variable', 'Cosmetics, souvenirs'],
    ['TOTAL', '13,300-19,100', 'Excluding shopping'],
]
pdf.set_font('helvetica', 'B', 9)
pdf.set_fill_color(230, 230, 230)
pdf.cell(60, 6, 'Item', border=1, align='C', fill=True)
pdf.cell(40, 6, 'RMB', border=1, align='C', fill=True)
pdf.cell(90, 6, 'Notes', border=1, align='C', fill=True)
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
pdf.chapter_title('HOTEL RECOMMENDATIONS (Shinjuku Area)')
hotel_data = [
    ['Hotel', 'Price/Night', 'Features'],
    ['Shinjuku Prince Hotel', '900-1,100', '5 min walk to Shinjuku Station'],
    ['Hotel Gracery Shinjuku', '1,200-1,500', 'Godzilla theme, Instagram famous'],
    ['Tokyu Stay Shinjuku', '800-1,000', 'Kitchenette, good value'],
    ['Keio Plaza Hotel', '1,000-1,300', 'Shinjuku West Exit, shopping'],
]
pdf.set_font('helvetica', 'B', 9)
pdf.set_fill_color(230, 230, 230)
pdf.cell(60, 6, 'Hotel', border=1, align='C', fill=True)
pdf.cell(40, 6, 'Price/Night', border=1, align='C', fill=True)
pdf.cell(90, 6, 'Features', border=1, align='C', fill=True)
pdf.ln()
for row in hotel_data[1:]:
    pdf.set_font('helvetica', '', 9)
    pdf.cell(60, 6, row[0], border=1, align='L')
    pdf.cell(40, 6, row[1], border=1, align='L')
    pdf.cell(90, 6, row[2], border=1, align='L')
    pdf.ln()
pdf.ln(10)

# Essential Apps
pdf.chapter_title('ESSENTIAL APPS')
pdf.set_font('helvetica', '', 10)
apps = [
    'Google Maps - Navigation (most accurate)',
    'NAVITIME/Jorudan - Train routes and schedules',
    'Google Translate - Photo & conversation translation',
    'XE Currency - Real-time exchange rates',
    'Tabelog - Japanese restaurant reviews',
]
for app in apps:
    pdf.cell(10, 6, '-', align='L')
    pdf.cell(0, 6, app, new_x="LMARGIN", new_y="NEXT", align='L')
pdf.ln(5)

# Reminders
pdf.chapter_title('IMPORTANT REMINDERS')
pdf.set_text_color(220, 53, 69)
pdf.set_font('helvetica', 'B', 11)
pdf.cell(0, 6, '1. Book Shibuya Sky 2 weeks in advance!', new_x="LMARGIN", new_y="NEXT")
pdf.set_text_color(0, 0, 0)
pdf.set_font('helvetica', '', 10)
reminders = [
    '2. Prepare 50,000-100,000 yen cash (some shops don\'t accept cards)',
    '3. Comfortable walking shoes (20,000+ steps daily)',
    '4. Compact umbrella (unpredictable weather)',
    '5. Light jacket (temperature varies in early May)',
]
for r in reminders:
    pdf.cell(0, 6, r, new_x="LMARGIN", new_y="NEXT")

# Save PDF
output_path = '/Users/jameslin/.openclaw/workspace/claude-code/日本5天行程优化版.pdf'
pdf.output(output_path)
print(f'PDF generated successfully: {output_path}')
