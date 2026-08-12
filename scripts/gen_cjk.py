#!/usr/bin/env python3
"""Generates assets/fonts/simsun8.bdf from the 8 ppem embedded bitmap strike
of the 特制宋体 (SimSun special) TrueType font.

The strike is a hand-tuned monochrome bitmap font - one byte per row, eight
rows tall, an eight pixel cell - which is exactly the geometry the AWTRIX
panel draws. The BDF it produces is merged into both panel fonts by
gen_font.py, covering the 2000 most frequent simplified Chinese characters
plus the common full-width punctuation.

  python scripts/gen_cjk.py            regenerate the BDF
  python scripts/gen_cjk.py --check    exit 1 if the BDF is stale

The characters are frozen in _CHARACTERS below, ranked by word frequency
(courtesy of the wordfreq package, zipf-based zh list), followed by common
punctuation. Rerun the extraction step in the bottom of the file to pick a
different selection or a different strike size.

The pixel data originates from the Microsoft SimSun bitmap strikes - see
assets/fonts/MatrixFonts.LICENSE-adjacent notices; it is not MIT like the
Matrix fonts. The 8 ppem strike is 1 bit per pixel, byte-aligned rows.
"""


import argparse
import os
import sys

from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_DIR = os.path.join(ROOT, "assets", "fonts")
OUT_BDF = os.path.join(FONT_DIR, "simsun8.bdf")

TTF_PATH = os.path.expanduser("~/Downloads/SimSun-special.ttf")
if not os.path.exists(TTF_PATH):
    TTF_PATH = "/Volumes/UsbDrive/Downloads/SimSun-special.ttf"

STRIKE_PPEM = 8
CELL = 8
ADVANCE = 9

_CHARACTERS = (
    r"〇〈〉々–　的是在了我和有不人也你为他这中与年对就都一个上说吗们会到要来国月被没还而可以后等但于什么日将并能很让从家好大她着多自己问题时给把去看又美或因下之现过新里做及地由怎用已经更些得所发展开始想最样公司它政府那工作社三吧如果知道进行世界其本该只向计划前成间认需出啊再际区小当候内却使才济活动爱历史应治第谁情况真组织民生主号方网站香港种通事同必须快比跟包括请长全决定呢何企业北京觉重高影响则喜欢文化起学希望技术提供至求钱电万像点关系听研究根据此统两任服务结带游戏虽然走心今天代表吃岁支持无且话较直城市太场约继续者东西容教育特别获许校式朋友目示资料元写孩子安打运部分死见非常买叫台湾图建设闻曾参加产品议单位即完立相委员总选择切次口另法正管理够记入领导海便党般名干环境络达保护找甚称件您机构律玩视频程准备县受接信息哪处女存习功战争报告每照片英各改变策期科项断合故面未省老识源集团专原外否规举解副少感拥力艺马传球实独超路连韩类析制诉手投拿标调查纪严仍军增帮助造先占基础庭杀负责二住具控男束书亦努回媒体整群众利度欧洲赛席几办讲革命价值反致条注意离送除布啦属筑形数版银音乐官德性指显验语言格医院均权明门母亲米列联警察录仅物共执水户确释央俄罗斯域父论简综师讨证采儿宣近派介绍坚思搞范围车例农量取土施旅族级健康易放永远消精神考虑免费印型声妈按白终汽空线足亿乎钟十哦义章若跑靠积亚字唯居谓拉肯队士低陆引拍象稳强模亡穿笑职金平节越阅读难四张愿抓谈转飞减卖失攻击迎状态狗步错误黑交届承担早清楚极营绝花苏谢身黄村享底尤尽案段观青创协晚算似限五令益压宪脑破坏突融流刚疗志宗训练逐渐销售附童允嘛败略推授效王编辑盟质阶倒双困广检武器申购首危险商妇左右拒既监督址速针召州评软逼铁镇乡兄弟室呀头妻轻斗弃角色促往南奖泛维坛停止寻懂绩批善毕脸风载丰富置假答威胁恢复朝鲜胜随伟排换收普毛泽贸临依键劳扩荐漂亮秘密序适避链午惯园坐巨敌旧梦背景著份云互兴趣卡喝杂犯罪婚缺乏苹演货币赢邀播周山材核满热殊移遭鼓励华久优秀素烈挑措某概念皆纽丽婆板访贡献财距页食势伤害障光六兼半博怕佳漫画翻译雄伍尔救李睡福街边迅遇估克冲初卷挥块眼睛红班牙词课阿驻修培差帝升坡爆留竞紧陈充映吸哥娱掉付昨械澳符粮予贴津客彻待枪汉输降养怀疑描述操册测试私旦审绪挂深圳禁良衣骗倍含卫阳践厂忘票触征石油装敢判尊姐层巴黎局遍竟爸狱邦违酒店闭冠牌忙摄疯狂病趋追预句乱嗯抗损刻痛苦短脚庆震岛龄微挺森林江涉秒补贷款阻龙古哭幸疆顾牛百股跳颜馆丈夫啥恐怖炸典绿咱尝座房纸楼泰率毒篇赚配七俱气诺污染疾肉藏详细轮袖鱼仰妹尚弄抢掌握暴射启姻熟替植航厌券逻顺骂麻烦伦敦厅厉咨询醒暂歌沟猜船菲宾鬼丢九刺激哲川兵奇怪异星猪签署落血退皇忆伊朗腊浙牺牲袭固圈垃圾归抱档河矛盾急草辆暗乌兰休惠八剩吨呼吁奴隶患探索搜棒洋猫登倾润饭呈姑娘戴托灵魂纷腿药荷讯辖透惜哈圣慢欲翰诗逮捕陪鸟仪奋厕彼屋智慧欣赏灭湖悉皮肤舞鸡吓唱嘴衡撤旁浪混祖腐防塔墨封祝堂曲贫松途径额颗凭怜宇宙宽毫火礼餐借咖啡墙宝屁循孕搭杯树弹碍吹末绕套码尼净惧援瞭聪脱舆遗憾剑奥味愤怒拯波穆订纳胞彩贵歉零驾驶伙伴余冷叙谐夏库架剧跨籍阁哇耳废拜摧毁杭端洗温蹈茶菜迫赴邪恶岸刀刘千埃抵桥缅甸聊荣誉蓝覆盖逃郡俩冒踪床摆税邓陕涨乘仔递删吻婴屿忽惩罚役搬曝杨跃硬轨陷宅侵寓裂锁尸幻莫谋躺饿赖宜勇盛顿汇屠裁恨摸曰烟焦诞露顶幅贝拖氛洛杉矶舒赶鲁叶坦夜截纯蒙讼谱谴赵辞遵守骄傲魔延悲愚蠢巧撞歧滚碰秩篮谷骑偷傻恋呆喊宫抽揭敏犹姓盘累赋赞缘返镜斤兽刷塞插撑箭玻璃瑞祈祷粉丝绑逾沙臣览旗拟沉默账邻伯乃佛庞恩灾爷耶稣袋隐辈肃坑胆徽伸泳瞧繁腾蛋饰雨剥夺垄季岗惊扮梁暖爬狼田笔辽宁凌晨函谊妳愉残酷疫糖糟糕舔诸贯颁饮丁丧刑匿洞烧踢辅春债凡勒吉咬迹奶扰奸渴症聚躲辐渡丹麦匈厨崩溃幕脏讶愈抛渠烂艰艾萨偿阴偶扎招帜狮罢胡董虎赌郑潮厦喂喔尿晰燃苗缓葡萄虚蛇魅殖吐滨寄辜沿淘汰添潜甲疼砸硕赔辛钢御静尴尬巩擎扔怨擅晒暨汤灯甘池泪罕蔬辩廷隔雷仓姿寺杰沈漠瓦癌稍粹奏谎闹颇壤姆惹慈聘挖擦欺浏乔戚凶削悔唐娶孤岭弱散木柬埔寨欠泡煮爽瞬舰裔贼谍齐俺哎恭拓滩洁盗纺绘肌虐液诊谨慎穷贾迁邮锋唉寂寞敬折磨披庄骤遣拔砍祭胸耀讽琴汗雪峰伪旨辟扯携撰仿玫瑰番盐莱蒋遥凤凰孙尺寸忍劣劫挡框糊窝艘锻炼驱骚闲储涵厘吴刊圆履崇傅帐拼峡柔盈窗耐诱惑鉴姨冬哼噢媳嫁宿舍崛抑柏炒迷肚詹谣踩迟逝野逊亨亩劝劲哟堡幼拆狐撒朱泥嫌熊玉筹纠脆藉贪蛮鞋君咋徒娜宠庙捡纵昆耗恼涯朵裤轰遂俗偏剂谅吾妥尾忧倡洪滥珍臭郭栏冰租掘墓夸娃挣撸秋曼梅榜炮牧阐跌侮辱坞妓弥侣掩爹齿梯缩脖畴蔡薄滤雾丑叔啤嗨夹契屏庇扣挤拾渔甜痕瞄矩醉瞒阵亏侦埋帽忠诚扭抹捐旋枚渗烤跪酸钻雅滑仇兹喷裕帅幽阔掠奈棉瓶碳腥诈趁陌貌顷孔慰宋脉惨挪湿煤炭瞎粗肥薇辉煌郊钥匙锡丛卒妨宏拘振捷曹恒澡泊盯菌胖脾芬闪隧鼻堆兑夕勉厚嘲奉扶摔漏羊叛膨胀豪铺饲侧斜墅荡裹囚廉僚弗扑杜浴艇煽狠芝荒谬鸭峻冻侨馈壳寿酬。，、；：？！…—·《》「」『』【】（）“”‘’．～@#$%^&*+=/\|<>"
)


def characters():
    # The fullwidth space (U+3000) is a punctuation character, not layout
    # whitespace; keep it even though isspace() says so.
    return [c for c in _CHARACTERS if not c.isspace() or ord(c) == 0x3000]


def load_strike(ttf_path):
    font = TTFont(ttf_path)
    strikes = font["EBLC"].strikes
    strike_index = next(
        i for i, s in enumerate(strikes) if s.bitmapSizeTable.ppemX == STRIKE_PPEM)
    return font, font["EBDT"].strikeData[strike_index], strikes[strike_index].indexSubTables


def glyph_bytes(font, strike, cp, subs):
    """Returns (width, height, rows) for a codepoint from the strike.

    rows is a list of ints, one per row, with the most significant bit of a
    byte the leftmost pixel, matching the Packer in gen_font.py.
    """
    name = font.getBestCmap().get(cp)
    if name is None or name not in strike:
        return None
    glyph = strike[name]
    glyph.ensureDecompiled()
    metrics = getattr(glyph, "metrics", None)
    if metrics is None:
        # Bit-aligned glyphs (EBDT format 5) carry their metrics in the
        # locator subtable that covers them.
        gid = font.getGlyphID(name)
        for sub in subs:
            if sub.firstGlyphIndex <= gid <= sub.lastGlyphIndex:
                m = sub.metrics
                metrics = m if not hasattr(m, "get") else m.get(gid)
                break
    if metrics is None:
        return None
    w, h = metrics.width, metrics.height
    if w == 0 or h == 0:
        return None
    data = glyph.imageData
    per = (w + 7) // 8
    rows = [0] * h
    for r in range(h):
        for b in range(per):
            v = data[r * per + b] if r * per + b < len(data) else 0
            rows[r] = (rows[r] << 8) | v
    return w, h, rows


def to_cell_rows(w, h, rows):
    """Places a strike bitmap in its 8-row cell, padded to the full cell.

    The strike positions the bitmap with its baseline one row below the
    bottom: BearingY is 6 for an 8 ppem strike, the same baseline the panel
    text uses, so the pixels translate directly into the cell.
    """
    cell = []
    for r in range(h):
        bits = ""
        for x in range(w):
            bits += "#" if (rows[r] >> (w - 1 - x)) & 1 else "."
        cell.append(bits.ljust(CELL, "."))
    while len(cell) < CELL:
        cell.append("." * CELL)
    return cell


def render(glyphs):
    out = [
        "STARTFONT 2.1",
        "FONT -awtrix-simsun8-medium-r-normal--8-80-75-75-c-80-iso10646-1",
        "SIZE 8 75 75",
        "FONTBOUNDINGBOX 8 8 0 0",
        "STARTPROPERTIES 4",
        'FOUNDRY "awtrix"',
        "FONT_ASCENT 6",
        "FONT_DESCENT 2",
        'COPYRIGHT "8 ppem embedded bitmaps of the SimSun special TrueType, extracted by the '
        'AWTRIX NG CJK generator."',
        "ENDPROPERTIES",
        f"CHARS {len(glyphs)}",
    ]
    for cp in sorted(glyphs):
        cell = glyphs[cp]
        w = max(len(r) for r in cell)
        pad = (w + 7) // 8 * 8
        out += [
            f"STARTCHAR U+{cp:04X}",
            f"ENCODING {cp}",
            "SWIDTH 500 0",
            f"DWIDTH {ADVANCE} 0",
            f"BBX {w} {len(cell)} 0 {len(cell) - CELL}",
            "BITMAP",
        ]
        for row in cell:
            value = 0
            for i, ch in enumerate(row):
                if ch == "#":
                    value |= 1 << (pad - 1 - i)
            out.append(f"{value:0{pad // 4}X}")
        out.append("ENDCHAR")
    out.append("ENDFONT")
    return "\n".join(out) + "\n"


def generate():
    font, strike, subs = load_strike(TTF_PATH)
    glyphs = {}
    missing = []
    for cp in (ord(c) for c in characters()):
        got = glyph_bytes(font, strike, cp, subs)
        if got is None:
            missing.append(cp)
            continue
        w, h, rows = got
        glyphs[cp] = to_cell_rows(w, h, rows)
    return glyphs, missing


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="exit 1 if the committed BDF differs")
    args = ap.parse_args()

    glyphs, missing = generate()
    if missing:
        raise SystemExit("simsun8: no 8 ppem bitmap for %s"
                         % ", ".join(hex(c) for c in missing[:8]))
    text = render(glyphs)

    if args.check:
        with open(OUT_BDF, encoding="latin-1") as fh:
            if fh.read() != text:
                print("assets/fonts/simsun8.bdf is stale -- run python scripts/gen_cjk.py",
                      file=sys.stderr)
                return 1
    else:
        with open(OUT_BDF, "w", encoding="latin-1", newline="\n") as fh:
            fh.write(text)

    verb = "in sync" if args.check else "wrote"
    print(f"simsun8 {verb}: {len(glyphs)} glyphs to {OUT_BDF}")
    return 0


if __name__ == "__main__":
    sys.exit(main())