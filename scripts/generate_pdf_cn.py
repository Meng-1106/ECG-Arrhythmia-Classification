import os
from fpdf import FPDF

class PDF(FPDF):
    def __init__(self):
        super().__init__()
        songti_path = '/System/Library/Fonts/Supplemental/Songti.ttc'
        heiti_path = '/System/Library/Fonts/STHeiti Medium.ttc'
        self.add_font('Songti', '', songti_path)
        self.add_font('Songti', 'B', songti_path)
        self.add_font('Heiti', '', heiti_path)
        self.add_font('Heiti', 'B', heiti_path)
        
    def header(self):
        pass
    def footer(self):
        self.set_y(-15)
        self.set_font('Songti', '', 8)
        self.cell(0, 10, f'第 {self.page_no()}/{{nb}} 页', align='C')
    
    def stitle(self, t):
        self.set_font('Heiti', 'B', 16)
        self.set_text_color(30,30,30)
        self.cell(0,12,t,new_x='LMARGIN',new_y='NEXT')
        self.ln(4)
    def ssub(self, t):
        self.set_font('Heiti', 'B', 13)
        self.set_text_color(50,50,50)
        self.cell(0,10,t,new_x='LMARGIN',new_y='NEXT')
        self.ln(2)
    def body(self, t):
        self.set_font('Songti', '', 10)
        self.set_text_color(40,40,40)
        self.multi_cell(0,6,t)
        self.ln(2)
    def blt(self, t):
        self.set_font('Songti', '', 10)
        self.set_text_color(40,40,40)
        self.cell(5)
        self.multi_cell(0,6,'  · ' + t)
        self.ln(1)
    def bold(self, t):
        self.set_font('Heiti', 'B', 10)
        self.set_text_color(40,40,40)
        self.multi_cell(0,6,t)
        self.ln(2)
    def ital(self, t):
        self.set_font('Songti', '', 10)
        self.set_text_color(100,100,100)
        self.multi_cell(0,6,t)
        self.ln(2)
    def quote(self, t):
        self.set_font('Songti', '', 10)
        self.set_text_color(80,80,80)
        self.cell(10)
        self.multi_cell(0,6,t)
        self.ln(2)
    def sep(self):
        self.set_draw_color(200,200,200)
        self.line(20,self.get_y(),190,self.get_y())
        self.ln(6)
    def kv(self, k, v):
        self.set_font('Heiti', 'B', 10)
        self.set_text_color(30,30,30)
        self.cell(25,6,k,new_x='RIGHT',new_y='TOP')
        self.set_font('Songti', '', 10)
        self.set_text_color(40,40,40)
        self.multi_cell(0,6,v)
        self.ln(1)

def build():
    pdf = PDF()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()
    
    # ── 封面 ──
    pdf.ln(35)
    pdf.set_font('Heiti', 'B', 24)
    pdf.set_text_color(20,20,20)
    pdf.cell(0,14,'医学生跨考计算机',align='C',new_x='LMARGIN',new_y='NEXT')
    pdf.ln(2)
    pdf.set_font('Heiti', 'B', 20)
    pdf.cell(0,12,'375分完整路线图',align='C',new_x='LMARGIN',new_y='NEXT')
    pdf.ln(6)
    pdf.set_font('Songti', '', 13)
    pdf.set_text_color(80,80,80)
    pdf.cell(0,8,'半年实习备考 · 零基础数学 · 总分375',align='C',new_x='LMARGIN',new_y='NEXT')
    pdf.ln(3)
    pdf.set_font('Songti', '', 11)
    pdf.set_text_color(120,120,120)
    pdf.cell(0,7,'政治64 | 英语84 | 数学131 | 408专业课96',align='C',new_x='LMARGIN',new_y='NEXT')
    
    pdf.add_page()
    
    # ── 一、背景 ──
    pdf.stitle('一、我是什么起点')
    pdf.body('本科：河南中医药大学 · 医学影像专业')
    pdf.body('数学基础：零。本科没有系统学过高等数学、线性代数、概率论。')
    pdf.body('备考状态：2025年7月起在医院实习，一直持续到考试前；最忙时加班到晚上十点。')
    pdf.body('初试成绩：总分375 — 政治64，英语84，数学131，408专业课96。')
    pdf.sep()
    
    # ── 二、时间线 ──
    pdf.stitle('二、备考总时间线（7月—12月）')
    for k,v in [('起步','7月—8月：数学入门（张宇三十讲，只做例题）；白天背单词'),
                 ('基础推进','8月—9月：数学继续三十讲；408开始王道一轮（DS→CO→OS）'),
                 ('强化','9月—10月：数学转武忠祥强化；408一轮收尾+计网'),
                 ('真题期','10月—11月：数学近十年真题第一遍+复盘；408真题+大题'),
                 ('冲刺','11月—12月：数学真题复刷；408巩固；英语作文；政治启动'),
                 ('考前','12月上旬：全科复盘、错题、心态调整')]:
        pdf.kv(k,v)
    pdf.ln(2)
    pdf.ital('所谓"集中三个月"=10月—12月，仍在医院实习。')
    pdf.sep()
    
    # ── 三、作息 ──
    pdf.stitle('三、核心作息（可照搬）')
    pdf.ssub('上班日')
    pdf.set_font('Heiti','B',10)
    pdf.set_text_color(30,30,30)
    pdf.cell(35,6,'时段',new_x='RIGHT',new_y='TOP')
    pdf.cell(0,6,'做什么',new_x='LMARGIN',new_y='NEXT')
    pdf.set_draw_color(180,180,180)
    pdf.line(20,pdf.get_y(),190,pdf.get_y())
    pdf.ln(2)
    for t,d in [('白天在医院','零碎时间背单词（手机App，每天200个）'),
                 ('22:00—次日03:00','数学2.5h + 408 2.5h；间隙做1-2篇英语阅读'),
                 ('政治','工作日不学，最后一个月才启动')]:
        pdf.set_font('Songti','',10)
        pdf.set_text_color(60,60,60)
        pdf.cell(35,6,t,new_x='RIGHT',new_y='TOP')
        pdf.set_text_color(40,40,40)
        pdf.multi_cell(0,6,d)
        pdf.ln(1)
    pdf.ln(2)
    pdf.ital('经常学到凌晨3点，第二天继续实习。不是因为我自律——是因为我从心里知道，我不想一辈子待在这个氛围里。')
    pdf.ln(4)
    
    pdf.ssub('休息日')
    for t,d in [('上午','数学（专题/强化/真题）'),('下午','408（王道视频+课后题，或真题）'),
                 ('晚上','复盘（数学+408错题、思路整理）'),('间隙','英语阅读1-2篇+复盘')]:
        pdf.set_font('Songti','',10)
        pdf.set_text_color(60,60,60)
        pdf.cell(15,6,t,new_x='RIGHT',new_y='TOP')
        pdf.set_text_color(40,40,40)
        pdf.multi_cell(0,6,d)
        pdf.ln(1)
    pdf.ln(4)
    pdf.ssub('每周节奏模板')
    pdf.body('上班日×4：白天单词 | 夜间 数学2.5h + 408 2.5h | 间隙阅读')
    pdf.body('休息日×3：上午数学 | 下午 408 | 晚上复盘')
    pdf.sep()
    
    # ── 四、数学 ──
    pdf.stitle('四、数学131：例题+真题，不刷题册')
    pdf.body('本科没学过数学。考研数学对我来说不是复习，是从零新学+应试。')
    pdf.ssub('路线')
    for k,v in [('基础','张宇《三十讲》：只做例题，搞懂定义和典型解法，约2—3个月'),
                 ('强化','武忠祥强化课：仍以例题为主，建立题型框架，约1个月'),
                 ('补弱','B站：你的葫芦、咋了哥：针对大题整理、真题错题做专题突破'),
                 ('真题','近十年数学一真题：第一遍按年份做→复盘→第二遍复刷，10—12月')]:
        pdf.kv(k,v)
    pdf.ln(2)
    pdf.bold('我没做的：没刷《1000题》《660》《880》等任何习题册。')
    pdf.body('不是看不起题册，是时间不够+我相信真题优先级更高。')
    pdf.ssub('复盘怎么做（核心）')
    pdf.body('每套真题做完后：')
    pdf.blt('每道题标出：题型 + 错因（计算/概念/思路）')
    pdf.blt('好的解题思路单独抄下来（考前翻的就是这些）')
    pdf.blt('错题回到三十讲/强化例题找同类，只搞懂这一类，不盲目扩题')
    pdf.ln(2)
    pdf.quote('不要用体力的劳累（每天刷50道模拟题）代替脑力的劳累（弄懂一道真题为什么错、下次怎么认出来）。')
    pdf.bold('给跨考同学的一句话：')
    pdf.body('数学零起点，131不是刷题册刷出来的。是三十讲例题+强化例题+十年真题两遍+复盘，堆出来的。')
    pdf.sep()
    
    # ── 五、408 ──
    pdf.stitle('五、408专业课（96分）')
    pdf.ssub('学习顺序')
    pdf.body('数据结构（最难啃）→ 计算机组成原理 → 操作系统（紧接计组，概念交叉省力）→ 计算机网络（二轮集中学）')
    pdf.ssub('具体做法')
    pdf.blt('看视频：王道配套课程，看完一章做一章选择题')
    pdf.blt('一轮后：再单独刷一遍王道课后选择题')
    pdf.blt('真题：近十年408真题；从刷真题阶段开始练大题')
    pdf.blt('复盘：同数学：错题回归书本+同类题')
    pdf.ssub('跨考啃数据结构的真实感受')
    pdf.body('刚学DS时，链表、树、图的实现根本写不出来。')
    pdf.body('我的策略：先理解思想，不纠结代码细节。考试以选择题为主，先把"这段代码在干什么、时间复杂度为什么是这样"搞懂，比死背每一行malloc更划算。')
    pdf.sep()
    
    # ── 六、英语 ──
    pdf.stitle('六、英语84：阅读为主，间隙学习')
    for k,v in [('单词','手机App，每天200个，过完2—3遍'),
                 ('阅读','唐迟方法论；后三个月刷近十年阅读真题，每天1—2篇'),
                 ('复盘','错因分析（词汇/定位/逻辑）比刷题数量重要'),
                 ('作文','最后一个月开始；按话题分类整理素材'),
                 ('其他题型','最后两周练一练即可')]:
        pdf.kv(k,v)
    pdf.ln(2)
    pdf.ital('阅读稳了，英语总分就不会塌。')
    pdf.sep()
    
    # ── 七、政治 ──
    pdf.stitle('七、政治64：最后一个月，两周冲刺')
    for k,v in [('前期','看过几节徐涛，感觉性价比低，停了'),
                 ('最后一个月','小程序刷选择题；肖八刷选择；肖四背大题'),
                 ('理解背诵','B站苏一带背，帮助理解肖四话术')]:
        pdf.kv(k,v)
    pdf.ln(2)
    pdf.body('政治拉不开太大差距。把它当"达标科目"，不要当"拉分科目"。')
    pdf.sep()
    
    # ── 八、那些瞬间 ──
    pdf.stitle('八、我没有告诉任何人的那些瞬间')
    pdf.body('这是备考中间，我跟我爸说我真的想回家。不是因为懒，是真的累到撑不住。')
    pdf.ln(2)
    pdf.body('这是半个月后，我发给我爸的一张真题卷子。135分。同一双手，半个月前还在说坚持不下去。')
    pdf.ln(2)
    pdf.body('备考不像小红书打卡vlog那样光鲜。会有凌晨一个人哭的时候，会有想扔掉书的时候。')
    pdf.ln(2)
    pdf.bold('但如果你真的走到那一步——再撑一下，那个135分可能就是你的。')
    pdf.sep()
    
    # ── 九、Q&A ──
    pdf.stitle('九、她们问我的问题')
    for q,a in [('Q："学姐，我也是中医药大学的，真的可以跨考吗？"','A：我就是中医药大学医学影像专业出来的。375分就是答案。'),
                 ('Q："三个月真的行嘛？一点都不喜欢医院的日子。"','A：三个月够不够，取决于你愿不愿意学到凌晨2点。'),
                 ('Q："你本科学过计算机相关的吗？"','A：没有。唯一相关的是一门"医学信息系统"课，讲的是医院挂号系统——跟408没有关系。我是从零开始的。'),
                 ('Q："还用做练习题吗？"','A：我没做1000题/660/880。只做了例题+真题两遍+复盘。'),
                 ('Q："学姐你太好了，感恩的心感谢有你！！！"','A：这句话是我收到的最好的反馈之一。希望你看完这份文档之后，也能有一天帮到下一个人。')]:
        pdf.ital(q)
        pdf.body(a)
        pdf.ln(2)
    pdf.sep()
    
    # ── 写在最后 ──
    pdf.stitle('写在最后')
    pdf.body('半年。实习。零基础数学。375分。')
    pdf.body('不是天才故事。是一个不想一辈子待在医院里的人，用凌晨2:38的灯光和一把掉落的头发，一题一题换来的。')
    pdf.ln(4)
    pdf.quote('道阻且长，行则将至。')
    pdf.ln(2)
    pdf.body('先把今天晚上的那套真题复盘完。')
    
    # ── 保存 ──
    out = '/Users/yiweimeng/Desktop/医学生跨考计算机375分完整路线图.pdf'
    pdf.output(out)
    print(f'PDF生成成功：{out}')
    print(f'共 {pdf.page_no()} 页')

build()
