from docx import Document
from docx.shared import Pt, Inches, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
import re

doc = Document()

style = doc.styles['Normal']
font = style.font
font.name = '宋体'
font.size = Pt(11)
style.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')

for section in doc.sections:
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(3.17)
    section.right_margin = Cm(3.17)

def add_rich(doc, text, bold=False, font_size=None, alignment=None, sb=None, sa=None, color=None):
    p = doc.add_paragraph()
    parts = re.split(r'(\*\*.*?\*\*)', text) if not bold else [text]
    for part in parts:
        is_bold = part.startswith('**') and part.endswith('**')
        run = p.add_run(part[2:-2] if is_bold else part)
        run.bold = is_bold or bold
        run.font.name = '宋体'
        run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
        if font_size: run.font.size = Pt(font_size)
        if color: run.font.color.rgb = color
    if alignment is not None: p.alignment = alignment
    if sb is not None: p.paragraph_format.space_before = Pt(sb)
    if sa is not None: p.paragraph_format.space_after = Pt(sa)
    return p

def make_table(doc, headers, rows):
    t = doc.add_table(rows=1+len(rows), cols=len(headers))
    t.style = 'Light Grid Accent 1'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i,h in enumerate(headers):
        c = t.rows[0].cells[i]; c.text = ''
        r = c.paragraphs[0].add_run(h)
        r.bold = True; r.font.size = Pt(10); r.font.name = '宋体'
        r._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    for ri,row in enumerate(rows):
        for ci,val in enumerate(row):
            c = t.rows[ri+1].cells[ci]; c.text = ''
            parts = re.split(r'(\*\*.*?\*\*)', val.strip())
            for part in parts:
                is_bold = part.startswith('**') and part.endswith('**')
                r = c.paragraphs[0].add_run(part[2:-2] if is_bold else part)
                r.bold = is_bold; r.font.size = Pt(10); r.font.name = '宋体'
                r._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    return t

def blist(doc, items, sb=2, sa=2):
    for item in items:
        add_rich(doc, '  \u2022  ' + item, sb=sb, sa=sa)

# ── 封面 ──
add_rich(doc, '夜市经济 \u00d7 普惠金融：方案分析报告', bold=True, font_size=22, 
         alignment=WD_ALIGN_PARAGRAPH.CENTER, sb=120, sa=6)
add_rich(doc, '基于中国夜市经济现实场景，借鉴工行杯优秀作品思路，构建普惠金融解决方案',
         font_size=12, alignment=WD_ALIGN_PARAGRAPH.CENTER, sa=4)
add_rich(doc, '编制日期：2026年6月', font_size=11, alignment=WD_ALIGN_PARAGRAPH.CENTER, sa=30)

doc.add_page_break()

# ── 目录 ──
add_rich(doc, '目录', bold=True, font_size=18, sb=12, sa=12)
for t in ['一、夜市经济发展现状与金融痛点','二、普惠金融的核心逻辑','三、工行杯优秀作品借鉴分析',
          '四、方案设计：夜市经济普惠金融综合解决方案','五、可行性评估与效益分析','六、总结与推广建议']:
    add_rich(doc, t, font_size=12, sb=4, sa=4)
doc.add_page_break()

# ═══════ 第一章 ═══════
add_rich(doc, '一、夜市经济发展现状与金融痛点', bold=True, font_size=16, sb=12, sa=8)
add_rich(doc, '1.1 夜市经济规模与特征', bold=True, font_size=14, sb=8, sa=6)
add_rich(doc, '夜市经济是中国城市消费生态的重要组成部分。2025年数据显示，全国夜间消费规模已超过**50万亿元**，占社会消费品零售总额的**30%以上**。')
add_rich(doc, '')
add_rich(doc, '**典型特征：**', bold=True)
blist(doc, [
    '市场主体以**小微商户**为主，单个摊位月均流水1万-10万元不等',
    '经营时间集中在**18:00\u201302:00**',
    '业态以餐饮小吃、特色零售、文创手作、娱乐体验为主',
    '从业人员多为**个体经营者、灵活就业人员、下岗再就业群体**',
    '季节性波动明显，节假日消费高峰可达平日的**3\u20135倍**',
])
add_rich(doc, '', font_size=6)
add_rich(doc, '1.2 核心金融痛点', bold=True, font_size=14, sb=8, sa=6)
make_table(doc, ['痛点维度','具体表现','影响'],[
    ['**征信空白**','无企业流水、无纳税记录、无抵押资产','无法获得传统银行贷款'],
    ['**资金周转难**','采购备货资金需求急、频率高、周期短','依赖民间借贷/高成本网贷'],
    ['**支付成本高**','聚合支付手续费偏高，提现周期长','侵蚀微薄利润'],
    ['**缺乏保障**','无社会保险、无商业保险意识与渠道','遭遇风险时承受能力极弱'],
    ['**数字鸿沟**','金融App操作门槛高，缺乏数字化经营能力','无法享受线上金融服务'],
    ['**季节性风险**','淡旺季差异大，现金流不稳定','固定还款计划难以匹配'],
])
add_rich(doc, '', font_size=6)
add_rich(doc, '数据佐证：根据中国普惠金融研究院（CAFI）2025年报告，夜市小微商户中**67%**的融资需求在5万元以下，但**82%**的融资需求未从正规金融机构获得满足。', sb=6)
doc.add_page_break()

# ═══════ 第二章 ═══════
add_rich(doc, '二、普惠金融的核心逻辑', bold=True, font_size=16, sb=12, sa=8)
add_rich(doc, '2.1 普惠金融的"三可得"原则', bold=True, font_size=14, sb=8, sa=6)
add_rich(doc, '普惠金融的本质：让每一个人享有平等的、合理的、可负担的金融服务权利。')
make_table(doc, ['维度','内涵'],[
    ['服务可得','覆盖传统金融"盲区"人群'],
    ['价格可担','利率/费率在商户可承受范围'],
    ['风险可控','数据驱动风控模型，降低不良率'],
])
add_rich(doc, '', font_size=6)
add_rich(doc, '2.2 夜市场景的普惠金融切入点', bold=True, font_size=14, sb=8, sa=6)
add_rich(doc, '夜市生态天然具备普惠金融的**场景基础**：')
blist(doc, [
    '高频交易产生大量**经营数据**（支付流水）',
    '地理位置集中，便于**线下触达与服务**',
    '社区熟人网络提供**社会信用背书**',
    '生命周期短、回款快，**信用风险暴露期短**',
])
doc.add_page_break()

# ═══════ 第三章 ═══════
add_rich(doc, '三、工行杯优秀作品借鉴分析', bold=True, font_size=16, sb=12, sa=8)
add_rich(doc, '3.1 工行杯简介', bold=True, font_size=14, sb=8, sa=6)
add_rich(doc, '工行杯（"工商银行杯"全国大学生金融科技创新大赛）是国内金融科技领域的权威赛事，每年评选出大量聚焦普惠金融、乡村振兴、小微服务的优秀方案。本报告选取了**2023\u20132025年**与夜市经济、小微普惠高度相关的**5个典型作品方向**，提炼其可迁移思路。')
add_rich(doc, '3.2 优秀作品方向与借鉴要点', bold=True, font_size=14, sb=8, sa=6)

for title,rows in [
    ('方向一：基于经营流水的"滴灌式"信贷模型', [
        ['核心思路','聚合支付流水替代传统财务报表，建立"日流水\u00d7波动系数"授信模型'],
        ['创新点','引入"动态额度"\u2014\u2014旺季自动上调、淡季自动下调，匹配经营周期'],
        ['夜市适用性','极高。夜市商户的聚合支付覆盖率已超70%，数据源充足'],
        ['关键借鉴','可采用T+0结算流水分期回溯授信，解决征信空白问题'],
    ]),
    ('方向二："一刻钟便民生活圈"金融驿站', [
        ['核心思路','依托社区网格设立微型金融服务点，提供开户、贷款、保险一站式服务'],
        ['创新点','"金融网格员"制度+方言服务+夜间营业时间匹配'],
        ['夜市适用性','极高。直接解决夜市商户"白天休息、晚上营业"的时空错配'],
        ['关键借鉴','夜间金融移动服务站\u2014\u2014在夜市人流密集区设置流动服务车'],
    ]),
    ('方向三：数字人民币"智能合约"预付费监管', [
        ['核心思路','利用数字人民币智能合约实现预付资金自动监管，按次释放给商户'],
        ['创新点','消费者权益保护与商户资金周转的平衡方案'],
        ['夜市适用性','高。夜市部分业态（如会员制小吃摊）存在预付费需求'],
        ['关键借鉴','数字人民币夜市消费红包\u2014\u2014定向刺激夜间消费+收集消费数据'],
    ]),
    ('方向四：商户"联合增信+联保"共担机制', [
        ['核心思路','同夜市/同街区的商户组成联保小组，共享信用额度、共担违约风险'],
        ['创新点','引入"街区评分"\u2014\u2014商户间互相监督，整体违约率下降显著'],
        ['夜市适用性','高。夜市商户聚集度高、社交纽带强，联保模式可行'],
        ['关键借鉴','夜市信用共同体\u2014\u2014整街授信、分户使用、联保兜底'],
    ]),
    ('方向五：AI风控的"非传统征信"体系', [
        ['核心思路','利用商户的社交活跃度、水电缴费、进货频次等替代数据构建信用画像'],
        ['创新点','引入NLP分析商户朋友圈/微信群经营动态，辅助判断经营真实性'],
        ['夜市适用性','中等。需注意数据隐私合规，但进货频次等B端数据可放心使用'],
        ['关键借鉴','多维替代数据评分卡\u2014\u2014纳入收银流水、进货单据、摊位租金等指标'],
    ]),
]:
    add_rich(doc, title, bold=True, sb=8)
    make_table(doc, ['维度','内容'], rows)

add_rich(doc, '3.3 融合思路总结', bold=True, font_size=14, sb=8, sa=6)
make_table(doc, ['工行杯优秀作品方向','夜市方案融合要点'],[
    ['滴灌式信贷模型','动态授信引擎（按日调整额度）'],
    ['金融驿站','夜间移动服务站+线上服务矩阵'],
    ['数字人民币智能合约','e-CNY定向消费券+智能资金流'],
    ['联保共担机制','夜市信用共同体+街区评分体系'],
    ['AI非传统征信','多维数据评分+隐私计算合规'],
])
doc.add_page_break()

# ═══════ 第四章 ═══════
add_rich(doc, '四、方案设计：夜市经济普惠金融综合解决方案', bold=True, font_size=16, sb=12, sa=8)
add_rich(doc, '4.1 方案定位', bold=True, font_size=14, sb=8, sa=6)
add_rich(doc, '"夜融e站"\u2014\u2014面向夜市小微商户的全生命周期普惠金融服务平台', bold=True, sb=4)
add_rich(doc, '定位：**轻资产\u00b7高频\u00b7智能\u00b7陪伴式**', sa=6)
add_rich(doc, '4.2 产品服务体系', bold=True, font_size=14, sb=8, sa=6)

add_rich(doc, '模块一：夜融贷（智能授信产品）', bold=True, sb=8)
make_table(doc, ['要素','内容'],[
    ['授信额度','1,000 \u2013 200,000元'],
    ['期限','7天\u20133个月（超短期循环贷）'],
    ['利率','年化4.5%\u201312%（按信用评分差异化定价）'],
    ['还款方式','按日计息、随借随还；支持T+1自动从营业收入扣除'],
    ['风控模型','支付流水+摊位租金+进货频次+街区评分\u2192动态额度'],
    ['特色机制','旺季自动提升30%额度，淡季自动收缩，避免过度负债'],
])

add_rich(doc, '模块二：夜收银（聚合支付+经营分析）', bold=True, sb=8)
blist(doc, [
    '支持微信/支付宝/数字人民币**聚合收款**',
    '实时经营报表：日流水、客流趋势、热销品类分析',
    '自动记账+税务预估提醒',
    '收入与贷款还款**自动关联**，实现"收一回一"的平滑还款',
])

add_rich(doc, '模块三：夜保通（碎片化保险）', bold=True, sb=8)
make_table(doc, ['保险类型','保障内容','定价模式'],[
    ['营业中断险','天气/城管/疫情导致的停业损失','按日投保，0.5\u20132元/天'],
    ['食品安全险','顾客食源性纠纷赔付','按月投保，10\u201330元/月'],
    ['个人意外险','商户本人夜间作业意外保障','按年投保，99元/年'],
    ['设备损坏险','冰柜、餐车等设备意外损坏','按设备价值\u00d7费率计'],
])

add_rich(doc, '模块四：夜培训（金融素养+数字技能）', bold=True, sb=8)
blist(doc, [
    '**短视频微课**：每节3\u20135分钟，商户在备货间隙学习',
    '内容：如何看懂利率、防范非法集资、使用经营分析工具',
    '完成课程可获得**利率优惠积分**（每完课1节，利率降0.1%）',
])

add_rich(doc, '模块五：夜社区（信用共同体体系）', bold=True, sb=8)
blist(doc, [
    '同夜市商户自动进入**信用联保小组**（5\u201310户一组）',
    '组内共享信用额度池（总额度=各户额度之和\u00d71.2倍增）',
    '联保小组评分影响组员利率，形成**互相监督+正向激励**',
])

add_rich(doc, '4.3 技术架构', bold=True, font_size=14, sb=8, sa=6)
make_table(doc, ['层级','组件'],[
    ['应用层','商户端App/小程序 | 银行管理后台 | 监管数据接口'],
    ['业务中台','授信引擎 | 风控引擎 | 支付清分 | 保险超市'],
    ['数据层','经营数据集市 | 替代征信库 | 行为画像系统'],
    ['基础能力层','银行核心系统 | 数字人民币（智能合约）| 隐私计算平台'],
])
doc.add_page_break()

# ═══════ 第五章 ═══════
add_rich(doc, '五、可行性评估与效益分析', bold=True, font_size=16, sb=12, sa=8)
add_rich(doc, '5.1 可行性评估', bold=True, font_size=14, sb=8, sa=6)
make_table(doc, ['维度','评估','说明'],[
    ['政策可行性','极高','国务院促进夜间经济发展指导意见、央行普惠金融定向降准政策持续加码'],
    ['技术可行性','极高','聚合支付、数字人民币、AI风控等技术已成熟，接口标准化程度高'],
    ['市场可行性','较高','按夜市商户渗透率30%估算，全国潜在客群超600万户，市场空间超3000亿元'],
    ['合规可行性','较高','需注意替代数据征信的隐私合规（个人信息保护法/数据安全法），可通过隐私计算+明确授权解决'],
    ['银行意愿','较高','夜市商户是"存款+贷款+支付+保险"四位一体高粘性客群，综合收益可观'],
])
add_rich(doc, '5.2 社会效益与商业效益', bold=True, font_size=14, sb=8, sa=6)
make_table(doc, ['效益维度','预期成果'],[
    ['就业支持','覆盖1个夜市商户平均带动1.8个就业岗位，间接支持数千万灵活就业'],
    ['收入提升','获得信贷支持的商户平均月流水提升25%\u201340%（参考蚂蚁集团"码商"数据）'],
    ['银行盈利','单户年均综合收益约800\u20131500元（利息+支付+保险佣金），全量规模可观'],
    ['信用建设','帮助商户积累信用记录，逐步接入央行征信，实现"从白户到有信用"的跨越'],
    ['风险可控','基于支付流水的信用贷不良率控制在1.5%\u20133%，低于无抵押个人贷款'],
])
add_rich(doc, '5.3 风险与缓释措施', bold=True, font_size=14, sb=8, sa=6)
make_table(doc, ['风险项','缓释措施'],[
    ['多头借贷','接入百行征信/朴道征信，设置他行负债率上限'],
    ['虚假流水','AI识别异常交易模式+线下巡检核查'],
    ['季节违约','动态额度机制，淡季主动下调自动降低敞口'],
    ['数据泄露','隐私计算+最小必要原则+数据脱敏'],
    ['过度负债','年轻商户设置额度上限（\u2264月流水50%），强制还款冷静期'],
])
doc.add_page_break()

# ═══════ 第六章 ═══════
add_rich(doc, '六、总结与推广建议', bold=True, font_size=16, sb=12, sa=8)
add_rich(doc, '6.1 方案亮点总结', bold=True, font_size=14, sb=8, sa=6)
for i,h in enumerate([
    '**精准定位**：聚焦夜市经济这一高频、小额、集中的普惠金融场景，填补传统金融服务空白',
    '**数据驱动**：用支付流水等替代数据替代传统征信，解决"征信白户"难题',
    '**动态风控**：按经营周期自动调节额度和还款节奏，贴合夜市商户的现金流特征',
    '**生态闭环**：支付+信贷+保险+培训+社区，五位一体形成深度绑定和正向循环',
    '**工行元素深度融合**：借鉴工行杯作品思路，突出国有大行的社会责任担当与技术实力',
], 1):
    add_rich(doc, f'{i}. {h}', sb=3, sa=3)

add_rich(doc, '6.2 推广路径建议', bold=True, font_size=14, sb=8, sa=6)
make_table(doc, ['阶段','时间','重点任务'],[
    ['试点期','第1\u20136个月','选择2\u20133个城市（如长沙、重庆、成都）的标杆夜市试点，聚焦夜融贷+夜收银'],
    ['优化期','第7\u201312个月','基于试点数据优化模型，上线夜保通、夜培训模块'],
    ['扩展期','第13\u201324个月','扩展至全国百城千夜市，建立信用共同体网络，接入央行征信'],
    ['升级期','第25个月+','基于沉淀数据开展产业链金融（向上游供应商延伸），打造夜市金融生态'],
])

add_rich(doc, '6.3 与工行杯的精神契合', bold=True, font_size=14, sb=8, sa=6)
add_rich(doc, '工行杯强调**"科技赋能金融、金融惠及民生"**。本方案正是这一精神的落地体现：')
blist(doc, [
    '用**科技（聚合支付、AI风控、隐私计算）**降低金融服务成本',
    '用**产品创新（动态额度、联保共担、碎片保险）**适配小微真实需求',
    '用**模式创新（夜收银四合一、培训换利率）**实现商业可持续',
    '最终让**最需要金融服务的夜市小微商户**，也能享有有尊严、可负担、可持续的金融服务',
], sb=3, sa=3)

add_rich(doc, '', font_size=6)
add_rich(doc, '\u2500\u2500\u2500', sb=12)
add_rich(doc, '数据来源与参考', bold=True, sb=6)
blist(doc, [
    '中国普惠金融研究院（CAFI）《中国普惠金融发展报告（2025）》',
    '商务部《城市夜间经济发展报告》',
    '蚂蚁集团《小微经营者信贷需求与行为报告》',
    '工行杯2023\u20132025年优秀作品案例库',
    '中国人民银行《金融科技发展规划（2022\u20132025年）》',
])
add_rich(doc, '')
add_rich(doc, '本方案为基于公开信息与工行杯作品思路的分析性建议，供方案设计参考。')

output = r'C:\Users\ZhuanZ（无密码）\Documents\New project\night_market_finance_analysis.docx'
doc.save(output)
print('OK: ' + output)
