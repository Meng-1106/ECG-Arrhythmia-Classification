# -*- coding: utf-8 -*-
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
        self.set_draw_color(200,200,200); self.line(20,self.get_y(),190,self.get_y()); self.ln(6)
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

def main_doc():
    pdf=PDF(); pdf.alias_nb_pages(); pdf.set_auto_page_break(auto=True,margin=20)
    pdf.add_page()
    pdf.ln(25)
    pdf.set_font('HT','B',24); pdf.set_text_color(20,20,20)
    pdf.cell(0,14,'医学生跨考计算机',align='C',new_x='LMARGIN',new_y='NEXT'); pdf.ln(2)
    pdf.set_font('HT','B',20)
    pdf.cell(0,12,'375分完整路线图',align='C',new_x='LMARGIN',new_y='NEXT'); pdf.ln(6)
    pdf.set_font('ST','',13); pdf.set_text_color(80,80,80)
    pdf.cell(0,8,'半年实习备考 | 零基础数学 | 每一页都是自己走出来的',align='C',new_x='LMARGIN',new_y='NEXT')
    pdf.ln(3)
    pdf.set_font('ST','',11); pdf.set_text_color(120,120,120)
    pdf.cell(0,7,'政治64 | 英语84 | 数学131 | 408专业课96',align='C',new_x='LMARGIN',new_y='NEXT')
    pdf.ln(2)
    pdf.set_font('ST','',9); pdf.set_text_color(150,150,150)
    pdf.cell(0,6,'河南中医药大学医学影像专业 | 西工大计算机专硕',align='C',new_x='LMARGIN',new_y='NEXT')
    pdf.add_page()
    pdf.t1('一、这份文档适合谁 / 不适合谁')
    pdf.t2('适合')
    pdf.bl('医学类（或其他非计算机本科）想跨考11408/计算机专硕的同学')
    pdf.bl('实习或上班中备考，白天时间零碎，只能晚上和休息日集中学习')
    pdf.bl('不想也没时间刷1000题、660、880等大部头题册')
    pdf.bl('需要一份可照着排期的作息参考')
    pdf.t2('不适合')
    pdf.bl('寻找复试全流程攻略的同学（本文主攻初试备考）')
    pdf.bl('期望完全不学数学、只靠押题的同学')
    pdf.bl('每天能脱产学习10小时以上的同学')
    pdf.t2('你会得到什么')
    pdf.bl('六个月+最后三个月高强度的总时间线')
    pdf.bl('上班日/休息日真实作息（含科室随机排班、加班到十点）')
    pdf.bl('四科各自的投入比例与学习方法')
    pdf.bl('14条跨考FAQ')
    pdf.sp()
    pdf.t1('二、我是什么起点')
    pdf.bd('本科：河南中医药大学 | 医学影像专业')
    pdf.bd('数学基础：零。本科没有系统学过高等数学、线性代数、概率论。')
    pdf.bd('备考状态：2025年7月起在医院实习，持续到考前；最忙时加班到晚上十点。')
    pdf.bd('初试成绩：总分375 — 政治64，英语84，数学131，408专业课96。')
    pdf.sp()
    pdf.t1('三、备考时间线（7月—12月）')
    pdf.bld('起步（7-8月）：数学入门（张宇三十讲，只做例题）；白天零碎背单词')
    pdf.bld('基础推进（8-9月）：数学继续三十讲；408开始王道一轮（DS→CO→OS）')
    pdf.bld('强化（9-10月）：数学转武忠祥强化，仍以例题为主；408一轮收尾+计网')
    pdf.bld('真题期（10-11月）：数学近十年真题第一遍+复盘；408真题+大题')
    pdf.bld('冲刺（11-12月）：数学真题复刷；408巩固；英语作文+政治启动')
    pdf.bld('考前（12月上旬）：全科复盘、错题、心态调整')
    pdf.ln(2); pdf.it('所谓“集中三个月”=10-12月：仍在医院实习，但下班后学习时间拉到最长。')
    pdf.ln(4)
    pdf.t2('四科投入大原则')
    pdf.bd('数学：约35%。例题→真题，不刷1000题/660/880。')
    pdf.bd('408：约35%。王道顺序学习，真题近十年。')
    pdf.bd('英语：约20%。阅读是主体，复盘重于刷题数量。')
    pdf.bd('政治：约10%，最后一个月。')
    pdf.ln(2)
    pdf.qt('我的取舍逻辑：政治大家差距不大，陕西还有压分因素；再花很多时间，往往也就从64提到70出头。把省下的时间给数学和408，回报率更高。')
    pdf.sp()
    pdf.t1('四、核心作息（全文核心）')
    pdf.bd('这是私信里被问最多的部分。请先接受一个前提：我的强度很大，不是轻松跨考路线。你可以按比例缩减，但结构可以照搬。')
    pdf.ln(4)
    pdf.t2('上班日（科室上班）')
    pdf.set_font('HT','B',10); pdf.set_text_color(30,30,30)
    pdf.cell(35,6,'时段',new_x='RIGHT',new_y='TOP')
    pdf.cell(0,6,'做什么',new_x='LMARGIN',new_y='NEXT')
    pdf.set_draw_color(180,180,180); pdf.line(20,pdf.get_y(),190,pdf.get_y()); pdf.ln(2)
    for t,d in [('白天在医院','零碎时间背单词（手机App，每天200个）'),
                 ('17:00-22:00','下班；若加班可能到22:00才回'),
                 ('22:00-03:00','数学2.5h+4082.5h；间隙做1-2篇英语阅读'),
                 ('政治','工作日不学，最后一个月才启动')]:
        pdf.set_font('ST','',10); pdf.set_text_color(60,60,60)
        pdf.cell(35,6,t,new_x='RIGHT',new_y='TOP')
        pdf.set_text_color(40,40,40); pdf.multi_cell(0,6,d); pdf.ln(1)
    pdf.ln(2)
    pdf.it('上班日经常学到凌晨3点。第二天继续实习。每周大约休息3天（不是固定周六日，而是科室随机排班——这反而锻炼了你见缝插针的能力）。')
    pdf.ln(4)
    pdf.t2('休息日（科室轮休）')
    for t,d in [('上午','数学（专题/强化/真题）'),
                 ('下午','408（王道视频+课后题，或真题）'),
                 ('晚上','复盘（数学+408错题、思路整理）'),
                 ('间隙','英语阅读真题1-2篇+复盘')]:
        pdf.set_font('ST','',10); pdf.set_text_color(60,60,60)
        pdf.cell(15,6,t,new_x='RIGHT',new_y='TOP')
        pdf.set_text_color(40,40,40); pdf.multi_cell(0,6,d); pdf.ln(1)
    pdf.ln(4)
    pdf.t2('挤时间技巧')
    pdf.bl('把数学和408的任务量砍半，但不要跳过任何一环')
    pdf.bl('优先保证每天至少1篇英语阅读，不能断')
    pdf.bl('休息日补一整天的专题突破')
    pdf.bl('结构不变，强度自调。持续比爆发重要。')
    pdf.ln(4)
    pdf.t2('实习能不能逃？')
    pdf.bd('能逃就逃，但医学院往往请不了假。我没指望请假脱产，而是默认人就在医院，心在晚上。')
    pdf.ln(4)
    pdf.t2('几近崩溃的时候')
    pdf.bd('最后一个月考前，我有好几次快到崩溃。做法很简单：')
    pdf.bl('抬头看墙上贴的目标院校和专业')
    pdf.bl('想清楚：我不想一辈子在医院这个氛围里了')
    pdf.bl('下楼走一圈，让自己平静下来，回来继续做题')
    pdf.ln(2); pdf.it('我不是天生抗压强，是目标足够清晰，才愿意付这个代价。')
    pdf.ln(4)
    pdf.t2('每周节奏模板')
    pdf.bd('上班日x4：白天单词 | 夜间 数学2.5h+4082.5h | 间隙阅读')
    pdf.bd('休息日x3：上午数学 | 下午408 | 晚上复盘')
    pdf.sp()
    pdf.t1('五、数学131：例题+真题，不刷题册')
    pdf.bd('本科没学过数学。考研数学对我不是复习，是新学+应试。')
    pdf.t2('路线')
    pdf.bld('基础：张宇三十讲，只做例题，搞懂定义和典型解法，约2-3个月')
    pdf.bld('强化：武忠祥强化课，仍以例题为主，建立题型框架，约1个月')
    pdf.bld('补弱：B站你的葫芦、咋了哥，针对大题整理、真题错题做专题突破')
    pdf.bld('真题：近十年数学一真题，第一遍按年份做→复盘→第二遍复刷，10-12月')
    pdf.ln(2)
    pdf.bld('我刻意没做的：没刷1000题/660/880等任何习题册。')
    pdf.bd('不是看不起题册，是时间不够+我相信真题优先级更高。')
    pdf.t2('复盘核心')
    pdf.bd('每套真题做完后：')
    pdf.bl('标出题型+错因（计算/概念/思路）')
    pdf.bl('好的解题思路单独抄下来（考前翻的就是这些）')
    pdf.bl('错题回到三十讲/强化例题找同类，只搞懂这一类')
    pdf.ln(2)
    pdf.qt('不要用体力的劳累代替脑力的劳累。')
    pdf.bld('给跨考同学：')
    pdf.bd('数学零起点，131是三十讲例题+强化例题+十年真题两遍+复盘堆出来的。')
    pdf.sp()
    pdf.t1('六、408专业课（96分）')
    pdf.t2('学习顺序（一轮）')
    pdf.bd('1. 数据结构（最难啃）')
    pdf.bd('2. 计算机组成原理')
    pdf.bd('3. 操作系统（紧接计组之后，连着学更省力）')
    pdf.bd('4. 计算机网络（二轮集中学）')
    pdf.bd('每本大约3-4周；计网2-3周。')
    pdf.ln(4)
    pdf.t2('具体做法')
    pdf.bl('看王道视频，看完一章做一章选择题')
    pdf.bl('一轮后再刷一遍王道课后选择题')
    pdf.bl('真题：近十年408真题，从真题期开始练大题')
    pdf.bl('复盘：同数学，错题回归书本+同类题')
    pdf.ln(4)
    pdf.t2('跨考啃DS的真实感受')
    pdf.bd('刚学时链表、树、图根本写不出来。先理解思想，不纠结代码细节。考试以选择题为主，搞懂代码在干什么、复杂度为什么这样，比死背malloc更划算。')
    pdf.sp()
    pdf.t1('七、英语84：阅读为主')
    pdf.bd('六级擦边过。考研英语80+完全可行。')
    pdf.ln(2)
    for k,v in [('单词','App，每天200个，过完2-3遍'),
                 ('阅读','唐迟方法论；后三个月刷近十年真题，一直刷到考前；每天1-2篇'),
                 ('复盘','错因分析（词汇/定位/逻辑）>刷题数量'),
                 ('作文','最后一个月开始，按话题分类整理'),
                 ('其他','新题型/完形/翻译：最后两周练一练')]:
        pdf.kv(k,v)
    pdf.ln(2); pdf.it('阅读稳了，英语总分就不会塌。')
    pdf.sp()
    pdf.t1('八、政治64：最后一个月两周冲刺')
    for k,v in [('前期','看了几节徐涛，性价比低，停了'),
                 ('最后一个月','小程序刷选择；肖八选择；肖四大题'),
                 ('背诵','B站苏一带背')]:
        pdf.kv(k,v)
    pdf.ln(2); pdf.bd('政治拉不开差距，当达标科目，不当拉分科目。')
    pdf.sp()
    pdf.t1('九、我没有告诉任何人的瞬间')
    pdf.bd('备考中间跟我爸说想回家。不是懒，是真的累到撑不住。')
    pdf.ln(2); pdf.bd('半个月后发给他一张真题卷子：135分。同一双手。')
    pdf.ln(2); pdf.bd('备考不是vlog。会有凌晨哭的时候，想扔书的时候。')
    pdf.ln(2); pdf.bld('但如果你走到那一步——再撑一下，那个135分可能就是你的。')
    pdf.sp()
    pdf.t1('十、她们问我的问题（FAQ）')
    faq=[('医学生实习期能跨考吗？','能。白天属于医院，晚上和休息日属于考研。'),
         ('一天学几个小时？','上班日约5-6h，休息日约8-9h。质量比时长重要。'),
         ('数学不做题册能考高分吗？','131没碰1000/660/880。前提是例题吃透+真题两遍+复盘。'),
         ('408零基础怎么办？','先理解思想，不硬写代码。选择策略和科班LeetCode不是一条路。'),
         ('用不用报班？','我没报。B站资源足够。'),
         ('英语要看外刊吗？','不用。近十年阅读真题吃透就够了。'),
         ('政治可以晚点学吗？','可以。我最后一个月才学，64分。'),
         ('最想放弃的时候怎么办？','找个具体理由——你跨考到底是为了什么。下楼走一圈，回来再做一道题。')]
    for q,a in faq:
        pdf.it('Q：'+q); pdf.bd('A：'+a); pdf.ln(2)
    pdf.sp()
    pdf.t1('写在最后')
    pdf.bd('半年。实习。零基础数学。375分。')
    pdf.bd('这不是天才故事，是目标够狠、方法够省、复盘够真的结果。')
    pdf.ln(2)
    pdf.bd('如果你也在医院走廊里偷偷背单词，在宿舍学到凌晨还不敢大声叹气——我懂那种心情。')
    pdf.ln(4); pdf.qt('道阻且长，行则将至。'); pdf.ln(2)
    pdf.bd('先把今天晚上那套真题复盘完。')
    pdf.ln(6)
    pdf.set_font('ST','',9); pdf.set_text_color(150,150,150)
    pdf.cell(0,6,'文档版本：v2.0 | 作者：河中学影像→西工大计算机专硕',align='C',new_x='LMARGIN',new_y='NEXT')
    out='/Users/yiweimeng/Desktop/医学生跨考375分完整路线图.pdf'
    pdf.output(out); return out, pdf.page_no()

def app_doc():
    pdf=PDF(); pdf.alias_nb_pages(); pdf.set_auto_page_break(auto=True,margin=20)
    pdf.add_page()
    pdf.t1('配套附件（3份可打印模板）')
    pdf.bd('以下配合主文档使用，建议直接打印。')
    pdf.ln(6)
    pdf.t2('附件1：六月逐日计划模板')
    pdf.bd('格式：日期 | 数学任务 | 408任务 | 英语任务 | 复盘')
    pdf.bd('示例：7/1 | 三十讲第1讲例题 | DS第1章视频+选择 | 单词200 | 概念没搞懂')
    pdf.ln(6)
    pdf.t2('附件2：数学真题复盘表')
    w=[14,14,18,18,30,50]; c=['题号','题型','答案','正确答案','错因','回归来源']
    pdf.th(c,w); pdf.tr(['1','极限','A','C','概念','例3.5'],w); pdf.tr(['6','线代','D','B','计算','P42'],w)
    pdf.tr(['12','概率','C','C','-','-'],w)
    pdf.ln(4); pdf.t2('空白模板'); pdf.th(c,w)
    for _ in range(6): pdf.tr(['','','','','',''],w)
    pdf.ln(6)
    pdf.t2('附件3：英语阅读复盘表')
    w2=[24,14,16,36,40]; c2=['年份/Text','正确率','错题编号','错因分类','生词摘录']
    pdf.th(c2,w2)
    pdf.tr(['2020T1','4/5','Q3','定位','alleviate'],w2)
    pdf.tr(['2020T2','3/5','Q2,Q4','逻辑','skeptical'],w2)
    pdf.tr(['2020T3','5/5','-','-','comprehensive'],w2)
    pdf.ln(4); pdf.t2('空白模板'); pdf.th(c2,w2)
    for _ in range(6): pdf.tr(['','','','',''],w2)
    out='/Users/yiweimeng/Desktop/配套附件(3份可打印模板).pdf'
    pdf.output(out); return out, pdf.page_no()

if __name__ == '__main__':
    print('生成主文档...')
    m,mn=main_doc()
    print(f'主文档：{m}（{mn}页）')
    print('生成附件...')
    a,an=app_doc()
    print(f'附件包：{a}（{an}页）')
    print('全部完成！')
