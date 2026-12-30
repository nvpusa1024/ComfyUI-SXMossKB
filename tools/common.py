# -*- coding: utf-8 -*-
"""SXMossKB 词库公共部分：通用维度池 + 双语段落构建器。
表格要求：每个选项的提示词是超级详细的自然语言段落（不是简单单词），
中文输出与英文输出成对。措辞采用客观、纪实/临床口径。
"""
import itertools

FABRICS_ZH = ["真丝", "雪纺", "蕾丝", "缎面", "棉麻", "牛仔", "天鹅绒", "网纱", "皮革", "针织",
              "绸缎", "欧根纱", "薄纱", "电力纺", "提花", "香云纱", "罗缎", "羊绒", "丝绒", "醋酸缎",
              "桑波缎", "织锦", "蕾丝花边", "镂空针织", "半透明纱", "冰丝", "天丝", "磨毛棉", "亚麻", "罗纹针织"]
FABRICS_EN = ["silk", "chiffon", "lace", "satin", "cotton-linen", "denim", "velvet", "sheer mesh", "leather",
              "knit", "silk brocade", "organza", "tulle", "habotai", "jacquard", "gauze-dyed silk", "faille",
              "cashmere blend", "velveteen", "acetate satin", "silk damask", "brocade", "lace trim",
              "open-knit lace", "semi-sheer voile", "ice silk", "TENCEL", "brushed cotton", "linen", "ribbed knit"]

COLORS_ZH = ["纯白", "墨黑", "绯红", "桃粉", "天蓝", "藏青", "紫罗兰", "翡翠绿", "杏色", "雾灰",
             "酒红", "米白", "靛蓝", "鹅黄", "腮红粉", "月白", "黛青", "驼色", "玫红", "墨绿",
             "丁香紫", "橘焰", "银灰", "流金", "水红", "霜白", "夜蓝", "豆沙", "薄荷绿", "焦糖棕"]
COLORS_EN = ["pure white", "jet black", "crimson", "peach pink", "sky blue", "navy", "violet", "emerald green",
             "apricot", "mist grey", "wine red", "off-white", "indigo", "goose yellow", "blush pink",
             "moonlight white", "dark cyan", "camel", "rose red", "ink green", "lilac purple", "flame orange",
             "silver grey", "liquid gold", "watermelon red", "frost white", "midnight blue", "bean paste pink",
             "mint green", "caramel brown"]

DECOR_ZH = ["刺绣", "珍珠纽扣", "蕾丝滚边", "蝴蝶结", "亮片", "腰带收腰", "镂空", "高开衩", "盘扣", "扎染",
            "印花", "渐变渲染", "拼色", "串珠", "流苏", "荷叶边", "木耳边", "褶皱", "系带", "金属扣", "水钻",
            "珠片", "贴布绣", "云肩", "披帛", "立领", "对襟", "琵琶襟", "斜襟", "抹胸式"]
DECOR_EN = ["embroidery", "pearl buttons", "lace edging", "ribbon bows", "sequins", "waist-cinching belt",
            "cut-outs", "high slits", "frog closures", "tie-dye", "printed motifs", "ombre dyeing",
            "color-blocking", "beadwork", "tassels", "ruffles", "lettuce edging", "pleats", "lace-up ties",
            "metal clasps", "rhinestones", "paillettes", "appliqué", "cloud shawl", "flying shawl",
            "mandarin collar", "center-front opening", "pipa placket", "crossed-front closure",
            "strapless bandeau bodice"]

FIT_ZH = ["贴合身段，勾勒出饱满的腰臀曲线", "宽松飘逸、行走带风", "上紧下松、显出纤细腰线",
          "半掩半露、若隐若现", "层层叠叠、繁复华丽", "极简剪裁、干净利落", "尺码娇小、布料紧贴肌肤",
          "廓形宽大、衬得人物娇小", "收腰放摆、裙摆飞扬", "贴身包裹、每一处起伏都清晰可见"]
FIT_EN = ["tailored to hug the figure, tracing the waist and hip curves", "loose and flowing with every step",
          "fitted top with an easy lower half, nipped at the waist", "half-covering, half-revealing",
          "layer upon layer, opulent and elaborate", "minimalist cut, clean and sharp",
          "petite sizing, fabric clinging flush to the skin", "oversized silhouette, figure looking dainty",
          "cinched waist with a swinging hem", "body-wrapped, every contour rendered crisply visible"]

MOOD_ZH = ["整体气质古典温婉", "氛围清新明快", "沉静而不张扬", "贵气逼人", "冷艳疏离", "甜美可人",
          "复古胶片感", "禅意留白", "华丽隆重", "慵懒随性", "禁欲系制服感", "烟火气的生活感",
          "月色下的幽静感", "阳光下的通透感", "纪实感的冷静克制"]
MOOD_EN = ["the overall mood is classical and gentle", "a fresh and bright atmosphere", "quiet and understated",
           "an air of noble elegance", "cool and aloof", "sweet and endearing", "a vintage film look",
           "zen negative space", "ceremonial grandeur", "languid and easy-going", "an ascetic uniform vibe",
           "a slice-of-life warmth", "a moonlit stillness", "sunlit translucency",
           "a cool documentary restraint"]

TAIL_ZH = ["衣料随呼吸轻轻起伏，光线在上面流淌", "领口与袖口的细节被光照亮，纤毫毕现",
           "走动之间，布料贴着肌肤滑动", "褶皱里藏着阴影与高光，层次丰富",
           "织物经纬纹理与光泽变化清晰可见", "系带与扣眼的走向可辨",
           "边缘在逆光中透出一圈柔和光晕", "静态构图下服装的每一处结构都被完整交代"]
TAIL_EN = ["the fabric rises and falls softly with each breath, light flowing over it",
           "collar and cuff details catch the light in fine clarity", "as she moves, the cloth slides against the skin",
           "shadows and highlights hide inside the folds, rich in layering",
           "the weave texture and sheen stay visible", "the run of ties and buttonholes is legible",
           "the edges glow with a soft halo against the backlight",
           "in the static composition every structural detail is fully described"]

def build_para(style_zh, style_en, fabric_i, color_i, decor_i, fit_i, mood_i, tail_i, subject="主体"):
    zh = (f"{subject}身穿{style_zh}，以{FABRICS_ZH[fabric_i]}面料制成，通体呈{COLORS_ZH[color_i]}，"
          f"{DECOR_ZH[decor_i]}作为点缀细节，剪裁上{FIT_ZH[fit_i]}，{MOOD_ZH[mood_i]}。{TAIL_ZH[tail_i]}。")
    en = (f"The subject wears a {style_en}, crafted in {FABRICS_EN[fabric_i]} and rendered in {COLORS_EN[color_i]}, "
          f"accented with {DECOR_EN[decor_i]}; the cut {FIT_EN[fit_i]}, and {MOOD_EN[mood_i]}. {TAIL_EN[tail_i]}.")
    return zh, en

def dims_for(i):
    # deterministic pseudo-random spread using prime steps
    return (i * 7 % 30, i * 11 % 30, i * 13 % 30, i * 3 % 10, i * 17 % 15, i * 5 % 8)

def combo_entries(style_pairs, n, subject="主体"):
    out, seen = [], set()
    i = 0
    while len(out) < n and i < 200000:
        s = style_pairs[i % len(style_pairs)]
        d = dims_for(i)
        key = (s[0], d)
        if key not in seen:
            seen.add(key)
            zh, en = build_para(s[0], s[1], *d, subject=subject)
            name = f"{s[0]}·{FABRICS_ZH[d[0]]}·{COLORS_ZH[d[1]]}"
            out.append({"name": name, "zh": zh, "en": en})
        i += 1
    return out

def combo_plain(styles, n, tmpl_zh, tmpl_en, extra=None):
    """Template-based paragraphs: each entry uses its own dimension slot.
    Templates may use {s} {f} {c} {d} {fit} {mood} {tail} {name} {name_en} and any
    keys passed in `extra` (e.g. {end}).
    """
    extra = extra or {}
    out, seen = [], set()
    i = 0
    while len(out) < n and i < 200000:
        s = styles[i % len(styles)]
        f, c, dsc = (i * 7) % 30, (i * 11) % 30, (i * 13) % 30
        key = (s[0], f, c, dsc, i % 10, i % 15, i % 8)
        if key not in seen:
            seen.add(key)
            kw = dict(s=s[0], f=FABRICS_ZH[f], c=COLORS_ZH[c], d=DECOR_ZH[dsc],
                      fit=FIT_ZH[i % 10], mood=MOOD_ZH[i % 15], tail=TAIL_ZH[i % 8],
                      name=s[0], name_en=s[1], subject="主体")
            kw_en = dict(s=s[1], f=FABRICS_EN[f], c=COLORS_EN[c], d=DECOR_EN[dsc],
                         fit=FIT_EN[i % 10], mood=MOOD_EN[i % 15], tail=TAIL_EN[i % 8],
                         name=s[1], name_en=s[1], subject="The subject")
            kw.update(extra)
            kw_en.update({k: v for k, v in extra.items()})
            name = f"{s[0]}·{FABRICS_ZH[f]}·{COLORS_ZH[c]}"
            out.append({"name": name, "zh": tmpl_zh.format(**kw), "en": tmpl_en.format(**kw_en)})
        i += 1
    return out

def hand(entries):
    """entries: list of (name, zh, en) tuples -> normalized dict list."""
    return [{"name": n, "zh": z, "en": e} for (n, z, e) in entries]
