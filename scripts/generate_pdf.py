import os
from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        pass
    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}/{{nb}}', align='C')
    def stitle(self, t):
        self.set_font('Helvetica', 'B', 16)
        self.set_text_color(30,30,30)
        self.cell(0,12,t,new_x='LMARGIN',new_y='NEXT')
        self.ln(4)
    def ssub(self, t):
        self.set_font('Helvetica', 'B', 13)
        self.set_text_color(50,50,50)
        self.cell(0,10,t,new_x='LMARGIN',new_y='NEXT')
        self.ln(2)
    def b(self, t):
        self.set_font('Helvetica', '', 10)
        self.set_text_color(40,40,40)
        self.multi_cell(0,6,t)
        self.ln(2)
    def blt(self, t):
        self.set_font('Helvetica', '', 10)
        self.set_text_color(40,40,40)
        self.cell(5)
        self.multi_cell(0,6,f'  - {t}')
        self.ln(1)
    def bold(self, t):
        self.set_font('Helvetica', 'B', 10)
        self.set_text_color(40,40,40)
        self.multi_cell(0,6,t)
        self.ln(2)
    def ital(self, t):
        self.set_font('Helvetica', 'I', 10)
        self.set_text_color(60,60,60)
        self.multi_cell(0,6,t)
        self.ln(2)
    def quote(self, t):
        self.set_font('Helvetica', 'I', 10)
        self.set_text_color(80,80,80)
        self.cell(10)
        self.multi_cell(0,6,t)
        self.ln(2)
    def sep(self):
        self.set_draw_color(200,200,200)
        self.line(20,self.get_y(),190,self.get_y())
        self.ln(6)
    def kv(self, k, v):
        self.set_font('Helvetica', 'B', 10)
        self.set_text_color(30,30,30)
        self.cell(30,6,k,new_x='RIGHT',new_y='TOP')
        self.set_font('Helvetica', '', 10)
        self.set_text_color(40,40,40)
        self.multi_cell(0,6,v)
        self.ln(1)

def build():
    pdf = PDF()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()
    
    # Title
    pdf.ln(40)
    pdf.set_font('Helvetica', 'B', 26)
    pdf.set_text_color(20,20,20)
    pdf.cell(0,14,'Medical Student to CS',align='C',new_x='LMARGIN',new_y='NEXT')
    pdf.ln(2)
    pdf.set_font('Helvetica', '', 18)
    pdf.cell(0,10,'375 on the Postgraduate Exam',align='C',new_x='LMARGIN',new_y='NEXT')
    pdf.ln(6)
    pdf.set_font('Helvetica', '', 12)
    pdf.set_text_color(100,100,100)
    pdf.cell(0,8,'Half-year internship | Zero math | Full strategy',align='C',new_x='LMARGIN',new_y='NEXT')
    pdf.cell(0,8,'Pol 64 | Eng 84 | Math 131 | CS 96',align='C',new_x='LMARGIN',new_y='NEXT')
    
    pdf.add_page()
    pdf.stitle('1. My Starting Point')
    pdf.b('Undergrad: Henan University of Chinese Medicine, Medical Imaging.')
    pdf.b('Math: Zero. No college calculus, linear algebra, or probability.')
    pdf.b('Prep: Started Jul 2025 while on hospital internship through exam day.')
    pdf.b('Score: 375 total (Pol 64, Eng 84, Math 131, CS 96).')
    pdf.sep()
    
    pdf.stitle('2. Timeline (Jul-Dec)')
    for t,d in [('Jul-Aug','Math basics (Zhang Yu 30 lessons, examples only); daily vocab'),
                 ('Aug-Sep','Continue math; start CS 408 (DS -> CO -> OS)'),
                 ('Sep-Oct','Math advanced (Wu Zhongxiang); finish CS 408 round 1 + networks'),
                 ('Oct-Nov','Math past papers (10yr) + review; CS 408 past papers + big Qs'),
                 ('Nov-Dec','Math redo; CS 408 solidify; English writing; Politics'),
                 ('Early Dec','Full review, mistakes, mindset')]:
        pdf.kv(t,d)
    pdf.ln(2)
    pdf.ital('"Intensive 3 months" = Oct-Dec, still on internship.')
    pdf.sep()
    
    pdf.stitle('3. Daily Schedule (Copy-Paste Ready)')
    pdf.ssub('Workdays')
    pdf.set_font('Helvetica','B',10)
    pdf.set_text_color(30,30,30)
    pdf.cell(40,6,'Time',new_x='RIGHT',new_y='TOP')
    pdf.cell(0,6,'What',new_x='LMARGIN',new_y='NEXT')
    pdf.set_draw_color(180,180,180)
    pdf.line(20,pdf.get_y(),190,pdf.get_y())
    pdf.ln(2)
    for t,d in [('Day at hospital','Vocab app (200 words/day)'),
                 ('22:00-03:00','Math 2.5h + CS 2.5h; 1-2 English passages'),
                 ('Politics','Not on workdays; start final month only')]:
        pdf.set_font('Helvetica','',10)
        pdf.set_text_color(60,60,60)
        pdf.cell(40,6,t,new_x='RIGHT',new_y='TOP')
        pdf.set_text_color(40,40,40)
        pdf.multi_cell(0,6,d)
        pdf.ln(1)
    pdf.ln(2)
    pdf.ital('Often studying till 3am, then hospital next day.')
    pdf.ln(4)
    
    pdf.ssub('Days Off')
    for t,d in [('AM','Math'),('PM','CS 408'),('Evening','Review'),('Gaps','English 1-2 passages + review')]:
        pdf.set_font('Helvetica','',10)
        pdf.set_text_color(60,60,60)
        pdf.cell(18,6,t,new_x='RIGHT',new_y='TOP')
        pdf.set_text_color(40,40,40)
        pdf.multi_cell(0,6,d)
        pdf.ln(1)
    pdf.ln(4)
    pdf.ssub('Weekly Template')
    pdf.b('Workdays x4: Day vocab | Night (math 2.5h + CS 2.5h) | Gaps reading')
    pdf.b('Days off x3: AM math | PM CS 408 | Evening review')
    pdf.sep()
    
    pdf.stitle('4. Math 131: Examples + Past Papers Only')
    pdf.b('No college math. Learning from scratch + exam training combined.')
    pdf.ssub('Route')
    for s,m in [('Basics','Zhang Yu 30 lessons: examples only, ~2-3mo'),
                 ('Advanced','Wu Zhongxiang: examples only, ~1mo'),
                 ('Weak pts','Bilibili channels: target big Q types, errors'),
                 ('Past papers','10yr Math: 1st pass -> review -> 2nd pass, Oct-Dec')]:
        pdf.kv(s,m)
    pdf.ln(2)
    pdf.bold('What I skipped: 1000 Problems, 660, 880 - any problem collections.')
    pdf.b('Not that they are bad. I just did not have time, and trusted past papers more.')
    pdf.ssub('How I Reviewed (Core)')
    pdf.b('After each past paper:')
    pdf.blt('Label each Q: type + error cause (calc/concept/approach)')
    pdf.blt('Copy good solution ideas onto review sheets')
    pdf.blt('Return to examples for similar problems: master one type, do not blindly expand')
    pdf.ln(2)
    pdf.quote('Do not replace mental effort (why you got it wrong) with physical effort (50 practice Qs a day).')
    pdf.bold('For cross-exam students:')
    pdf.b('Math 131 came from: 30 Lessons + Advanced examples + 10yr past papers x2 + review.')
    pdf.sep()
    
    pdf.stitle('5. CS 408 (96): Wang Dao Order + Past Paper Big Qs')
    pdf.ssub('Order')
    pdf.b('DS (hardest) -> CO -> OS (right after CO, concepts overlap) -> Networks (round 2)')
    pdf.ssub('Method')
    pdf.blt('Video: Wang Dao course, MCQs after each chapter')
    pdf.blt('After round 1: Redo Wang Dao MCQs')
    pdf.blt('Past papers: 10yr CS 408; start big Qs Oct-Nov')
    pdf.blt('Review: Same as math, return to textbook')
    pdf.ssub('Learning DS as Cross-Discipline')
    pdf.b('Could not write linked lists, trees or graphs at first.')
    pdf.b('Strategy: understand the idea. The exam is mostly MCQ. Understanding what code does and why time complexity is that, beats memorizing every malloc.')
    pdf.sep()
    
    pdf.stitle('6. English 84: Reading First')
    for k,v in [('Vocab','App, 200/day, 2-3 rounds'),
                 ('Reading','Tang Chi method; 10yr past papers from Oct, 1-2/day'),
                 ('Review','Error analysis > brute quantity'),
                 ('Writing','Last month only; organize by topic'),
                 ('Others','Last 2 weeks, just practice')]:
        pdf.kv(k,v)
    pdf.ln(2)
    pdf.ital('Stabilize reading, and English total will not collapse.')
    pdf.sep()
    
    pdf.stitle('7. Politics 64: One Month Sprint')
    for k,v in [('Early','Watched Xu Tao, low ROI, stopped'),
                 ('Final mo','App for MCQs; Xiao 8 MCQs; Xiao 4 big Qs'),
                 ('Understand','Bilibili Su Yi narration.')]:
        pdf.kv(k,v)
    pdf.ln(2)
    pdf.b('Politics does not separate candidates much. Treat as meet-standard, not ace-subject.')
    pdf.sep()
    
    pdf.stitle('8. The Hard Moments')
    pdf.b('Mid-prep, I told my dad I wanted to go home. Real exhaustion.')
    pdf.ln(2)
    pdf.b('Two weeks later, I sent him a practice test: 135. Same hands that could not hold on.')
    pdf.ln(2)
    pdf.b('Prep is not Instagram vlogs. Nights crying alone, wanting to throw books away.')
    pdf.ln(2)
    pdf.bold('But if you get there - hold on. That 135 could be yours.')
    pdf.sep()
    
    pdf.stitle('9. Q&A from People Like You')
    for q,a in [
        ('Can I really cross into CS from TCM?','I came from Henan TCM Medical Imaging. The 375 is my answer.'),
        ('Is 3 months enough? I hate hospital.','Depends if you are willing to study till 2am.'),
        ('Did you study CS in undergrad?','No. Closest was a class on hospital check-in systems. Zero relation to CS 408.'),
        ('Should I do more practice problems?','I skipped 1000/660/880. Just examples + 2 rounds past papers + review.'),
        ('You are amazing, thank you!','That is the best feedback. Hope you can say it to someone else someday.')
    ]:
        pdf.ital(f'Q: {q}')
        pdf.b(f'A: {a}')
        pdf.ln(2)
    pdf.sep()
    
    pdf.stitle('10. What You Get')
    pdf.ssub('Price')
    pdf.b('Regular: 29.9 RMB')
    pdf.b('Early bird (first week): 19.9 RMB')
    pdf.ssub('Includes')
    pdf.blt('Full article (~5000 words)')
    pdf.blt('Appendix 1: 6-month daily plan template (printable)')
    pdf.blt('Appendix 2: Math past paper review table (filled + blank)')
    pdf.blt('Appendix 3: English reading review table (filled + blank)')
    pdf.blt('Appendices 4-6: Detailed planning sheets')
    pdf.blt('All real screenshots (score, study photos, chats)')
    pdf.ssub('Post-purchase')
    pdf.b('50% off on future standalone volumes (Math 131 deep dive, English 80+ deep dive)')
    pdf.sep()
    
    pdf.stitle('Closing')
    pdf.b('6 months. Internship. Zero math. 375 points.')
    pdf.b('Not a genius story. Someone who did not want to stay in medicine, trading 2:38am lights for one question at a time.')
    pdf.ln(4)
    pdf.quote('The road is long and arduous, but with action, you will arrive.')
    pdf.ln(2)
    pdf.b('Now go finish tonight past paper review.')
    
    out = '/Users/yiweimeng/Desktop/医学生跨考计算机375分完整路线图.pdf'
    pdf.output(out)
    print(f'Done: {out}')
    print(f'Pages: {pdf.page_no()}')

build()
