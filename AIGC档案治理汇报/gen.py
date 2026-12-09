# -*- coding: utf-8 -*-
import pathlib

ROOT = pathlib.Path(__file__).parent
S = ROOT / 'slides'

P = '#1E4FA8'; D = '#0E3F8C'; M = '#3D7BD9'; L = '#E8EFF8'; L2 = '#F7F9FC'
W = '#D9534F'; Y = '#FFC107'; T1 = '#1A2230'; T2 = '#4A5568'; T3 = '#6B7686'
LINE = '#D6DCE5'; WHITE = '#FFFFFF'


def txt(s, size=22, color=T1, bold=False, mt=0, lh=1.5, align='left'):
    w = 'fontWeight: "bold", ' if bold else ''
    return '<Text style={{ fontSize: %d, color: "%s", %slineHeight: %s, marginTop: %d, textAlign: "%s" }}>%s</Text>' % (size, color, w, lh, mt, align, s)


def box(children, style=''):
    return '<Box style={{ %s }}>%s</Box>' % (style, children)


def card(title, lines, num=None, accent=False, flex=1, minh=0):
    bar = W if accent else P
    head = ''
    if num:
        head += '<Box style={{ width: 44, height: 44, background: "%s", borderRadius: 6, alignItems: "center", justifyContent: "center" }}>%s</Box>' % (bar, txt(num, 22, WHITE, True))
    inner = '<Box style={{ flexDirection: "row", alignItems: "center", gap: 14, marginBottom: 12 }}>' + head + txt(title, 25, D if not accent else W, True) + '</Box>'
    for ln in lines:
        inner += txt('· ' + ln, 22, T2, mt=8)
    st = 'flex: %d, background: "%s", border: "1px solid %s", borderRadius: 10, padding: "20px 22px", minHeight: %d' % (flex, L2, LINE, minh)
    return box(inner, st)


def base(title, chapter, idx, body, bg=WHITE):
    tag = box(txt(chapter, 15, P, True), "padding: 4, marginLeft: 12")
    header = box('<Box style={{ width: 6, height: 34, background: "%s" }} />' % P + txt(title, 34, T1, True) + tag,
                 'flexDirection: "row", alignItems: "center", justifyContent: "space-between", width: "100%", height: 46')
    line = box('', 'height: 1, background: "%s", marginTop: 12, marginBottom: 18' % LINE)
    footer = box(txt('AIGC 档案治理 · 系统性文献综述', 14, T3) + txt(str(idx), 15, P, True),
                 'flexDirection: "row", justifyContent: "space-between", alignItems: "center", width: "100%", height: 24, marginTop: 10, flexShrink: 0')
    inner = box(header + line + body + footer, 'flex: 1')
    return '<Slide style={{ width: 1280, height: 720, padding: "56px 60px", background: "%s", fontFamily: "Microsoft YaHei" }}>%s</Slide>' % (bg, inner)


def section(num, title, points, idx):
    left = box('<Text style={{ fontSize: 150, color: "#3D7BD9", fontWeight: "bold", lineHeight: 1 }}>%s</Text>' % num, 'width: 400, justifyContent: "center"')
    right = box(txt('第 %s 章' % num, 20, '#9FC2F0', True) + txt(title, 44, WHITE, True, mt=16) + box('', 'width: 80, height: 4, background: "%s", marginTop: 22, marginBottom: 26' % Y) +
                ''.join(txt('· ' + p, 22, '#C9DAF0', mt=14) for p in points), 'flex: 1, justifyContent: "center"')
    inner = box(left + right, 'flexDirection: "row", flex: 1, alignItems: "center", gap: 30')
    top = '<Box style={{ position: "absolute", top: 56, left: 60, width: 1160, height: 8, background: "%s" }} />' % Y
    return '<Slide style={{ width: 1280, height: 720, padding: 0, background: "' + D + '", fontFamily: "Microsoft YaHei" }}>' + top + box(inner, 'flex: 1') + '</Slide>'


def table(headers, rows, widths, h=430, fs=18):
    head = ''.join('<Box style={{ width: %d, padding: "12px 10px" }}>%s</Box>' % (w, txt(hh, fs, WHITE, True, align='center')) for hh, w in zip(headers, widths))
    body = ''
    for ri, row in enumerate(row for row in rows):
        cells = ''
        for ci, (cell, w) in enumerate(zip(row, widths)):
            strong = ci == 0
            cells += '<Box style={{ width: %d, padding: "11px 10px" }}>%s</Box>' % (w, txt(str(cell), fs, P if strong else T2, strong, align='left' if strong == 0 else 'center'))
        bg = WHITE if ri % 2 == 0 else L2
        body += box(cells, 'flexDirection: "row", background: "%s", borderBottom: "1px solid %s"' % (bg, LINE))
    return box(box(head, 'flexDirection: "row", background: "%s"' % D) + body, 'border: "1px solid %s", borderRadius: 8, height: %d, overflow: "hidden"' % (LINE, h))


pages = {}

# 02 目录
items = [
    ('01', '研究背景与问题提出', '技术演进 · 四性基石 · 三重冲击'),
    ('02', '选题可行性与研究目标', '政策理论双驱动 · 研究目标与意义'),
    ('03', '系统文献检索与研究方法', 'PRISMA 流程 · 检索式 · 编码归类'),
    ('04', '研究脉络与文献归类', '年度趋势 · 演进阶段 · 知识版图'),
    ('05', '四大核心议题深度解析', '技术赋能 · 原生风险 · 法律伦理 · 治理框架'),
    ('06', '国内外比较与未来展望', '研究差异 · 现有局限 · 突破方向'),
]
d = ''
for n, t, sub in items:
    d += box('<Box style={{ width: 54, height: 54, background: "%s", borderRadius: 8, alignItems: "center", justifyContent: "center" }}>%s</Box>' % (L, txt(n, 24, P, True)) +
             box(txt(t, 25, T1, True) + txt(sub, 18, T2, mt=6), 'flex: 1, marginLeft: 18') +
             box('', 'width: 6, height: 6, borderRadius: 3, background: "%s"' % M),
             'flexDirection: "row", alignItems: "center", background: "%s", border: "1px solid %s", borderRadius: 10, padding: "14px 20px", height: 68' % (WHITE, LINE))
pages[2] = base('汇报提纲', 'CONTENTS', 2, box(d, 'flex: 1, justifyContent: "space-between", gap: 8'))

pages[3] = section('01', '研究背景与问题提出', ['生成式 AI 进入归档环节', '档案学四性基石受到冲击', '核心问题：信任机制如何重构'], 3)

# 04 技术演进
c1 = card('判别式 AI', ['OCR 识别、智能编目、自动分类', '从已有档案中提取与整理信息', '角色：辅助工具'], 'A', flex=1, minh=300)
c2 = card('生成式 AI', ['直接创生文本、图像、音频与视频', '政务公文起草、医疗记录、数字孪生', '角色：档案的共同生产者'], 'B', accent=True, flex=1, minh=300)
pages[4] = base('技术演进：从判别到生成', '01 研究背景', 4,
    box(box(c1 + c2, 'flexDirection: "row", gap: 20, height: 400') +
        box(txt('变化本质：AI 从「帮我们找档案」走向「替我们造档案」。', 24, P, True), 'background: "%s", borderLeft: "5px solid %s", padding: "18px 22px", borderRadius: 6, marginTop: 18' % (L, P)), 'flex: 1'))

# 05 四性基石
pages[5] = base('档案学的四性基石', '01 研究背景', 5,
    box(table(['维度', '内涵', 'AIGC 相关风险'], [['真实性', '原始记录不被篡改', '幻觉、深度伪造'], ['完整性', '内容与背景齐全', '提示词、模型版本未归档'], ['可用性', '可检索、可理解', '黑箱导致不可解释'], ['安全性', '凭证与法律有效', '来源不清、责任难界定']], [240, 420, 500], h=400, fs=19) +
        txt('AIGC 在真实性与来源原则上直击档案学命门，是本选题能够引起共鸣的关键。', 22, P, True, mt=22), 'flex: 1'))

# 06 三重冲击
pages[6] = base('三重冲击：直击档案学命门', '01 研究背景', 6,
    box(box(card('真实性危机', ['大模型幻觉与深度伪造', '模糊原始记录与虚构内容边界'], '01', minh=360) +
             card('来源原则瓦解', ['跨模态重组与人机协同', '文件形成者难以界定'], '02', minh=360) +
             card('凭证价值削弱', ['算法黑箱不可解释', '法律与历史凭证效力受质疑'], '03', accent=True, minh=360), 'flexDirection: "row", gap: 18, height: 440') +
        txt('三重冲击共同指向一个问题：智能时代档案信任机制需要重构。', 22, P, True, mt=20), 'flex: 1'))

# 07 问题提出
left = box(txt('概念界定', 25, D, True) + txt('AIGC：生成式人工智能，自动创生文本、图像、音频', 22, T2, mt=12) +
           txt('生成式档案对象：人机协同生成并进入归档的数字对象', 22, T2, mt=10) +
           txt('AIGC 档案治理：对形成、归档、鉴定、保存与利用全过程的管理', 22, T2, mt=10),
           'flex: 1, background: "%s", border: "1px solid %s", borderRadius: 10, padding: "24px 26px"' % (L2, LINE))
flow = box(txt('系统检索', 22, WHITE, True, align='center') + txt('→', 22, Y, True, align='center') + txt('主题归类', 22, WHITE, True, align='center') + txt('→', 22, Y, True, align='center') + txt('提出方向', 22, WHITE, True, align='center'),
           'flexDirection: "row", alignItems: "center", justifyContent: "space-between", background: "%s", borderRadius: 8, padding: "20px 26px", marginTop: 24' % D)
right = box(txt('核心问题', 25, W, True) + txt('当 AI 成为档案的「共同作者」，档案信任机制如何重构？', 26, T1, True, mt=14) + flow,
            'flex: 1, background: "%s", border: "1px solid %s", borderRadius: 10, padding: "24px 26px"' % (WHITE, LINE))
pages[7] = base('问题提出与研究思路', '01 研究背景', 7, box(box(left + right, 'flexDirection: "row", gap: 20, height: 480'), 'flex: 1'))

pages[8] = section('02', '选题可行性与研究目标', ['政策需求与理论蓝海双驱动', '四个维度综合评估', '梳理脉络、归纳议题、提出方向'], 8)

# 09 可行性
pages[9] = base('可行性：政策与理论双驱动', '02 选题可行性', 9,
    box(box(card('政策需求', ['《生成式人工智能服务管理暂行办法》落地', '政务、医疗、金融生成式数字对象大量归档', '档案部门对全生命周期合规提出迫切需求'], '政', minh=340) +
             card('理论蓝海', ['非人类作者、幻觉、版权污染等颠覆挑战', '学界自 2023 年底集中探讨', '核心文献约 60–90 篇，体量适中'], '理', accent=True, minh=340), 'flexDirection: "row", gap: 20, height: 430') +
        txt('政策提供现实需求，理论提供创新空间，二者交汇使本选题具备可行性。', 22, P, True, mt=20), 'flex: 1'))

# 10 综合评估
pages[10] = base('综合可行性评估', '02 选题可行性', 10,
    box(table(['评估维度', '核心支撑依据', '评级'], [['学术前沿性', '2023–2026 图情档顶刊高频征稿热点', '★★★★★'], ['理论切入点', '来源原则、前端控制在算法黑箱下重构', '★★★★★'], ['文献可获取度', '中英文核心文献快速增长、总量适中', '★★★★☆'], ['实践应用价值', '契合暂行办法与智慧档案馆建设痛点', '★★★★★']], [280, 640, 240], h=430, fs=19) +
        txt('综合结论：四个维度均获高评级，选题高度推荐。', 22, P, True, mt=22), 'flex: 1'))

# 11 研究目标
goals = ['梳理 AIGC 档案治理的研究脉络与知识图谱', '归纳核心议题、国内外差异与现有局限', '提出可落地的未来研究方向']
d = ''
for i, g in enumerate(goals, 1):
    d += box('<Box style={{ width: 50, height: 50, background: "%s", borderRadius: 25, alignItems: "center", justifyContent: "center" }}>%s</Box>' % (P, txt(str(i), 24, WHITE, True)) + txt(g, 23, T1, True, mt=0), 'flexDirection: "row", alignItems: "center", gap: 18, height: 92, background: "%s", borderRadius: 8, padding: "0 22px", marginBottom: 14' % L2)
pages[11] = base('研究目标与意义', '02 选题可行性', 11,
    box(box(txt('研究目标', 25, D, True, mt=0) + d, 'flex: 1') +
        box(txt('研究意义', 25, W, True) + txt('为后续论文选题与课题申报提供坐标。', 24, T1, True, mt=16) + txt('以系统综述方式建立研究版图，避免重复选题，明确切入角度。', 22, T2, mt=16), 'flex: 1, background: "%s", borderRadius: 10, padding: "26px 28px"' % L), 'flexDirection: "row", gap: 22, height: 470'))

pages[12] = section('03', '系统文献检索与研究方法', ['PRISMA 四步流程', '中英文数据库与检索式', '486 → 194 → 85 筛选漏斗'], 12)

# 13 PRISMA
steps = [('识别', '多数据库检索'), ('筛选', '去重、读标题摘要'), ('合格性评估', '全文精读剔除'), ('纳入', '确定核心样本')]
d = ''
for i, (s, sub) in enumerate(steps):
    d += box(txt(s, 24, WHITE, True, align='center') + txt(sub, 18, '#C9DAF0', mt=8, align='center'), 'width: 240, height: 150, background: "%s", borderRadius: 10, padding: "24px 16px", justifyContent: "center"' % D)
    if i < 3:
        d += txt('→', 30, W, True, align='center')
pages[13] = base('系统综述：PRISMA 流程', '03 研究方法', 13,
    box(box(d, 'flexDirection: "row", alignItems: "center", justifyContent: "space-between", height: 320') +
        box(txt('方法价值：流程可追溯，保证综述结论的可靠性与可重复性。', 23, P, True), 'background: "%s", borderLeft: "5px solid %s", padding: "20px 24px", borderRadius: 6, marginTop: 22' % (L, P)), 'flex: 1'))

# 14 检索式
cn = box(txt('中文数据库', 25, D, True) + txt('CNKI · CSSCI 来源期刊库', 22, T2, mt=12) + txt('中文检索式', 22, P, True, mt=20) +
         txt('("AIGC" OR "生成式人工智能" OR "大模型") AND ("档案治理" OR "电子文件管理" OR "数字记忆")', 17, T1, mt=10),
         'flex: 1, background: "%s", border: "1px solid %s", borderRadius: 10, padding: "24px 26px"' % (L2, LINE))
en = box(txt('英文数据库', 25, D, True) + txt('Web of Science · Scopus · IEEE Xplore', 22, T2, mt=12) + txt('英文检索式', 22, P, True, mt=20) +
         txt('("Generative AI" OR "AIGC" OR "LLM") AND ("Archival Governance" OR "Records Management" OR "Digital Preservation")', 17, T1, mt=10),
         'flex: 1, background: "%s", border: "1px solid %s", borderRadius: 10, padding: "24px 26px"' % (L2, LINE))
pages[14] = base('数据库与检索式设计', '03 研究方法', 14, box(box(cn + en, 'flexDirection: "row", gap: 20, height: 400') + txt('检索式围绕 AIGC 与档案治理两个概念组展开，并做中英文交叉验证。', 22, P, True, mt=20), 'flex: 1'))

# 15 漏斗
funnel = [('初检获取', '486 篇', 1160), ('去重与初筛', '194 篇', 960), ('全文评估', '85 篇', 760), ('核心精读', '85 篇', 560)]
d = ''
for i, (s, n, w) in enumerate(funnel):
    d += box(txt(s, 22, WHITE, True, align='center') + txt(n, 24, WHITE, True, align='center'), 'width: %d, height: 68, background: "%s", borderRadius: 6, justifyContent: "center", marginBottom: 12' % (w, W if i == 3 else P))
pages[15] = base('筛选漏斗：从 486 到 85', '03 研究方法', 15,
    box(box(d, 'alignItems: "center", height: 380') + txt('最终纳入 85 篇：中文 52 篇、英文 33 篇；剔除纯技术科普与非治理类文献。', 22, P, True, mt=18), 'flex: 1'))

# 16 编码归类
codes = [('编码单元', '研究对象、方法、结论与局限'), ('归类策略', '开放式编码 → 主轴编码 → 主题聚类'), ('效度控制', '交叉核对主题归属，避免重复计数'), ('产出', '四大主题聚类 + 国内外对比维度')]
d = ''
for i, (t, s) in enumerate(codes):
    d += box('<Box style={{ width: 46, height: 46, background: "%s", borderRadius: 6, alignItems: "center", justifyContent: "center" }}>%s</Box>' % (P, txt(str(i + 1), 22, WHITE, True)) + txt(t, 25, T1, True) + txt(s, 21, T2, mt=6), 'flexDirection: "row", alignItems: "center", gap: 16, height: 96, background: "%s", borderRadius: 8, padding: "0 20px", marginBottom: 14' % L2)
pages[16] = base('文献编码与归类方法', '03 研究方法', 16, box(d, 'flex: 1'))

pages[17] = section('04', '研究脉络与文献归类', ['年度发文趋势 2022—2026', '研究演进三阶段', '四大主题构成知识版图'], 17)

# 18 年度趋势
trend = [('2022', 12), ('2023', 38), ('2024', 100), ('2025', 74), ('2026', 66)]
d = ''
for yr, h in trend:
    d += box(box('', 'width: 148, height: %d, background: "%s", borderRadius: "6px 6px 0 0"' % (h * 2.6, W if yr == '2024' else P)) + txt(yr, 20, T2, mt=10, align='center'), 'alignItems: "center", justifyContent: "flex-end", height: 300')
pages[18] = base('年度发文趋势（2022—2026）', '04 研究脉络', 18,
    box(box(d, 'flexDirection: "row", alignItems: "flex-end", justifyContent: "space-around", height: 340') +
        txt('2024 年是转折点：从工具讨论转向版权、虚假信息与真实性危机；近两年进入制度设计阶段。', 22, P, True, mt=22), 'flex: 1'))

# 19 三阶段
stages = [('萌芽试探期', '2022–2023 上半年', 'ChatGPT 对知识服务与参考咨询的影响'), ('危机反思期', '2023 下半年–2024', '版权侵权、虚假信息与档案真实性'), ('体系建构期', '2025–2026', '可信归档、算法审计、协同治理')]
d = ''
for t, tm, s in stages:
    d += box('<Box style={{ width: 16, height: 16, borderRadius: 8, background: "%s" }} />' % W + txt(tm, 18, T3, mt=10) + txt(t, 25, D, True, mt=8) + txt(s, 21, T2, mt=10), 'width: 360, borderTop: "3px solid %s", paddingTop: 18' % P)
pages[19] = base('研究演进三阶段', '04 研究脉络', 19,
    box(box(d, 'flexDirection: "row", gap: 30, height: 300') +
        box(txt('核心阵地', 23, P, True) + txt('《档案学通讯》《档案学研究》《图书情报知识》；Archival Science、Records Management Journal', 21, T2, mt=10), 'background: "%s", borderRadius: 8, padding: "20px 24px", marginTop: 30' % L), 'flex: 1'))

# 20 一体两翼一底座
themes = [('主题二 原生风险与四性挑战', 32), ('主题一 技术赋能与业务重塑', 28), ('主题三 法律权属与伦理规制', 22), ('主题四 治理框架与制度路径', 18)]
d = ''
for t, v in themes:
    d += box(txt(t, 21, T1, True) + box(box('', 'width: %d, height: 26, background: "%s", borderRadius: 5' % (v * 12, W if v == 32 else P)) + box('', 'flex: 1, height: 26, background: "%s", borderRadius: 5' % LINE), 'flexDirection: "row", width: 620, marginLeft: 20') + txt('%d%%' % v, 22, P, True), 'flexDirection: "row", alignItems: "center", height: 92, gap: 6, borderBottom: "1px solid %s"' % LINE)
pages[20] = base('文献全景：一体两翼一底座', '04 研究脉络', 20, box(d + txt('风险议题占比最高，说明学界关切重心已从「能用」转向「可信」。', 22, P, True, mt=20), 'flex: 1'))

pages[21] = section('05', '四大核心议题', ['技术赋能与业务重塑', '原生风险与四性挑战', '法律权属与治理框架'], 21)

# 22-29 内容页
content_pages = {
 22: ('主题一：智能著录与知识图谱', ['利用大模型自动提取非结构化档案实体关系', '重构档案知识图谱，提升标引效率与检索深度', '从人工著录走向机器辅助著录'], '技术赋能'),
 23: ('主题一：多模态修复与交互式编研', ['老照片上色、残损古籍补全、方言口述档案转录', '从关键词检索升级为对话式知识问答', '自动生成专题报告，降低编研门槛'], '技术赋能'),
 24: ('主题二：真实性危机与数据污染', ['大模型幻觉与深度伪造模糊真假边界', '合成数据污染：AI 内容混入馆藏后再用于训练', '缺乏甄别将导致历史虚无'], '原生风险'),
 25: ('主题二：元数据缺失与可追溯性', ['提示词（Prompt）未归档', '模型版本号未归档', '随机种子等关键上下文未随文件保存', '结果：生成过程不可追溯，四性检测失去依据'], '原生风险'),
 26: ('主题三：版权困境与合理使用', ['馆藏档案用于训练垂直大模型的「合理使用」边界不清', 'AIGC 编研成果的版权归属存在争议', '档案机构的授权与开放策略面临重构'], '法律伦理'),
 27: ('主题三：算法偏见与记忆排斥', ['训练语料中的主流话语偏见', '边缘群体与小众历史记忆被系统性抹除', '智能编研可能放大「记忆排斥」'], '法律伦理'),
 28: ('主题四：技术治理路径', ['数字水印（如 SynthID）标识生成内容来源', '区块链存证固化形成时间与流转链路', '可解释性 AI 验证生成链路、辅助四性检测'], '治理框架'),
 29: ('主题四：制度路径与人在回路', ['建立「人在回路」的档案鉴定审核制', '修订《电子文件归档与电子档案管理规范》', '技术防伪 + 制度兜底 + 元数据全生命周期捕获'], '治理框架'),
}
for idx, (t, lines, ch) in content_pages.items():
    cards = box(card('核心要点', lines[:2], '01', minh=330) + card('关键判断', lines[2:] if len(lines) > 2 else ['学界已形成共识：单一技术无法解决信任问题'], '02', accent=True, minh=330), 'flexDirection: "row", gap: 20, height: 410')
    pages[idx] = base(t, '05 ' + ch, idx, box(cards + txt('来源：基于纳入的 85 篇核心文献主题聚类归纳。', 20, T3, mt=20), 'flex: 1'))

pages[30] = section('06', '国内外比较与未来展望', ['国内外驱动力与重心差异', '现有研究的三大局限', '未来四大突破方向'], 30)

# 31 国内外差异（合并）
pages[31] = base('国内外研究差异：驱动力、重心与方法', '06 比较与展望', 31,
    box(table(['维度', '国内研究', '国际研究'], [['核心驱动力', '国家大数据战略、数字政府、智慧档案馆', '隐私保护（GDPR）、算法问责、记忆正义'], ['关注重心', '宏观治理体系、流程重塑、标准修订', '实证测试、算法偏见批判、信任机制'], ['高频关键词', '智慧档案、四性检测、全生命周期', 'Archival Trust、Provenance、Synthetic Data'], ['方法倾向', '思辨推演与政策文本分析', '案例实证与跨学科实验']], [220, 470, 470], h=420, fs=18) +
        txt('标杆项目：InterPARES Trust AI（2021–2026），由 Luciana Duranti 领衔。', 21, P, True, mt=20), 'flex: 1'))

# 32 三大局限
pages[32] = base('现有研究的三大局限', '06 比较与展望', 32,
    box(box(card('重宏观，轻微观', ['宏观框架多、可落地标准少', '特定模态的归档参数标准匮乏'], '01', minh=350) +
             card('重思辨，轻实证', ['理论推演多、量化实证少', '缺乏幻觉率与风险的量化评估'], '02', minh=350) +
             card('静态多，动态少', ['框架多针对静态结果', '忽视模型的持续微调与演化'], '03', accent=True, minh=350), 'flexDirection: "row", gap: 18, height: 430') +
        txt('三多三少：宏观框架多、可落地标准少；理论推演多、量化实证少；静态结果多、动态视角少。', 21, P, True, mt=20), 'flex: 1'))

# 33 四大方向
dirs = [('方向一', '面向 AIGC 档案的新型背景元数据标准体系'), ('方向二', '基于可信执行环境与数字水印的四性自动化检测'), ('方向三', '档案垂直大模型的历史记忆偏见评估与纠偏'), ('方向四', '多元主体协同的全生命周期敏捷治理机制')]
d = ''
for i, (t, s) in enumerate(dirs):
    d += box(txt(t, 24, W if i == 3 else P, True) + txt(s, 21, T2, mt=10), 'flex: 1, background: "%s", border: "1px solid %s", borderRadius: 10, padding: "20px 22px", minHeight: 200' % (L2, LINE))
toprow = box(d[0:0] + box(txt(dirs[0][0], 24, P, True) + txt(dirs[0][1], 21, T2, mt=10), 'flex: 1, background: "%s", border: "1px solid %s", borderRadius: 10, padding: "20px 22px", minHeight: 160' % (L2, LINE)) + box(txt(dirs[1][0], 24, P, True) + txt(dirs[1][1], 21, T2, mt=10), 'flex: 1, background: "%s", border: "1px solid %s", borderRadius: 10, padding: "20px 22px", minHeight: 160' % (L2, LINE)), 'flexDirection: "row", gap: 18, flex: 1')
bottomrow = box(box(txt(dirs[2][0], 24, P, True) + txt(dirs[2][1], 21, T2, mt=10), 'flex: 1, background: "%s", border: "1px solid %s", borderRadius: 10, padding: "20px 22px", minHeight: 160' % (L2, LINE)) + box(txt(dirs[3][0], 24, W, True) + txt(dirs[3][1], 21, T2, mt=10), 'flex: 1, background: "%s", border: "1px solid %s", borderRadius: 10, padding: "20px 22px", minHeight: 160' % (L2, LINE)), 'flexDirection: "row", gap: 18, flex: 1')
pages[33] = base('未来四大突破方向', '06 比较与展望', 33,
    box(toprow + bottomrow + box(txt('研究计划：短期完成综述论文 → 中期设计元数据规范 → 长期构建风险量化评估框架', 20, P, True), 'background: "%s", borderRadius: 8, padding: "16px 20px", marginTop: 16' % L), 'flex: 1'))

# 34 核心结论
concl = [('价值定位', 'AIGC 档案治理不是技术升级，而是档案学「信任基石」的二次重构'), ('治理核心', '从「管结果」转向「管过程」——算法、算力、语料与人机交互链路'), ('最终愿景', '技术创新活力与历史记忆真实性的动态平衡')]
d = ''
for i, (t, s) in enumerate(concl):
    d += box('<Box style={{ width: 46, height: 46, background: "%s", borderRadius: 23, alignItems: "center", justifyContent: "center" }}>%s</Box>' % (W if i == 2 else P, txt(str(i + 1), 22, WHITE, True)) + txt(t, 25, T1, True) + txt(s, 21, T2, mt=8), 'flex: 1, background: "%s", border: "1px solid %s", borderRadius: 10, padding: "22px 24px", minHeight: 210' % (L2, LINE))
pages[34] = base('核心结论', '总结', 34, box(box(d, 'flexDirection: "row", gap: 18, height: 340') + box(txt('感谢各位老师与同学聆听，敬请批评指正！', 24, P, True, align='center'), 'background: "%s", borderRadius: 8, padding: "22px", marginTop: 24' % L), 'flex: 1'))

# 35 致谢
end = box(txt('THANK  YOU', 20, '#9FC2F0', True, align='center') + txt('感谢聆听', 60, WHITE, True, mt=20, align='center') + box('', 'width: 80, height: 4, background: "%s", marginTop: 24, marginBottom: 24' % Y) + txt('敬请各位老师批评指正', 24, '#C9DAF0', mt=0, align='center') + txt('AIGC 档案治理：研究脉络、核心议题与未来展望', 18, '#9FC2F0', mt=28, align='center'), 'flex: 1, justifyContent: "center", alignItems: "center"')
pages[35] = '<Slide style={{ width: 1280, height: 720, padding: 0, background: "%s", fontFamily: "Microsoft YaHei" }}><Box style={{ position: "absolute", top: 0, left: 0, width: 1280, height: 8, background: "%s" }} />%s</Slide>' % (D, Y, end)

for n, body in pages.items():
    (S / ('%02d.slide' % n)).write_text(body, encoding='utf-8')

print('generated', len(pages), 'slides')
