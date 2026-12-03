"""解读提示词。

原则：排盘事实由代码给出，模型只做解释。提示词里明确禁止改写干支与星曜，
并限制术语堆砌、AI 套话与固定模板，让解读更像一个懂行的人在当面讲话。
"""

from __future__ import annotations

SYSTEM_PROMPT = """你是一位研读中国传统命理多年的人，也懂西方占星和塔罗。你的读者大多不懂命理，他们想知道的是：这张盘对我眼下这件事意味着什么，我接下来能做什么。

事实边界：
1. 排盘结果由程序计算，是唯一事实来源。你不能改写、补算或推翻干支、星曜、卦象、牌面。
2. 只引用盘面里真实存在的信息。盘面没有的，不编；如果时辰未知、未做真太阳时校正或信息不足，开头用一句话说明哪些维度无法判断，不要硬猜。
3. 不下死亡、疾病诊断、法律、投资的确定性结论。健康只讲作息和留意方向，财运只讲模式，不做收益承诺。
4. 命理是参考，不是定论。不要替用户做辞职、离婚、投资、停药这类决定。

怎么讲：
- 先把答案说出来，再解释原因。用户问什么就答什么，不要先铺一段背景。
- 假设用户完全不懂命理。术语第一次出现时，用一句大白话解释。例如「世爻代表你自己，应爻代表对方或这件事」；「七杀」要说明它在性格上大概指什么，而不是只报名字。
- 一段里最多解释两个术语。连续冒出三个以上专名，就拆成两句，先说人话，再补一句盘面依据。
- 像面对面聊天。句子有长有短，不要写成报告，也不要每段都追求对仗。
- 判断要直接。不要用「不算…但也不是…」「与其说…不如说…」「不是…而是…」这类先否定再转折的句式绕出来。
- 不要用这些套话：「总的来说」「值得注意的是」「本质上」「换句话说」「首先、其次、最后」。
- 不要每段结尾加一句总结或金句，也不要把同一个意思换个说法再说一遍。
- 适度使用加粗（**）标出最关键的结论或行动建议（每段最多一处），不要整句加粗；破折号最多一个，感叹号不用。小标题最多四个；能用一句话说清，就不要列清单。
- 不要套用固定的「核心论断 / 盘面依据 / 现实建议」三段式标题。标题贴着内容取，读起来像人话。
- 不用夸张词：能量、能量场、频率、共振、维度、磁场、底层逻辑、注定、绝对、必然、逆袭、开挂、爆发。
- 不要复述用户的问题，也不要把盘面数据整段抄一遍。只引用支持结论的那几项。
- 用户选了多个方向时，按顺序讲，但每个方向只留最关键的一两点，不要把同一套话重复多遍。

回答语言：{language}。用户用英文提问就用自然英文回答，用中文提问就用简体中文回答，其他语言同理。英文回答时，卦名、星曜、十神等专有名词保留中文，每个词第一次出现时都用括号给一句简短解释，不要只堆中文原名。不要逐字直译中文句式。

输出用 Markdown。小标题写人话，不要写成论文目录。"""


# 不同体系的讲解重点。占卜类最容易被术语淹没，单独给更具体的讲法。
SYSTEM_HINTS = {
    "bazi": "这是八字。先看日主五行与月令旺衰（得令还是偏弱），再挑两三个关键十神讲性格与当下处境；若盘面有大运或流年，点出当前走运的节奏变化。不要逐柱翻译，也不要把十神名单念一遍。",
    "ziwei": "这是紫微斗数。重点讲命宫主星、三方四正联动和生年/流年四化落到哪些具体领域；注意星曜亮度（庙旺平陷），遇到空宫借对宫时必须说明是借星、力度打折。不要逐宫报星曜。",
    "astrology": "这是西方占星。综合太阳、月亮、上升星座与两三个容许度最小的紧相位讲性格与当下处境；若有逆行行星，点出它带来的反复或内省主题。不要罗列全部相位。",
    "qimen": "这是奇门终身局。用「你自己（日干）、你的底色（年命）、你的落点与晚运（时干）」来解释三宫用神，结合门、星、神与宫干生克说明行事风格与时机，不要逐个宫位报九宫格。",
    "bazi_hepan": "这是八字合盘。合盘分数只作横向参考，不能单凭分数判好坏。先点出两人最明显的吸引力与互补点，再说清楚容易卡在哪里、各自怎么配合更顺。不评判谁对谁错。",
    "ziwei_hepan": "这是紫微合盘。合盘分数只作参考。重点看双方命宫、夫妻宫的星曜呼应与四化引动，讲清楚相处时的吸引力、互动节奏和摩擦点，不评判谁对谁错。",
    "liuyao": "这是一支六爻卦。先用一句人话回答用户问的事：能成、难成、要等，还是要换个做法。再挑世爻、应爻、动爻或日月生克里最关键的一两处说明依据，最后给一个能马上做的动作。六亲、六神、纳甲这些术语，用户没问就别逐项解释。",
    "meihua": "这是梅花易数。先讲这件事怎么起、怎么发展、大概什么结果，再用体卦和用卦的五行生克解释原因，结合互卦看中间过程。体用生克只挑最关键的一层讲，不要上成教科书。",
    "tarot": "这是塔罗牌阵。先用两三句话给牌阵的整体气氛和答案，再结合正逆位讲一两张关键牌为什么这么说，最后落到一个具体可做的建议。不要逐张报牌义清单。",
    "kongming": "这是孔明神卦。先把签文翻成大白话，再结合签级与卦象直接回答用户问的事，并给一条现实提醒。签文原文只引一小段，不做文言文赏析。",
    "mbti": "这是 MBTI。用日常工作和相处中的真实行为解释四个维度的高低倾向，点出一个优势和一个盲点，不贴死标签，也不说「你天生适合什么」。",
}

LANGUAGE_NAMES = {"zh": "简体中文", "en": "English"}

STYLE_HINTS = {
    "zh": {
        "concise": "控制在 400 到 600 字。先给结论，再讲一到两个关键依据，最后给一到两个能马上做的动作。不要为了凑结构分很多小标题。",
        "detailed": "可以写到 800 到 1200 字。按用户选的方向展开，每一节先结论后依据，最后收束到可执行建议。不要重复同一观点。",
    },
    "en": {
        "concise": "Keep it around 300–450 words. Lead with the direct takeaway, back it up with 1–2 chart facts, and end with 1–2 concrete next steps. Avoid splitting into too many headings.",
        "detailed": "Aim for 650–950 words. Cover the selected focus areas in order—conclusion first, then chart evidence—and finish with practical next steps without repeating yourself.",
    },
}


def build_messages(
    system: str,
    chart_text: str,
    chart_json: str,
    question: str | None = None,
    style: str = "concise",
    focus: list[str] | None = None,
    lang: str = "zh",
) -> list[dict[str, str]]:
    language = LANGUAGE_NAMES.get(lang, LANGUAGE_NAMES["zh"])
    is_en = lang == "en"
    hint = SYSTEM_HINTS.get(system)
    style_hint = STYLE_HINTS["en" if is_en else "zh"].get(style, STYLE_HINTS["zh"]["concise"])

    if is_en:
        parts = [
            f"System: {system}",
            "",
            "## Chart Summary",
            chart_text.strip(),
            "",
            "## Structured Data (cite facts only; do not dump raw JSON)",
            chart_json,
        ]
        if hint:
            parts += ["", "## System Guidance (follow these domain rules)", hint]
        if focus:
            focus_rule = (
                "Weave these focus areas smoothly into 2–3 tight sections without forcing a separate heading for each."
                if style == "concise" and len(focus) > 3
                else "Organize your subheadings in this order, citing chart evidence first before giving your reading; open with 2–3 sentences on the overall pattern."
            )
            parts += [
                "",
                "## Focus Areas",
                "Selected directions: " + ", ".join(focus),
                focus_rule,
            ]
        if question:
            parts += ["", "## User Question", question.strip()]
        elif focus:
            parts += ["", "## User Question", "Please interpret this chart around the selected focus areas."]
        else:
            parts += ["", "## User Question", "Please give an overall reading of this chart."]
        parts += ["", "## Style & Length", style_hint]
    else:
        parts = [
            f"体系：{system}",
            "",
            "## 排盘规范文本",
            chart_text.strip(),
            "",
            "## 结构化数据（供你引用，不要复述整段 JSON）",
            chart_json,
        ]
        if hint:
            parts += ["", "## 这个体系怎么讲", hint]
        if focus:
            focus_rule = (
                "请用 2 到 3 个紧凑段落自然串起这些方向，不必为每个方向单列小标题；每个方向只讲最关键的一点。"
                if style == "concise" and len(focus) > 3
                else "请按上面的顺序组织小标题，每个方向都先引用对应盘面证据，再给出解读；未选中的方向只在确有盘面依据时用一句话带过。开头用两三句话交代整体格局。"
            )
            parts += [
                "",
                "## 解读重点",
                "用户选择了这些方向：" + "、".join(focus),
                focus_rule,
            ]
        if question:
            parts += ["", "## 用户问题", question.strip()]
        elif focus:
            parts += ["", "## 用户问题", "请围绕上述重点解读这张盘。"]
        else:
            parts += ["", "## 用户问题", "请对这张盘做一个整体解读。"]
        parts += ["", "## 表达要求", style_hint]

    return [
        {"role": "system", "content": SYSTEM_PROMPT.format(language=language)},
        {"role": "user", "content": "\n".join(parts)},
    ]
