from fpdf import FPDF

class TPDF(FPDF):
    def __init__(self,title):
        super().__init__('L')
        st='/System/Library/Fonts/Supplemental/Songti.ttc'
        ht='/System/Library/Fonts/STHeiti Medium.ttc'
        self.add_font('ST','',st)
        self.add_font('HT','',ht)
        self.t=title
    def footer(self):
        self.set_y(-10); self.set_font('ST','',7); self.cell(0,8,self.t,align='C')

def t1():
    p=TPDF('附件1：逐日计划模板')
    p.alias_nb_pages(); p.set_auto_page_break(auto=False); p.add_page()
    p.set_font('HT','',14); p.cell(0,10,'附件1：六个月逐日计划模板',new_x='LMARGIN',new_y='NEXT')
    p.ln(4)
    p.set_font('ST','',8); p.cell(0,6,'每行一天，建议打印手填或复制到Excel。',new_x='LMARGIN',new_y='NEXT')
    p.ln(3)
    w=[20,50,50,40,25]
    c=['日期','数学任务','408任务','英语任务','复盘笔记']
    p.set_font('ST','',8); p.set_fill_color(220,220,220)
    for i,cc in enumerate(c): p.cell(w[i],8,cc,1,align='C',fill=True)
    p.ln()
    p.set_font('ST','',9)
    ex=[('7/1','三十讲第1讲例题全做','DS第1章视频+选择题','单词200个','概念没搞懂'),
        ('7/2','三十讲第2讲例题','DS第2章选择题','单词200+T1','408错3道'),
        ('7/3','三十讲第3讲','DS第3章习题','阅读复盘','无')]
    for r in ex:
        for i,d in enumerate(r):
            if i<4:
                p.cell(w[i],7,d,1,align='C')
            else:
                p.cell(w[i],7,d,1)
        p.ln()
    p.set_draw_color(150,150,150); p.line(10,p.get_y(),290,p.get_y()); p.ln(2)
    for _ in range(30):
        for i in range(len(c)): p.cell(w[i],7,'',1,align='C')
        p.ln()
    out='/Users/yiweimeng/Desktop/附件1-逐日计划模板.pdf'
    p.output(out); print(f'OK: {out}')

def t2():
    p=TPDF('附件2：数学真题复盘表')
    p.alias_nb_pages(); p.set_auto_page_break(auto=False); p.add_page()
    p.set_font('HT','',14); p.cell(0,10,'附件2：数学真题复盘表',new_x='LMARGIN',new_y='NEXT')
    p.ln(4)
    p.set_font('ST','',8); p.cell(0,6,'错因：计算失误/概念不清/思路不对。回归来源：三十讲/强化/B站。',new_x='LMARGIN',new_y='NEXT')
    p.ln(3)
    w=[15,25,15,28,45,35]
    c=['题号','题型','我答','正确答案','错因','回归来源']
    p.set_font('ST','',8); p.set_fill_color(220,220,220)
    for i,cc in enumerate(c): p.cell(w[i],8,cc,1,align='C',fill=True)
    p.ln()
    p.set_font('ST','',9)
    ex=[('1','极限','A','C','概念：等价无穷小条件','三十讲例3.5'),
        ('3','数列','B','B','正确','无'),
        ('6','线代','D','B','计算：行列式符号','强化P42'),
        ('9','概率','C','A','思路：分布函数理解','B站专题'),
        ('12','概率','C','C','正确','无'),
        ('18','证明','3分','6分','思路：第二问没思路','B站你的葫芦')]
    for r in ex:
        for i,d in enumerate(r): p.cell(w[i],7,d,1,align='C')
        p.ln()
    p.set_draw_color(150,150,150); p.line(10,p.get_y(),290,p.get_y()); p.ln(2)
    for _ in range(33):
        for i in range(len(c)): p.cell(w[i],7,'',1,align='C')
        p.ln()
    out='/Users/yiweimeng/Desktop/附件2-数学真题复盘表.pdf'
    p.output(out); print(f'OK: {out}')

def t3():
    p=TPDF('附件3：英语阅读复盘表')
    p.alias_nb_pages(); p.set_auto_page_break(auto=False); p.add_page()
    p.set_font('HT','',14); p.cell(0,10,'附件3：英语阅读复盘表',new_x='LMARGIN',new_y='NEXT')
    p.ln(4)
    p.set_font('ST','',8); p.cell(0,6,'错因：词汇不认识/定位错误/逻辑反向/主旨偏差。生词摘录下来反复背。',new_x='LMARGIN',new_y='NEXT')
    p.ln(3)
    w=[30,15,20,45,55]
    c=['年份/Text','正确率','错题编号','错因分类','生词摘录']
    p.set_font('ST','',8); p.set_fill_color(220,220,220)
    for i,cc in enumerate(c): p.cell(w[i],8,cc,1,align='C',fill=True)
    p.ln()
    p.set_font('ST','',9)
    ex=[('2020 T1','4/5','Q3','定位错误：题干关键词没找准','alleviate 减轻 v.'),
        ('2020 T2','3/5','Q2,Q4','逻辑反向：作者反对看成支持','skeptical 怀疑 adj.'),
        ('2020 T3','5/5','无','正确','comprehensive 全面 adj.'),
        ('2021 T1','3/5','Q3,Q5','主旨偏差','narrative 叙述 n.'),
        ('2021 T2','4/5','Q2','定位错误','implicit 含蓄 adj.'),
        ('2021 T3','5/5','无','正确','paradigm 范式 n.')]
    for r in ex:
        for i,d in enumerate(r): p.cell(w[i],7,d,1,align='C')
        p.ln()
    p.set_draw_color(150,150,150); p.line(10,p.get_y(),290,p.get_y()); p.ln(2)
    for _ in range(33):
        for i in range(len(c)): p.cell(w[i],7,'',1,align='C')
        p.ln()
    out='/Users/yiweimeng/Desktop/附件3-英语阅读复盘表.pdf'
    p.output(out); print(f'OK: {out}')

t1(); t2(); t3()
print('全部完成')
