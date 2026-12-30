# -*- coding: utf-8 -*-
"""发色词库：发色≥10种（必含黑色）+ 头发长短≥10种（段落式中英双语）。"""

COLORS = [
    ("黑色", "black"),
    ("自然黑亮", "natural glossy black"),
    ("乌黑浓墨", "ink black"),
    ("深棕", "dark brown"),
    ("浅棕", "light brown"),
    ("亚麻金", "flaxen gold"),
    ("蜜糖金", "honey gold"),
    ("白金", "platinum"),
    ("红棕", "reddish brown"),
    ("酒红", "wine red"),
    ("银灰", "silver gray"),
    ("灰白", "ash gray"),
    ("蓝黑", "blue-black"),
    ("墨绿", "dark green"),
    ("粉紫", "pink purple"),
]

LENGTHS = [
    ("光头", "shaved head"),
    ("寸头（3–6毫米）", "crew cut, 3-6 mm"),
    ("齐耳短发", "ear-length short hair"),
    ("及颈短发", "neck-length short hair"),
    ("及肩长度", "shoulder length"),
    ("及锁骨长度", "collarbone length"),
    ("过肩至胸", "past the shoulders to the chest"),
    ("及腰长度", "waist length"),
    ("及臀长度", "hip length"),
    ("过膝长度", "past the knee"),
    ("及踝长度", "ankle length"),
    ("拖地长度", "floor length"),
    ("不对称长度（前短后长）", "asymmetric length, short front long back"),
]

TEXTURE_ZH = ["发丝顺直、表面反光均匀", "发丝微卷、光泽偏哑", "发量偏厚、层次分明",
              "发量偏薄、贴头皮", "发尾有自然分叉", "发丝带细绒毛、逆光边缘发亮",
              "发丝湿润、成束贴合", "发丝干燥、静电飞起", "发丝粗细不均、有自然蓬松",
              "发丝整齐、分缝笔直"]
TEXTURE_EN = ["strands straight with even sheen", "slightly wavy with matte sheen",
             "thick with clear layers", "thin and flat against the scalp",
             "ends naturally split", "fine flyaways lit by rim light",
             "damp strands clumped together", "dry strands lifted by static",
             "uneven thickness with natural volume", "tidy strands with a straight parting"]

ROOT_ZH = ["发根处颜色与发中段一致", "发根比发尾略深，形成自然渐变",
           "发根处可见新生长出的原生色", "发根处有分缝露出头皮，颜色过渡真实",
           "发根被光线照亮，色彩饱和度最高"]
ROOT_EN = ["root tone matches the mid-lengths", "roots read darker than the ends in a natural gradation",
           "new growth shows the original native tone at the root",
           "the parting exposes the scalp, colour transition reads honestly",
           "roots are lit and hold the highest colour saturation"]


def gen_colors():
    out = []
    for i, (zn, en) in enumerate(COLORS):
        tz, te = TEXTURE_ZH[i % len(TEXTURE_ZH)], TEXTURE_EN[i % len(TEXTURE_EN)]
        rz, re = ROOT_ZH[i % len(ROOT_ZH)], ROOT_EN[i % len(ROOT_EN)]
        out.append({
            "name": zn,
            "zh": (f"发色为{zn}：{tz}，{rz}，"
                   f"色块在面部与肩线的投影里保持统一，发丝边缘在强光下轮廓清晰，整体颜色交代完整。"),
            "en": (f"The hair colour is {en}: {te}, {re}, the colour block stays consistent "
                   f"in the shadow across the face and shoulder line, strand edges read clean "
                   f"under strong light, the colour is stated completely."),
        })
    return out


def gen_lengths():
    out = []
    for i, (zn, en) in enumerate(LENGTHS):
        tz, te = TEXTURE_ZH[i % len(TEXTURE_ZH)], TEXTURE_EN[i % len(TEXTURE_EN)]
        out.append({
            "name": zn,
            "zh": (f"头发长度为{zn}：发尾落点位置明确，与耳、肩、腰、膝等参考线形成可测量的"
                   f"比例关系，发丝垂坠与摆动按该长度完整交代，{tz}，前后层次与遮挡关系清晰。"),
            "en": (f"The hair length is {en}: the hair-end position is explicit, forming a "
                   f"measurable proportion against the ear, shoulder, waist or knee reference "
                   f"lines, drape and swing stated fully for this length, {te}, front and back "
                   f"layering and occlusion clear."),
        })
    return out


def gen_all():
    assert len(COLORS) >= 10, len(COLORS)
    assert any(c[0] == "黑色" for c in COLORS), "黑色必须存在"
    assert len(LENGTHS) >= 10, len(LENGTHS)
    return {
        "发色选项": {
            "发色（≥10种，含黑色）": gen_colors(),
            "头发长短（≥10种）": gen_lengths(),
        }
    }


if __name__ == "__main__":
    for sub, lst in gen_all().items():
        print(sub, len(lst))
        print("  ", lst[0]["zh"])
