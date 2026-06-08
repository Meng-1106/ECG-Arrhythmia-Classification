import os
from fpdf import FPDF

class PDF(FPDF):
    def __init__(self):
        super().__init__()
        st='/System/Library/Fonts/Supplemental/Songti.ttc'
        ht='/System/Library/Fonts/STHeiti Medium.ttc'
        self.add_font('ST','',st); self.add_font('ST','B',st)
        self.add_font('HT','',ht); self.add_font('HT','B',ht)
    def footer(self):
        self.set_y(-15); self.set_font('ST','',8)
        self.cell(0,10,f'第{self.page_no()}/{{nb}}页',align='C')
    def t1(self,t):
        self.set_font('HT','B',16); self.set_text_color(30,30,30)
        self.cell(0,12,t,new_x='LMARGIN',new_y='NEXT'); self.ln(4)
    def t2(self,t):
        self.set_font('HT','B',13); self.set_text_color(50,50,50)
        self.cell(0,10,t,new_x='LMARGIN',new_y='NEXT'); self.ln(2)
    def bd(self,t):
        self.set_font('ST','',10); self.set_text_color(40,40,40)
        self.multi_cell(0,6,t); self.ln(2)
    def bl(self,t):
        self.set_font('ST','',10); self.set_text_color(40,40,40)
        self.cell(5); self.multi_cell(0,6,'  - '+t); self.ln(1)
    def bld(self,t):
        self.set_font('HT','B',10); self.set_text_color(40,40,40)
        self.multi_cell(0,6,t); self.ln(2)
    def it(self,t):
        self.set_font('ST','',10); self.set_text_color(100,100,100)
        self.multi_cell(0,6,t); self.ln(2)
    def qt(self,t):
        self.set_font('ST','',10); self.set_text_color(80,80,80)
        self.cell(10); self.multi_cell(0,6,t); self.ln(2)
    def sp(self):
        self.set_draw_color(200,200,200)
        self.line(20,self.get_y(),190,self.get_y()); self.ln(6)
    def kv(self,k,v):
        self.set_font('HT','B',10); self.set_text_color(30,30,30)
        self.cell(25,6,k,new_x='RIGHT',new_y='TOP')
        self.set_font('ST','',10); self.set_text_color(40,40,40)
        self.multi_cell(0,6,v); self.ln(1)
    def th(self,cols,ws):
        self.set_font('HT','B',8); self.set_fill_color(230,230,230)
        for i,c in enumerate(cols): self.cell(ws[i],7,c,1,fill=True,align='C')
        self.ln()
    def tr(self,data,ws):
        self.set_font('ST','',8); self.set_text_color(40,40,40)
        for i,d in enumerate(data): self.cell(ws[i],6,d,1,align='C')
        self.ln()

# ======= 主文档 =======
def main_doc():
    pdf=PDF(); pdf.alias_nb_pages(); pdf.set_auto_page_break(auto=True,margin=20)
    pdf.add_page()
    # 封面
    pdf.ln(35)
    pdf.set_font('HT','B',24); pdf.set_text_color(20,20,20)
    pdf.cell(0,14,'医学生跨考计算机',align='C',new_x='LMARGIN',new_y='NEXT'); pdf.ln(2)
    pdf.set_font('HT','B',20)
    pdf.cell(0,12,'375分完整路线图',align='C',new_x='LMARGIN',new_y='NEXT'); pdf.ln(6)
    pdf.set_font('ST','',13); pdf.set_text_color(80,80,80)
    pdf.cell(0,8,'半年实习备考 | 零基础数学 | 总分375',align='C',new_x='LMARGIN',new_y='NEXT')
    pdf.ln(3)
    pdf.set_font('ST','',11); pdf.set_text_color(120,120,120)
    pdf.cell(0,7,'政治64 | 英语84 | 数学131 | 408专业课96',align='C',new_x='LMARGIN',new_y='NEXT')
    pdf.add_page()
    # 一
    pdf.t1('一、我是什么起点')
    pdf.bd('本科：河南中医药大学 | 医学影像专业')
    pdf.bd('数学基础：零。本科没有系统学过高等数学、线性代数、概率论。')
    pdf.bd('备考状态：2025年7月起在医院实习，持续到考试前；最忙时加班到晚上十点。')
    pdf.bd('初试成绩：总分375 — 政治64，英语84，数学131，408专业课96。')
    pdf.sp()
    # 二
    pdf.t1('二、备考时间线（7月—12月）')
    for k,v in [('起步','7-8月：数学入门（张宇三十讲，只做例题）；白天背单词'),
                 ('基础','8-9月：数学继续三十讲；408开始王道一轮（DS→CO→OS）'),
                 ('强化','9-10月：数学转武忠祥强化；408一轮收尾+计网'),
                 ('真题','10-11月：数学近十年真题第一遍+复盘；408真题+大题'),
                 ('冲刺','11-12月：数学真题复刷；408巩固；英语作文；政治启动'),
                 ('考前','12月上旬：全科复盘、错题、心态调整')]:
        pdf.kv(k,v)
    pdf.ln(2); pdf.it('所谓集中三个月=最后三个月（10-12月）：仍在医院实习，但下班后学习时间拉到最长。'); pdf.sp()
    # 三
    pdf.t1('三、核心作息（可照搬）')
    pdf.t2('上班日')
    pdf.set_font('HT','B',10); pdf.set_text_color(30,30,30)
    pdf.cell(35,6,'时段',new_x='RIGHT',new_y='TOP')
    pdf.cell(0,6,'做什么',new_x='LMARGIN',new_y='NEXT')
    pdf.set_draw_color(180,180,180); pdf.line(20,pdf.get_y(),190,pdf.get_y()); pdf.ln(2)
    for t,d in [('白天在医院','零碎时间背单词（手机App，每天200个）'),
                 ('17:00-22:00','下班；若加班可能到22:00才回'),
                 ('22:00-03:00','数学2.5h+4082.5h；间隙1-2篇英语阅读'),
                 ('政治','工作日不学，最后一个月才启动')]:
        pdf.set_font('ST','',10); pdf.set_text_color(60,60,60)
        pdf.cell(35,6,t,new_x='RIGHT',new_y='TOP')
        pdf.set_text_color(40,40,40); pdf.multi_cell(0,6,d); pdf.ln(1)
    pdf.ln(2)
    pdf.it('上班日经常学到凌晨3点。第二天继续实习。每周大约休息3天（不是固定周六日，而是科室随机排班——这反而锻炼了你见缝插针的能力）。')
    pdf.ln(4)
    pdf.t2('休息日')
    for t,d in [('上午','数学'),('下午','408'),('晚上','复盘'),('间隙','英语1-2篇+复盘')]:
        pdf.set_font('ST','',10); pdf.set_text_color(60,60,60)
        pdf.cell(15,6,t,new_x='RIGHT',new_y='TOP')
        pdf.set_text_color(40,40,40); pdf.multi_cell(0,6,d); pdf.ln(1)
    pdf.ln(4)
    pdf.t2('每周节奏')
    pdf.bd('上班日x4：白天单词 | 夜间 数学2.5h+4082.5h | 间隙阅读')
    pdf.bd('休息日x3：上午数学 | 下午408 | 晚上复盘')
    pdf.sp()
    # 四
    pdf.t1('四、数学131：例题+真题，不刷题册')
    pdf.bd('本科没学过数学。是从零新学+应试。')
    pdf.t2('路线')
    pdf.bd('基础：张宇三十讲，只做例题，搞懂定义和典型解法，约2-3个月')
    pdf.bd('强化：武忠祥强化课，仍以例题为主，建立题型框架，约1个月')
    pdf.bd('补弱：B站「你的葫芦」「咋了哥」，针对大题整理、历年真题错题做专题突破')
    pdf.bd('真题：近十年数学一真题，第一遍按年份做→复盘→第二遍复刷，10-12月')
    pdf.ln(2)
    pdf.bld('我没做的：没刷1000题/660/880等任何习题册。')
    pdf.bd('不是看不起题册，是时间不够+真题优先级更高。')
    pdf.t2('复盘核心')
    pdf.bd('每套真题做完后：')
    pdf.bl('每道题标出：题型+错因（计算/概念/思路）')
    pdf.bl('好的解题思路单独抄下来（考前翻的就是这些）')
    pdf.bl('错题回到三十讲/强化例题找同类，只搞懂这一类')
    pdf.ln(2)
    pdf.qt('不要用体力的劳累代替脑力的劳累。')
    pdf.bld('给跨考同学：')
    pdf.bd('数学零起点，131不是刷题刷出来的。是例题+十年真题两遍+复盘堆出来的。')
    pdf.sp()
    # 五
    pdf.t1('五、408专业课（96分）')
    pdf.t2('学习顺序（一轮）')
    pdf.bd('1. 数据结构（最难啃，跨考先在这里卡过）')
    pdf.bd('2. 计算机组成原理')
    pdf.bd('3. 操作系统（建议紧接在计组之后，两门课概念有交叉，连着学更省力）')
    pdf.bd('4. 计算机网络（知识点零碎，放在二轮集中学）')
    pdf.bd('每本书大约3-4周；计网2-3周。')
    pdf.t2('具体做法')
    pdf.bl('看王道视频，看完一章做一章选择题')
    pdf.bl('一轮后：再单独刷一遍王道课后选择题')
    pdf.bl('真题：近十年408真题，从真题期开始练大题')
    pdf.bl('复盘：同数学，错题回归书本+同类题')
    pdf.t2('408四门要不要一起学？')
    pdf.bd('按顺序一本本学完，不要四本同时开。推荐链路：DS→CO→OS→CN（二轮）。计组和OS放一起，你会明显感觉「原来这里讲的是一回事」。')
    pdf.ln(4)
    pdf.t2('跨考啃DS')
    pdf.bd('刚学时链表、树、图根本写不出来。先理解思想，不纠结代码细节。考试以选择题为主，搞懂代码在干什么、复杂度为什么这样，比死背malloc更划算。')
    pdf.sp()
    # 六
    pdf.t1('六、英语84：阅读为主')
    pdf.bd('六级擦边过。考研英语按下面做，80+完全可行。')
    pdf.ln(2)
    for k,v in [('单词','App，每天200个，过完2-3遍'),
                 ('阅读','唐迟方法论；后三个月开始刷近十年阅读真题，一直刷到考前；每天1-2篇'),
                 ('复盘','比刷题数量重要：错因是词汇、定位还是逻辑？同类型错误不犯第二次'),
                 ('作文','最后一个月开始，按话题分类自己整理素材'),
                 ('其他','新题型/完形/翻译：最后两周练一练即可')]:
        pdf.kv(k,v)
    pdf.ln(2); pdf.it('阅读占分最高、最考综合能力。阅读稳了，英语总分就不会塌。我在上班日把阅读塞进数学/408的间隙；休息日也是间隙刷，不单独占整块下午。'); pdf.sp()
    # 七
    pdf.t1('七、政治64：最后一个月两周冲刺')
    for k,v in [('前期','看了几节徐涛，性价比低，停了'),
                 ('最后一个月','小程序刷选择；肖八选择；肖四大题'),
                 ('背诵','B站苏一带背')]:
        pdf.kv(k,v)
    pdf.ln(2); pdf.bd('政治拉不开差距，当达标科目，不当拉分科目。'); pdf.sp()
    # 八
    pdf.t1('八、我没有告诉任何人的瞬间')
    pdf.bd('备考中间跟我爸说想回家。不是懒，是真的累到撑不住。')
    pdf.ln(2)
    pdf.bd('半个月后发给他一张真题卷子：135分。同一双手。')
    pdf.ln(2)
    pdf.bd('备考不是vlog。会有凌晨哭的时候，想扔书的时候。')
    pdf.ln(2)
    pdf.bld('但如果你走到那一步——再撑一下，那个135分可能就是你的。')
    pdf.sp()
    # 九
    pdf.t1('九、她们问我的问题')
    for q,a in [('Q：真的可以跨考吗？','A：我就是中医药大学出来的。375就是答案。'),
                 ('Q：三个月够吗？不喜欢医院。','A：够不够取决于你愿不愿意学到凌晨2点。'),
                 ('Q：本科学过计算机吗？','A：没有。唯一相关的是医院挂号系统课——跟408没关系。'),
                 ('Q：还用做练习题吗？','A：没做1000/660/880。只做例题+真题+复盘。'),
                 ('Q：学姐太好了感谢你！','A：希望你看完也能帮到下一个人。')]:
        pdf.it(q); pdf.bd(a); pdf.ln(2)
    pdf.sp()
    # 尾声
    pdf.t1('写在最后')
    pdf.bd('半年。实习。零基础数学。375分。')
    pdf.bd('不是天才故事。是一个不想一辈子待在医院里的人，用凌晨2:38的灯光一题一题换来的。')
    pdf.ln(2)
    pdf.bd('如果你也在医院或实验室的走廊里偷偷背单词，在宿舍学到凌晨还不敢大声叹气——我懂那种心情。')
    pdf.ln(4); pdf.qt('道阻且长，行则将至。'); pdf.ln(2)
    pdf.bd('先把今天晚上的真题复盘完。')
    out='/Users/yiweimeng/Desktop/医学生跨考375分完整路线图.pdf'
    pdf.output(out); return out, pdf.page_no()

# ======= 附件 =======
def app_doc():
    pdf=PDF(); pdf.alias_nb_pages(); pdf.set_auto_page_break(auto=True,margin=20)
    pdf.add_page()
    pdf.t1('配套附件（3份可打印模板）')
    pdf.bd('以下附件配合主文档使用，建议直接打印或复制到Excel/Notion。')
    pdf.ln(6)
    
    # 附件1
    pdf.t2('附件1：六个月逐日计划模板')
    pdf.bd('按以下格式。每行一天，每两周一张A4纸。')
    pdf.ln(2)
    pdf.bd('格式：日期 | 数学任务 | 408任务 | 英语任务 | 复盘')
    pdf.bd('示例：7/1 | 三十讲第1讲例题 | DS第1章视频+选择 | 单词200 | 例题概念没搞懂')
    pdf.ln(6)
    
    # 附件2
    pdf.t2('附件2：数学真题复盘表')
    pdf.t2('示例（已填）')
    pdf.ln(2)
    w=[14,14,18,18,30,50]
    c=['题号','题型','答案','正确答案','错因','回归来源']
    pdf.th(c,w)
    pdf.tr(['1','极限','A','C','概念：等价无穷小','三十讲例3.5'],w)
    pdf.tr(['6','线代','D','B','计算：行列式符号','强化P42'],w)
    pdf.tr(['12','概率','C','C','正确','-'],w)
    pdf.ln(4)
    pdf.t2('空白模板（可打印）')
    pdf.th(c,w)
    for _ in range(6): pdf.tr(['','','','','',''],w)
    pdf.ln(6)
    
    # 附件3
    pdf.t2('附件3：英语阅读复盘表')
    pdf.t2('示例（已填）')
    pdf.ln(2)
    w2=[24,14,16,36,40]
    c2=['年份/Text','正确率','错题编号','错因分类','生词摘录']
    pdf.th(c2,w2)
    pdf.tr(['2020T1','4/5','Q3','定位错误','alleviate减轻'],w2)
    pdf.tr(['2020T2','3/5','Q2,Q4','逻辑反向','skeptical怀疑'],w2)
    pdf.tr(['2020T3','5/5','-','全部正确','comprehensive全面'],w2)
    pdf.ln(4)
    pdf.t2('空白模板（可打印）')
    pdf.th(c2,w2)
    for _ in range(6): pdf.tr(['','','','',''],w2)
    
    out='/Users/yiweimeng/Desktop/配套附件(3份可打印模板).pdf'
    pdf.output(out); return out, pdf.page_no()

print('生成主文档...')
m,mn=main_doc()
print(f'主文档：{m}（{mn}页）')
print('生成附件...')
a,an=app_doc()
print(f'附件包：{a}（{an}页）')
print('全部完成！')
