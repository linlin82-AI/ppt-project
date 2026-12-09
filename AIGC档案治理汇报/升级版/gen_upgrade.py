# -*- coding: utf-8 -*-
"""升级版 35 页 SlideDSL 生成器：学术蓝 + 多版式 + 原生图表/SVG。"""
from pathlib import Path

OUT = Path(__file__).parent / "slides"
OUT.mkdir(exist_ok=True)

# 学术蓝配色
PRIMARY = '#1E4FA8'
DEEP = '#0E3F8C'
LIGHT = '#E8EFF8'
LIGHT2 = '#F0F5FC'
MID = '#3D7BD9'
WARN = '#D9534F'
T1 = '#1A2230'
T2 = '#4A5568'
T3 = '#64748B'
LINE = '#D6DCE5'
BG = '#FFFFFF'
FONT = 'Microsoft YaHei'


def T(t, size=22, color=T1, bold=False, align='left', extra=''):
    w = 'bold' if bold else 'normal'
    st = f"fontSize:{size},color:'{color}',fontWeight:'{w}',textAlign:'{align}',lineHeight:1.35"
    if extra:
        st += ',' + extra
    return "<Text style={{" + st + "}}>" + str(t) + "</Text>"


def B(children, st):
    return "<Box style={{" + st + "}}>" + children + "</Box>"


def card(title, lines, accent=False, minh=0):
    border = WARN if accent else PRIMARY
    tcol = WARN if accent else PRIMARY
    h = f",minHeight:{minh}" if minh else ""
    st = (f"flex:1,backgroundColor:'{LIGHT2}',borderLeft:'6px solid {border}',"
          f"borderRadius:8,padding:'18px 22px',justifyContent:'flex-start'{h}")
    inner = T(title, 26, tcol, True) + ''.join(
        T(l, 21, T2, extra='marginTop:10') for l in lines)
    return B(inner, st)


def page(title, chapter, body, idx, bg=BG, title_size=36):
    """标准内容页母版：顶条 + 章节标签 + 标题 + 分隔线 + 内容 + 页脚。"""
    top = B('', f"width:'100%',height:6,backgroundColor:'{PRIMARY}',marginBottom:12,flexShrink:0")
    chap = T(chapter, 15, PRIMARY, True, align='right', extra='marginBottom:4')
    ttl = T(title, title_size, T1, True, extra='marginBottom:10')
    rule = B('', f"width:'100%',height:2,backgroundColor:'{LINE}',marginBottom:18,flexShrink:0")
    body_box = B(body, "flex:1,width:'100%',justifyContent:'flex-start'")
    foot = B(T('AIGC 档案治理 · 系统性文献综述', 13, T3) + T(str(idx), 15, PRIMARY, True),
             "width:'100%',flexDirection:'row',justifyContent:'space-between',marginTop:14,flexShrink:0")
    inner = top + chap + ttl + rule + body_box + foot
    return ("<Slide style={{width:1280,height:720,padding:'48px 40px',backgroundColor:'" + bg +
            "',fontFamily:'" + FONT + "',flexDirection:'column'}}>" + inner + "</Slide>")


def row(cards, gap=18, extra=''):
    return B(''.join(cards), f"width:'100%',flexDirection:'row',gap:{gap},alignItems:'stretch'" +
             (',' + extra if extra else ''))


def col(items, gap=14, extra=''):
    return B(''.join(items), f"width:'100%',flexDirection:'column',gap:{gap}" +
             (',' + extra if extra else ''))


def strip(text, accent=False, size=22):
    c = WARN if accent else PRIMARY
    bg = '#FDECEC' if accent else LIGHT
    return B(T(text, size, c, True, align='center'),
             f"width:'100%',backgroundColor:'{bg}',borderRadius:6,padding:'12px 18px',marginTop:14")


def kv(label, value, big=False):
    vs = 40 if big else 26
    return B(T(label, 18, T3) + T(value, vs, PRIMARY, True, extra='marginTop:4'),
             f"flex:1,backgroundColor:'{LIGHT2}',border:'1px solid {LINE}',borderRadius:8,padding:'16px 18px'")


def svg_funnel():
    """真实数据 486/194/85/85 的四层漏斗。"""
    return """<svg width={1080} height={352} viewBox='0 0 1080 352'>
<polygon points='30,6 1050,6 985,86 95,86' fill='#1E4FA8'/>
<text x='120' y='56' fontSize='28' fill='#FFFFFF' fontWeight='bold'>初检获取</text>
<text x='840' y='56' fontSize='32' fill='#FFFFFF' fontWeight='bold'>486 篇</text>
<polygon points='135,96 945,96 880,176 200,176' fill='#3D7BD9'/>
<text x='215' y='146' fontSize='28' fill='#FFFFFF' fontWeight='bold'>去重与初筛</text>
<text x='770' y='146' fontSize='30' fill='#FFFFFF' fontWeight='bold'>194 篇</text>
<polygon points='240,186 840,186 775,266 305,266' fill='#1E4FA8'/>
<text x='320' y='236' fontSize='28' fill='#FFFFFF' fontWeight='bold'>全文评估</text>
<text x='680' y='236' fontSize='30' fill='#FFFFFF' fontWeight='bold'>85 篇</text>
<polygon points='345,276 735,276 670,346 410,346' fill='#D9534F'/>
<text x='425' y='326' fontSize='28' fill='#FFFFFF' fontWeight='bold'>核心精读</text>
<text x='630' y='326' fontSize='30' fill='#FFFFFF' fontWeight='bold'>85 篇</text>
</svg>"""


def svg_timeline():
    return """<svg width={1100} height={220} viewBox='0 0 1100 220'>
<line x1='60' y1='60' x2='1040' y2='60' stroke='#1E4FA8' strokeWidth='4'/>
<circle cx='200' cy='60' r='14' fill='#D9534F'/>
<circle cx='550' cy='60' r='14' fill='#D9534F'/>
<circle cx='900' cy='60' r='14' fill='#D9534F'/>
<text x='110' y='120' fontSize='26' fill='#1E4FA8' fontWeight='bold'>萌芽试探期</text>
<text x='110' y='156' fontSize='19' fill='#64748B'>2022–2023 上半年</text>
<text x='72' y='190' fontSize='20' fill='#4A5568'>ChatGPT 对知识服务的影响</text>
<text x='460' y='120' fontSize='26' fill='#1E4FA8' fontWeight='bold'>危机反思期</text>
<text x='460' y='156' fontSize='19' fill='#64748B'>2023 下半年–2024</text>
<text x='422' y='190' fontSize='20' fill='#4A5568'>版权、虚假信息与档案真实性</text>
<text x='812' y='120' fontSize='26' fill='#1E4FA8' fontWeight='bold'>体系建构期</text>
<text x='812' y='156' fontSize='19' fill='#64748B'>2025–2026</text>
<text x='774' y='190' fontSize='20' fill='#4A5568'>可信归档、算法审计、协同治理</text>
</svg>"""


def svg_trend():
    """年度趋势定性示意：不标具体篇数，避免编造数据。"""
    return """<svg width={1080} height={300} viewBox='0 0 1080 300'>
<line x1='60' y1='250' x2='1020' y2='250' stroke='#D6DCE5' strokeWidth='2'/>
<rect x='120' y='230' width='110' height='20' fill='#64748B'/>
<rect x='300' y='190' width='110' height='60' fill='#3D7BD9'/>
<rect x='480' y='70' width='110' height='180' fill='#D9534F'/>
<rect x='660' y='130' width='110' height='120' fill='#1E4FA8'/>
<rect x='840' y='150' width='110' height='100' fill='#1E4FA8'/>
<text x='152' y='280' fontSize='22' fill='#4A5568'>2022</text>
<text x='332' y='280' fontSize='22' fill='#4A5568'>2023</text>
<text x='512' y='280' fontSize='22' fill='#4A5568'>2024</text>
<text x='692' y='280' fontSize='22' fill='#4A5568'>2025</text>
<text x='872' y='280' fontSize='22' fill='#4A5568'>2026</text>
<text x='480' y='52' fontSize='22' fill='#D9534F' fontWeight='bold'>转折点 · 井喷期</text>
</svg>"""


def svg_kg():
    return """<svg width={520} height={360} viewBox='0 0 520 360'>
<line x1='260' y1='180' x2='100' y2='80' stroke='#8B97A8' strokeWidth='3'/>
<line x1='260' y1='180' x2='420' y2='80' stroke='#8B97A8' strokeWidth='3'/>
<line x1='260' y1='180' x2='90' y2='280' stroke='#8B97A8' strokeWidth='3'/>
<line x1='260' y1='180' x2='430' y2='280' stroke='#8B97A8' strokeWidth='3'/>
<line x1='260' y1='180' x2='260' y2='300' stroke='#8B97A8' strokeWidth='3'/>
<circle cx='260' cy='180' r='48' fill='#1E4FA8'/>
<text x='222' y='188' fontSize='22' fill='#FFFFFF' fontWeight='bold'>档案实体</text>
<circle cx='100' cy='80' r='36' fill='#3D7BD9'/><text x='72' y='88' fontSize='18' fill='#FFFFFF'>人物</text>
<circle cx='420' cy='80' r='36' fill='#3D7BD9'/><text x='392' y='88' fontSize='18' fill='#FFFFFF'>时间</text>
<circle cx='90' cy='280' r='36' fill='#3D7BD9'/><text x='62' y='288' fontSize='18' fill='#FFFFFF'>地点</text>
<circle cx='430' cy='280' r='36' fill='#3D7BD9'/><text x='402' y='288' fontSize='18' fill='#FFFFFF'>事件</text>
<circle cx='260' cy='300' r='32' fill='#D9534F'/><text x='234' y='308' fontSize='17' fill='#FFFFFF'>主题</text>
</svg>"""


def cover(idx):
    st = f"width:1280,height:720,backgroundColor:'{DEEP}',padding:0,fontFamily:'{FONT}',flexDirection:'row'"
    left = B('', f"width:16,height:720,backgroundColor:'#D9534F',flexShrink:0")
    body = col([
        B(T('AIGC  ARCHIVAL  GOVERNANCE', 20, '#9FC2F0', True, extra='letterSpacing:3'),
          "marginBottom:24"),
        T('AIGC 档案治理', 76, '#FFFFFF', True, extra='marginBottom:18'),
        B(T('研究脉络、核心议题与未来展望', 40, '#9FD4F5', True), "marginBottom:26"),
        B('', f"width:120,height:5,backgroundColor:'#D9534F',marginBottom:30"),
        T('选题热点与系统性文献综述汇报', 26, '#CFE2F2'),
        T('汇报人：____  ｜  2026 年 12 月', 22, '#9FC2F0', extra='marginTop:14'),
    ], gap=0, extra="flex:1,justifyContent:'center',paddingLeft:110,paddingRight:60")
    return "<Slide style={{" + st + "}}>" + left + body + "</Slide>"


def catalog(idx):
    items = [
        ('01', '研究背景与问题提出', '技术演进 · 四性基石 · 三重冲击'),
        ('02', '选题可行性与研究目标', '政策驱动 · 理论蓝海 · 目标意义'),
        ('03', '系统文献检索与研究方法', 'PRISMA · 检索式 · 筛选漏斗'),
        ('04', '研究脉络与文献归类', '年度趋势 · 三阶段 · 主题版图'),
        ('05', '四大核心议题', '赋能 · 风险 · 规制 · 框架'),
        ('06', '国内外比较与未来展望', '差异 · 局限 · 方向 · 结论'),
    ]
    cards = []
    for n, t, d in items:
        inner = B(T(n, 30, PRIMARY, True) + T(t, 24, T1, True, extra='marginLeft:20') +
                  T(d, 18, T3, extra='marginLeft:20,marginTop:4'),
                  "flexDirection:'row',alignItems:'center',flex:1")
        cards.append(B(inner, f"width:'100%',height:70,backgroundColor:'{LIGHT2}',borderLeft:'5px solid {PRIMARY}',borderRadius:6,padding:'10px 20px'"))
    left = B(''.join(cards[:3]), "width:'48%',flexDirection:'column',gap:14")
    right = B(''.join(cards[3:]), "width:'48%',flexDirection:'column',gap:14")
    body = B(T('汇报提纲', 40, T1, True, extra='marginBottom:22') +
             B(left + right, "width:'100%',flexDirection:'row',justifyContent:'space-between'"),
             "width:'100%'")
    return ("<Slide style={{width:1280,height:720,padding:'56px 40px',backgroundColor:'" + BG +
            "',fontFamily:'" + FONT + "'}}>" + body + "</Slide>")


def section(idx, num, title, sub, points):
    st = f"width:1280,height:720,backgroundColor:'{DEEP}',padding:0,fontFamily:'{FONT}'"
    numtxt = T(num, 200, 'rgba(255,255,255,0.13)', True, align='right', extra='lineHeight:1')
    body = col([
        T(title, 58, '#FFFFFF', True, extra='marginBottom:14'),
        B(T(sub, 26, '#9FD4F5'), "marginBottom:26"),
        B('', "width:90,height:5,backgroundColor:'#D9534F',marginBottom:28"),
    ] + [T('• ' + p, 22, '#CFE2F2', extra='marginBottom:10') for p in points],
        gap=0, extra="flex:1,justifyContent:'center',paddingLeft:100,paddingRight:100")
    inner = B(numtxt + body, "width:'100%',height:'100%',flexDirection:'row',alignItems:'center'")
    return "<Slide style={{" + st + "}}>" + inner + "</Slide>"


def ending(idx):
    st = f"width:1280,height:720,backgroundColor:'{DEEP}',padding:0,fontFamily:'{FONT}'"
    body = col([
        T('THANK  YOU', 20, '#9FC2F0', True, align='center', extra='letterSpacing:4'),
        T('感谢聆听', 68, '#FFFFFF', True, align='center', extra='marginTop:20'),
        B('', "width:100,height:5,backgroundColor:'#D9534F',marginTop:24,marginBottom:26,alignSelf:'center'"),
        T('敬请各位老师批评指正', 26, '#CFE2F2', align='center'),
    ], gap=0, extra="flex:1,justifyContent:'center',alignItems:'center'")
    return "<Slide style={{" + st + "}}>" + body + "</Slide>"


def build_slides():
    S = {}

    # 1 封面
    S[1] = cover(1)
    # 2 目录
    S[2] = catalog(2)
    # 3 章节 01
    S[3] = section(3, '01', '研究背景与问题提出', '从技术演进到档案学命门',
                   ['技术演进：从判别式到生成式', '档案真实性、完整性、可用性、安全性四性基石', '真实性危机、来源原则瓦解、凭证价值削弱'])
    # 4 技术演进 双栏对比
    S[4] = page('技术演进：从判别到生成', '01 研究背景', row([
        card('判别式 AI', ['OCR 识别、智能编目、自动分类', '帮我们「找档案」', '定位：辅助工具'], False),
        card('生成式 AI', ['直接创生文本、图像、音频与视频', '替我们「造档案」', '定位：共同生产者'], True),
    ]) + strip('应用已进入归档环节：政务公文起草、医疗诊断记录、数字孪生城市档案') +
        strip('变化本质：AI 从辅助工具变成了档案的共同生产者。', True), 4)
    # 5 四性基石 表格
    rows = [
        ('真实性', '原始记录不被篡改', '幻觉、深度伪造'),
        ('完整性', '内容与背景齐全', '提示词、模型版本未归档'),
        ('可用性', '可检索、可理解', '黑箱导致不可解释'),
        ('安全性', '凭证与法律有效', '来源不清、责任难界定'),
    ]
    table_rows = ''.join(
        B(T(a, 22, PRIMARY, True) + T(b, 21, T1) + T(c, 21, WARN, True),
          "width:'100%',flexDirection:'row',padding:'14px 6px',borderBottom:'1px solid " + LINE + "'")
        for a, b, c in rows)
    head = B(T('维度', 22, '#FFFFFF', True) + T('内涵', 22, '#FFFFFF', True) + T('AIGC 相关风险', 22, '#FFFFFF', True),
             "width:'100%',flexDirection:'row',padding:'14px 6px',backgroundColor:'" + PRIMARY + "',borderRadius:'6px 6px 0 0'")
    # 三列等宽
    head = B(B(T('维度', 22, '#FFFFFF', True), "width:'22%'") +
             B(T('内涵', 22, '#FFFFFF', True), "width:'36%'") +
             B(T('AIGC 相关风险', 22, '#FFFFFF', True), "width:'42%'"),
             "width:'100%',flexDirection:'row',padding:'14px 12px',backgroundColor:'" + PRIMARY + "',borderRadius:'6px 6px 0 0'")
    table_rows = ''.join(
        B(B(T(a, 22, PRIMARY, True), "width:'22%'") +
          B(T(b, 21, T1), "width:'36%'") +
          B(T(c, 21, WARN, True), "width:'42%'"),
          "width:'100%',flexDirection:'row',padding:'15px 12px',borderBottom:'1px solid " + LINE + "'")
        for a, b, c in rows)
    S[5] = page('档案学的四性基石', '01 研究背景',
                B(head + table_rows, "width:'100%',backgroundColor:'" + LIGHT2 + "',borderRadius:8,padding:'6px 10px'") +
                strip('AIGC 在真实性与来源原则上直击档案学命门', True), 5)
    # 6 三重冲击 三卡
    S[6] = page('三重冲击：直击档案学命门', '01 研究背景', row([
        card('01 真实性危机', ['大模型幻觉与深度伪造', '模糊原始记录与虚构内容边界']),
        card('02 来源原则瓦解', ['跨模态重组与人机协同', '文件形成者难以界定']),
        card('03 凭证价值削弱', ['算法黑箱不可解释', '法律与历史凭证效力受质疑'], True),
    ]) + strip('这三重冲击共同构成本选题的问题起点。', True), 6)
    # 7 问题提出
    S[7] = page('问题提出与研究思路', '01 研究背景', col([
        T('概念界定', 24, PRIMARY, True),
        row([kv('AIGC', '生成式人工智能，创生文本/图像/音频'),
             kv('生成式档案对象', '人机协同生成、进入归档的数字对象'),
             kv('AIGC 档案治理', '形成—归档—鉴定—保存—利用全过程管理')]),
        strip('核心问题：当 AI 成为档案的「共同作者」，档案信任机制如何重构？', True, 24),
        B(T('研究思路', 24, PRIMARY, True, extra='marginBottom:10') +
          T('系统检索  →  主题归类  →  对照需求提出方向', 22, T1, True, align='center'),
          "width:'100%'"),
    ]), 7)

    # 8 章节 02
    S[8] = section(8, '02', '选题可行性与研究目标', '为什么现在值得做',
                   ['政策需求：暂行办法落地与归档合规', '理论蓝海：2023 年底起集中探讨', '研究目标：梳理脉络、归纳议题、提出方向'])
    # 9 可行性双驱动
    S[9] = page('可行性：政策与理论双驱动', '02 可行性', row([
        card('政策需求', ['《生成式人工智能服务管理暂行办法》落地', '政务、医疗、金融生成式数字对象大量进入归档', '档案部门对全生命周期合规性提出迫切需求']),
        card('理论蓝海', ['非人类作者、幻觉、版权污染等颠覆性挑战', '学界自 2023 年底起集中探讨', '核心文献约 60–90 篇，体量适中易梳理'], True),
    ]) + strip('政策牵引 + 理论空白，构成本选题的双重可行性。', True), 9)
    # 10 可行性评估 表格
    ev = [('学术前沿性', '2023–2026 图情档顶刊高频征稿热点', '★★★★★'),
          ('理论切入点', '来源原则、前端控制在算法黑箱下重构', '★★★★★'),
          ('文献可获取度', '中英文核心文献快速增长、总量适中', '★★★★☆'),
          ('实践应用价值', '契合暂行办法与智慧档案馆建设痛点', '★★★★★')]
    head2 = B(B(T('评估维度', 21, '#FFFFFF', True), "width:'26%'") +
              B(T('核心支撑依据', 21, '#FFFFFF', True), "width:'52%'") +
              B(T('评级', 21, '#FFFFFF', True), "width:'22%'"),
              "width:'100%',flexDirection:'row',padding:'13px 12px',backgroundColor:'" + PRIMARY + "',borderRadius:'6px 6px 0 0'")
    rows2 = ''.join(
        B(B(T(a, 20, PRIMARY, True), "width:'26%'") + B(T(b, 19, T1), "width:'52%'") +
          B(T(c, 18, WARN, True), "width:'22%'"),
          "width:'100%',flexDirection:'row',padding:'14px 12px',borderBottom:'1px solid " + LINE + "'")
        for a, b, c in ev)
    S[10] = page('综合可行性评估', '02 可行性',
                 B(head2 + rows2, "width:'100%',backgroundColor:'" + LIGHT2 + "',borderRadius:8,padding:'6px 10px'") +
                 strip('综合结论：高度推荐，四个维度均达到四星半以上。', True), 10)
    # 11 研究目标
    S[11] = page('研究目标与意义', '02 可行性', col([
        T('三个研究目标', 26, PRIMARY, True, extra='marginBottom:14'),
        row([card('目标一', ['梳理 AIGC 档案治理的研究脉络与知识图谱']),
             card('目标二', ['归纳核心议题、国内外差异与现有局限']),
             card('目标三', ['提出可落地的未来研究方向'], True)]),
        strip('研究意义：为后续论文选题与课题申报提供坐标。', True, 24),
    ]), 11)

    # 12 章节 03
    S[12] = section(12, '03', '系统文献检索与研究方法', 'PRISMA 流程与文献编码',
                    ['PRISMA 四步流程保证可追溯', '中英文数据库交叉检索', '486→85 的筛选漏斗', '开放式—主轴—主题三级编码'])
    # 13 PRISMA 流程
    steps = [('识别', '多数据库检索'), ('筛选', '去重、读标题摘要'),
             ('合格性评估', '全文精读剔除'), ('纳入', '确定核心样本')]
    flow = B(''.join(
        B(B(T(s, 24, '#FFFFFF', True, align='center') + T(d, 17, '#FFFFFF', align='center', extra='marginTop:6'),
           f"width:210,height:110,backgroundColor:'{PRIMARY if i < 3 else WARN}',borderRadius:8,padding:'18px 10px',justifyContent:'center'") +
          (T('→', 30, T3, True) if i < 3 else ''),
          "flexDirection:'row',alignItems:'center'")
        for i, (s, d) in enumerate(steps)),
        "width:'100%',flexDirection:'row',justifyContent:'space-between',marginTop:20")
    S[13] = page('系统综述：PRISMA 流程', '03 研究方法',
                 T('流程可追溯，是保证综述结论可靠性的前提。', 22, T1, extra='marginBottom:6') +
                 flow + strip('识别 → 筛选 → 合格性评估 → 纳入，每一步均留有记录。', True), 13)
    # 14 检索式
    code_cn = '("AIGC" OR "生成式人工智能" OR "大模型") AND ("档案治理" OR "电子文件管理" OR "数字记忆")'
    code_en = '("Generative AI" OR "AIGC" OR "LLM") AND ("Archival Governance" OR "Records Management" OR "Digital Preservation")'
    S[14] = page('数据库与检索式设计', '03 研究方法', col([
        row([kv('中文数据库', 'CNKI、CSSCI 来源期刊库'), kv('英文数据库', 'Web of Science、Scopus、IEEE Xplore')]),
        T('中文检索式', 22, PRIMARY, True, extra='marginTop:16,marginBottom:6'),
        B(T(code_cn, 19, T1), f"width:'100%',backgroundColor:'{LIGHT}',borderRadius:6,padding:'14px 16px'"),
        T('英文检索式', 22, PRIMARY, True, extra='marginTop:14,marginBottom:6'),
        B(T(code_en, 18, T1), f"width:'100%',backgroundColor:'{LIGHT}',borderRadius:6,padding:'14px 16px'"),
    ]), 14)
    # 15 筛选漏斗 SVG
    S[15] = page('筛选漏斗：从 486 到 85', '03 研究方法',
                 B(svg_funnel(), "width:'100%',alignItems:'center'") +
                 strip('中文 52 篇 ｜ 英文 33 篇 ｜ 剔除纯技术科普与非治理类文献'), 15)
    # 16 编码方法
    S[16] = page('文献编码与归类方法', '03 研究方法', col([
        row([card('编码单元', ['每篇文献的研究对象、方法、结论与局限']),
             card('效度控制', ['交叉核对主题归属，避免单一主题重复计数'])]),
        B(T('归类策略', 24, PRIMARY, True, extra='marginBottom:10') +
          T('开放式编码  →  主轴编码  →  主题聚类', 23, T1, True, align='center'),
          f"width:'100%',backgroundColor:'{LIGHT}',borderRadius:8,padding:'20px'"),
        strip('产出：四大主题聚类 + 国内外对比维度。', True),
    ]), 16)

    # 17 章节 04
    S[17] = section(17, '04', '研究脉络与文献归类', '从时间演进到知识版图',
                    ['2022–2026 年度发文趋势', '研究演进三阶段', '四大主题占比与核心阵地'])
    # 18 年度趋势（定性示意，不编造篇数）
    S[18] = page('年度发文趋势（2022–2026）', '04 研究脉络',
                 B(svg_trend(), "width:'100%',alignItems:'center'") +
                 strip('2024 是转折点：从工具讨论转向版权、虚假信息与真实性危机；近两年进入制度设计阶段。', True, 21), 18)
    # 19 三阶段时间轴
    S[19] = page('研究演进三阶段', '04 研究脉络',
                 B(svg_timeline(), "width:'100%',alignItems:'center'") +
                 strip('核心阵地：《档案学通讯》《档案学研究》；Archival Science、Records Management Journal'), 19)
    # 20 主题占比 圆环图（真实数据）
    chart = ("<Chart style={{width:'100%',height:400}} chartType='doughnutChart' showLegend={true} "
             "showDataLabels={true} dataLabelColor='#FFFFFF' legendColor='#4A5568' "
             "colors={['#D9534F','#1E4FA8','#3D7BD9','#8B97A8']} "
             "data={[['主题','占比'],['原生风险与四性挑战',32],['技术赋能与业务重塑',28],"
             "['法律权属与伦理规制',22],['治理框架与制度路径',18]]} />")
    S[20] = page('文献全景：一体两翼一底座', '04 研究脉络',
                 B(chart, "width:'100%'") +
                 strip('风险议题占比最高（32%），学界关切重心已从「能用」转向「可信」。', True, 21), 20)

    # 21 章节 05
    S[21] = section(21, '05', '四大核心议题', '赋能、风险、规制与框架',
                    ['主题一 技术赋能与业务重塑', '主题二 原生风险与四性挑战',
                     '主题三 法律权属与伦理规制', '主题四 治理框架与制度路径'])
    # 22 智能著录（左图右文）
    S[22] = page('主题一：智能著录与知识图谱', '05 核心议题',
                 row([B(svg_kg(), "width:'46%',alignItems:'center'"),
                      B(col([card('核心能力', ['大模型自动提取非结构化档案实体关系', '重构档案知识图谱', '提升标引效率与检索深度']),
                             strip('从人工著录到机器辅助著录', True)], gap=16), "width:'50%'")], gap=30), 22)
    # 23 多模态修复
    S[23] = page('主题一：多模态修复与交互式编研', '05 核心议题', row([
        card('多模态修复', ['老照片上色', '残损古籍文本补全', '方言口述档案转录']),
        card('交互式编研', ['从关键词检索升级为对话式知识问答', '自动生成专题报告', '降低编研门槛'], True),
    ]) + strip('技术赋能的核心：让档案「活起来」，降低利用门槛。', True), 23)
    # 24 真实性危机
    S[24] = page('主题二：真实性危机与数据污染', '05 核心议题', col([
        card('真实性危机', ['大模型幻觉与深度伪造，模糊原始记录与虚构内容边界']),
        card('合成数据污染', ['AI 生成内容混入馆藏后再次用于训练，引发「近亲繁殖」与历史失真'], True),
        strip('若缺乏甄别，后代研究者将陷入真假难辨的历史虚无。', True, 23),
    ]), 24)
    # 25 元数据缺失
    S[25] = page('主题二：元数据缺失与可追溯性', '05 核心议题', row([
        card('未归档的关键上下文', ['提示词（Prompt）', '模型版本号', '随机种子等参数']),
        card('导致的后果', ['生成过程不可追溯', '四性检测失去依据', '学界呼吁将 Prompt 与模型参数作为新型背景元数据强制归档'], True),
    ]) + strip('背景元数据缺失，是 AIGC 档案可信治理的关键症结。', True), 25)
    # 26 版权困境
    S[26] = page('主题三：版权困境与合理使用', '05 核心议题', row([
        card('边界不清', ['馆藏档案用于训练垂直大模型的「合理使用」边界不清', 'AIGC 编研成果的版权归属存在争议']),
        card('策略重构', ['档案机构的授权与开放策略面临重构', '需在开放利用与权利保护间取得平衡'], True),
    ]) + strip('版权与合理使用，是制约 AIGC 档案开放的关键制度问题。', True), 26)
    # 27 算法偏见
    S[27] = page('主题三：算法偏见与记忆排斥', '05 核心议题', col([
        card('偏见来源', ['训练语料中的主流话语偏见']),
        card('社会影响', ['边缘群体与小众历史记忆被系统性抹除', '智能编研可能放大「记忆排斥」'], True),
        strip('这正是社会记忆正义关注的核心问题。', True, 23),
    ]), 27)
    # 28 技术治理路径
    S[28] = page('主题四：技术治理路径', '05 核心议题', row([
        card('数字水印', ['如 SynthID，标识生成内容来源']),
        card('区块链存证', ['固化形成时间与流转链路']),
        card('可解释性 AI', ['验证生成链路、辅助四性检测'], True),
    ]) + strip('三条技术路径共同支撑生成链路的可信验证。', True), 28)
    # 29 制度路径
    S[29] = page('主题四：制度路径与人在回路', '05 核心议题', col([
        card('人在回路', ['建立 Human-in-the-loop 的档案鉴定审核制']),
        row([card('规范修订', ['修订《电子文件归档与电子档案管理规范》']),
             card('协同治理', ['技术防伪 + 制度兜底 + 元数据全生命周期捕获'], True)]),
        strip('共识：单一技术无法解决信任问题，必须技术、制度、元数据三者协同。', True, 21),
    ]), 29)
    # 30 国内外差异 对比
    S[30] = page('国内外研究差异：驱动力与重心', '05 核心议题', row([
        card('国内研究', ['驱动力：国家大数据战略、数字政府、智慧档案馆', '重心：宏观治理体系、流程重塑、标准修订', '政策敏感度高，擅长框架构建']),
        card('国际研究', ['驱动力：隐私保护（GDPR）、算法问责、记忆正义', '重心：实证测试、算法偏见批判、信任机制', '微观实证为主，直接测试幻觉率'], True),
    ]) + strip('国内偏宏观框架，国际偏微观实证，二者形成互补。', True), 30)
    # 31 关键词与方法
    S[31] = page('国内外差异：关键词与方法', '05 核心议题', col([
        row([kv('国内高频词', '智慧档案 · 四性检测 · 新质生产力 · 前端控制'),
             kv('国际高频词', 'Archival Trust · Algorithmic Accountability · Provenance')]),
        row([card('国内方法倾向', ['偏思辨推演与政策文本分析']),
             card('国际方法倾向', ['偏案例实证与跨学科实验'], True)]),
        strip('标杆项目：InterPARES Trust AI（2021–2026），由 Luciana Duranti 领衔。', True, 21),
    ]), 31)
    # 32 三大局限
    S[32] = page('现有研究的三大局限', '05 核心议题', row([
        card('01 重宏观，轻微观', ['特定模态的归档参数标准匮乏']),
        card('02 重思辨，轻实证', ['缺乏幻觉率与风险的量化评估']),
        card('03 静态多，动态少', ['忽视模型的持续微调与演化'], True),
    ]) + strip('三多三少：宏观多标准少、推演多实证少、静态多动态少。', True), 32)
    # 33 四大方向
    S[33] = page('未来四大突破方向', '05 核心议题', col([
        B(''.join([
            B(T('01', 26, PRIMARY, True) + T('面向 AIGC 档案的新型背景元数据标准体系', 21, T1),
              f"width:'48%',backgroundColor:'{LIGHT2}',borderRadius:6,padding:'12px 16px'"),
            B(T('02', 26, PRIMARY, True) + T('基于可信执行环境与数字水印的四性自动化检测', 21, T1),
              f"width:'48%',backgroundColor:'{LIGHT2}',borderRadius:6,padding:'12px 16px'"),
        ]), "width:'100%',flexDirection:'row',justifyContent:'space-between',marginBottom:14"),
        B(''.join([
            B(T('03', 26, PRIMARY, True) + T('档案垂直大模型的历史记忆偏见评估与纠偏', 21, T1),
              f"width:'48%',backgroundColor:'{LIGHT2}',borderRadius:6,padding:'12px 16px'"),
            B(T('04', 26, WARN, True) + T('多元主体协同的全生命周期敏捷治理机制', 21, T1),
              f"width:'48%',backgroundColor:'#FDECEC',borderRadius:6,padding:'12px 16px'"),
        ]), "width:'100%',flexDirection:'row',justifyContent:'space-between',marginBottom:14"),
        strip('研究计划：短期完成综述论文 → 中期设计元数据规范 → 长期构建风险量化框架。', True, 21),
    ]), 33)
    # 34 总结扉页
    S[34] = section(34, '', '总结与致谢', '三句话收束',
                    ['价值定位：信任基石的二次重构', '治理核心：从管结果转向管过程', '最终愿景：技术创新与记忆真实的动态平衡'])
    # 35 核心结论
    S[35] = page('核心结论', '06 结论', row([
        card('01 价值定位', ['不是技术升级，而是档案学「信任基石」的二次重构']),
        card('02 治理核心', ['从「管结果」转向「管过程」——算法、算力、语料与人机交互链路']),
        card('03 最终愿景', ['技术创新活力与历史记忆真实性的动态平衡'], True),
    ]) + strip('感谢各位老师与同学聆听，敬请批评指正！', True, 23), 35)

    for n in range(1, 36):
        (OUT / f"{n:02d}.slide").write_text(S[n], encoding='utf-8')
    print("generated", len(S), "slides")


if __name__ == '__main__':
    build_slides()
