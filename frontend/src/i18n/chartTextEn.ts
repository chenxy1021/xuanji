/**
 * 将后端生成的中文排盘 Markdown（envelope.text）在英文界面下转换为自然英文，
 * 保留专业汉字术语（如干支、星曜、卦名）并用英文解释结构与标签。
 */

const HEADING_MAP: [RegExp, string][] = [
  [/^# 西方占星本命盘$/gm, '# Western Astrology Natal Chart'],
  [/^# 四柱八字命盘$/gm, '# Four Pillars (Bazi) Natal Chart'],
  [/^# 紫微斗数命盘$/gm, '# Zi Wei Dou Shu Natal Chart'],
  [/^# 奇门终身局$/gm, '# Qi Men Lifelong Chart'],
  [/^# 八字合盘$/gm, '# Bazi Synastry Chart'],
  [/^# 紫微合盘$/gm, '# Zi Wei Synastry Chart'],
  [/^# 六爻纳甲$/gm, '# Liu Yao (Six Lines) Hexagram'],
  [/^# 梅花易数$/gm, '# Meihua Yishu Hexagram'],
  [/^# 塔罗牌$/gm, '# Tarot Spread'],
  [/^# 孔明神卦$/gm, '# Kongming Oracle'],
  [/^# MBTI.*$/gm, '# MBTI Personality Profile'],
  [/^## 三要素$/gm, '## Core Trio (Sun · Moon · Rising)'],
  [/^## 行星落座$/gm, '## Planetary Placements'],
  [/^## 主要相位$/gm, '## Major Aspects'],
  [/^## 元素与模式平衡（日月与内行星）$/gm, '## Elements & Modalities (Luminaries & Inner Planets)'],
  [/^## 降级说明$/gm, '## Fallback Notice'],
  [/^## 基本信息$/gm, '## Birth & Chart Info'],
  [/^## 输入$/gm, '## Input'],
  [/^## 四柱$/gm, '## Four Pillars'],
  [/^## 五行$/gm, '## Five Elements'],
  [/^## 神煞$/gm, '## Auxiliary Stars (Shen Sha)'],
  [/^## 大运$/gm, '## Luck Cycles (Da Yun)'],
  [/^## 流年$/gm, '## Annual Cycles (Liu Nian)'],
  [/^## 命盘总览$/gm, '## Chart Overview'],
  [/^## 十二宫$/gm, '## Twelve Palaces'],
  [/^## 格局$/gm, '## Detected Patterns'],
  [/^## 核心论断$/gm, '## Key Takeaways'],
  [/^## 盘面依据$/gm, '## Chart Evidence'],
  [/^## 现实建议$/gm, '## Practical Advice'],
  [/^## 三宫用神$/gm, '## Three Palace Anchors'],
  [/^## 九宫$/gm, '## Nine Palaces'],
  [/^## 双方信息$/gm, '## Both Charts'],
  [/^## 互动与冲合$/gm, '## Interactions & Resonance'],
  [/^## 本卦$/gm, '## Primary Hexagram'],
  [/^## 互卦$/gm, '## Nuclear Hexagram'],
  [/^## 变卦$/gm, '## Changed Hexagram'],
  [/^## 体用生克$/gm, '## Body / Use Five-Element Interaction'],
  [/^## 牌面$/gm, '## Drawn Cards'],
  [/^## 签文$/gm, '## Oracle Poem'],
  [/^## 四维倾向$/gm, '## Four Dimensions'],
]

const TERM_REPLACEMENTS: [RegExp, string][] = [
  [/\| 行星 \| 星座 \| 度数 \| 宫位 \| 逆行 \|/g, '| Planet | Sign | Degree | House | Rx |'],
  [/出生时刻（当地）：/g, 'Birth time (local): '],
  [/换算 UTC：/g, 'UTC time: '],
  [/出生地：/g, 'Birthplace: '],
  [/黄道：/g, 'Zodiac: '],
  [/；分宫制：/g, '; House system: '],
  [/热带黄道/g, 'Tropical Zodiac'],
  [/恒星黄道/g, 'Sidereal Zodiac'],
  [/普拉西度/g, 'Placidus'],
  [/不可用（缺少出生时刻或出生地）/g, 'Unavailable (missing birth time or place)'],
  [/元素：/g, 'Elements: '],
  [/模式：/g, 'Modalities: '],
  [/容许度 /g, 'orb '],
  [/以上为星历计算结果，解读时不得改写行星落座与相位。/g, 'Computed from ephemeris data; planetary placements and aspects are fixed facts.'],
  [/太阳/g, 'Sun'],
  [/月亮/g, 'Moon'],
  [/水星/g, 'Mercury'],
  [/金星/g, 'Venus'],
  [/火星/g, 'Mars'],
  [/木星/g, 'Jupiter'],
  [/土星/g, 'Saturn'],
  [/天王星/g, 'Uranus'],
  [/海王星/g, 'Neptune'],
  [/冥王星/g, 'Pluto'],
  [/上升/g, 'Rising'],
  [/天顶/g, 'Midheaven'],
  [/合相/g, 'Conjunction'],
  [/三分相/g, 'Trine'],
  [/六分相/g, 'Sextile'],
  [/四分相/g, 'Square'],
  [/对冲/g, 'Opposition'],
  [/白羊/g, 'Aries'],
  [/金牛/g, 'Taurus'],
  [/双子/g, 'Gemini'],
  [/巨蟹/g, 'Cancer'],
  [/狮子/g, 'Leo'],
  [/处女/g, 'Virgo'],
  [/天秤/g, 'Libra'],
  [/天蝎/g, 'Scorpio'],
  [/射手/g, 'Sagittarius'],
  [/摩羯/g, 'Capricorn'],
  [/水瓶/g, 'Aquarius'],
  [/双鱼/g, 'Pisces'],
  [/\| 是 \|/g, '| Rx |'],
]

export function translateChartMarkdown(raw: string, system: string): string {
  let out = raw
  for (const [pattern, replacement] of HEADING_MAP) {
    out = out.replace(pattern, replacement)
  }
  if (system === 'astrology') {
    for (const [pattern, replacement] of TERM_REPLACEMENTS) {
      out = out.replace(pattern, replacement)
    }
  }
  return out
}
