# -*- coding: utf-8 -*-
"""服装类词库：全身服装/上衣/下装/鞋子/丝袜/胸罩/内裤。
数量严格按表格要求：各子类≥100（鞋子各子类≥10、中国古风鞋≥50、赤脚1条、裸足10条）。
每条为双语段落式提示词（用维度组合保证条目互不重复）。"""
from common import (combo_plain, MOOD_ZH, MOOD_EN, FIT_ZH, FIT_EN, DECOR_ZH, DECOR_EN,
                    FABRICS_ZH, FABRICS_EN, COLORS_ZH, COLORS_EN, TAIL_ZH, TAIL_EN)

FULL = {
    "汉服古风类": (100, [("齐胸襦裙", "chest-high ruqun"), ("齐腰襦裙", "waist-high ruqun"),
        ("大袖衫礼服", "grand-sleeve ceremonial robe"), ("曲裾", "quju deep-hem robe"),
        ("直裾", "zhiju straight-hem robe"), ("明制袄裙", "Ming-style aoqun"),
        ("宋制褙子长裙", "Song-style beizi long skirt"), ("唐制坦领裙", "Tang-style spoon-collar skirt"),
        ("魏晋广袖流仙裙", "Wei-Jin flowing immortal dress"), ("唐制圆领袍", "Tang round-collar robe")]),
    "旗袍类": (100, [("开衩旗袍", "slit qipao"), ("长款旗袍", "full-length qipao"),
        ("短款旗袍", "mini qipao"), ("改良旗袍", "modernized qipao"), ("蕾丝旗袍", "lace qipao"),
        ("丝绒旗袍", "velvet qipao"), ("刺绣旗袍", "embroidered qipao"),
        ("倒大袖旗袍", "wide-cuff 1920s qipao")]),
    "连衣裙": (100, [("A字连衣裙", "A-line dress"), ("收腰连衣裙", "waist-cinched dress"),
        ("衬衫连衣裙", "shirt dress"), ("针织连衣裙", "knit dress"), ("吊带连衣裙", "slip dress"),
        ("泡泡袖连衣裙", "puff-sleeve dress"), ("茶歇裙", "tea dress"),
        ("伞摆连衣裙", "umbrella-hem dress")]),
    "真空背带裤": (100, [("真空背带裤（内无衣物）", "commando overalls (nothing underneath)"),
        ("工装背带裤", "cargo overalls"), ("牛仔背带裤", "denim overalls"),
        ("背带短裤", "overall shorts"), ("灯芯绒背带裤", "corduroy overalls"),
        ("连体背带长裤", "one-piece overall trousers")]),
    "真空连体裙": (100, [("真空连体裙（内无衣物）", "commando one-piece dress (nothing underneath)"),
        ("针织连体裙", "knit one-piece dress"), ("衬衫式连体裙", "shirt-style one-piece dress"),
        ("T恤连体裙", "T-shirt one-piece dress"), ("包臀连体裙", "bodycon one-piece dress")]),
    "真空背带裙": (100, [("真空背带裙（内无衣物）", "commando pinafore (nothing underneath)"),
        ("百褶背带裙", "pleated pinafore"), ("牛仔背带裙", "denim pinafore"),
        ("针织背带裙", "knit pinafore"), ("工装背带裙", "cargo pinafore")]),
    "紧身服": (100, [("连体紧身衣", "bodysuit"), ("紧身裙装", "bodycon dress"),
        ("紧身衣裤套装", "tight top-and-bottom set"), ("乳胶紧身衣", "latex catsuit"),
        ("罗纹针织紧身套装", "ribbed knit tight set")]),
    "真空围裙装": (100, [("真空围裙（内无衣物）", "commando apron (nothing underneath)"),
        ("半身围裙", "waist apron"), ("挂脖围裙", "halter apron"), ("女仆围裙", "maid apron"),
        ("咖啡师围裙", "barista apron")]),
    "只穿着单一围裙装": (100, [("仅一条围裙", "a single apron only"),
        ("仅一条长围裙", "a single long apron only"),
        ("仅一条蕾丝边围裙", "a single lace-trimmed apron only")]),
    "深V连衣裙": (100, [("深V连衣裙", "deep-V dress"), ("深V针织裙", "deep-V knit dress"),
        ("深V衬衫裙", "deep-V shirt dress"), ("深V缎面裙", "deep-V satin dress")]),
    "深V礼服-开衩至腹部处": (100, [("深V开衩至腹部处的礼服", "gown with V-plunge to the abdomen"),
        ("深V开衩至腹部处的晚礼服", "evening gown, V-plunge to abdomen")]),
    "深V礼服-至阴部处": (100, [("深V至阴部处的礼服", "gown with V-plunge down to the pubic area"),
        ("深V至阴部处的针织长裙", "knit maxi with V-plunge to the pubic area")]),
    "深V礼服-至阴毛处": (100, [("深V至阴毛处的礼服", "gown with V-plunge down to the pubic hair"),
        ("深V至阴毛处的曳地长裙", "train-length dress, V-plunge to the pubic hair")]),
    "牛仔装": (100, [("牛仔套装", "denim suit"), ("牛仔裹身裙", "denim wrap dress"),
        ("牛仔露脐套装", "denim crop set"), ("背带式牛仔裙", "strap denim skirt")]),
    "休闲装": (100, [("卫衣休闲套装", "sweatshirt casual set"), ("T恤牛仔裤套装", "tee-and-jeans set"),
        ("针织开衫套装", "cardigan set"), ("运动休闲套装", "athleisure set")]),
    "裸背装": (100, [("露背连衣裙", "backless dress"), ("露背上衣配半裙", "backless top with skirt"),
        ("系带露背裙", "halter-back dress"), ("大露背针织裙", "open-back knit dress")]),
    "裸背开衩至肛门处": (100, [("裸背开衩至肛门处的长裙", "back-open dress slitted to the anus"),
        ("裸背系带至肛门处的裙装", "halter dress open to the anus")]),
    "裸背开衩至尾骨处": (100, [("裸背开衩至尾骨处的长裙", "back-open dress slitted to the tailbone"),
        ("裸背深开到尾骨的礼服", "gown open at the back to the tailbone")]),
    "裸背至薄纱装（含古风）": (100, [("裸背薄纱裙", "backless gauze dress"),
        ("裸背薄纱长裙", "backless gauze maxi"),
        ("裸背薄纱汉服风裙", "backless gauze hanfu-style dress")]),
    "透视装": (100, [("全透视连衣裙", "fully sheer dress"), ("半透视衬衫裙", "semi-sheer shirt dress"),
        ("透视针织裙", "sheer knit dress"), ("透视薄纱长裙", "sheer gauze maxi")]),
    "瑜伽服": (100, [("瑜伽裤套装", "yoga pants set"), ("连体瑜伽服", "one-piece yoga suit"),
        ("高腰瑜伽裤配运动内衣", "high-waist yoga pants with sports bra")]),
    "运动服": (100, [("运动套装", "tracksuit"), ("短款运动背心配紧身裤", "crop sports bra with leggings"),
        ("网球裙运动装", "tennis-dress sport set"), ("跑步速干套装", "running quick-dry set")]),
    "体操服": (100, [("连体体操服", "one-piece leotard"), ("长袖体操服", "long-sleeve leotard"),
        ("带裙摆体操服", "leotard with skirt"), ("高叉体操服", "high-cut leotard")]),
    "僧侣装": (100, [("僧袍", "monk robe"), ("素色僧袍", "plain-toned monk robe"),
        ("薄纱禅意僧袍", "gauze zen monk robe")]),
    "道士装": (100, [("道袍", "Taoist robe"), ("青色道袍", "cyan Taoist robe"),
        ("素白道袍", "white Taoist robe"), ("鹤氅道袍", "crane-plume Taoist robe")]),
    "全世界各种职业的服装": (100, [("医生白大褂套装", "doctor's white-coat set"), ("护士服", "nurse uniform"),
        ("空乘制服", "flight attendant uniform"), ("警察制服", "police uniform"),
        ("教师职业套装", "teacher business suit"), ("OL衬衫包臀裙", "office shirt and pencil skirt"),
        ("女仆装", "maid outfit"), ("咖啡店员装", "cafe staff outfit"),
        ("花艺师围裙装", "florist apron outfit"), ("消防员制服", "firefighter uniform"),
        ("军人礼服", "military dress uniform"), ("法官袍", "judge's robe"),
        ("画家工装", "painter's workwear"), ("图书管理员套装", "librarian set"),
        ("邮递员制服", "postal carrier uniform")]),
}

TOP = {
    "汉服古风类上衣": (100, [("交领上襦", "cross-collar shangru"), ("对襟衫", "center-opening jacket"),
        ("褙子", "beizi jacket"), ("半臂", "half-sleeve banbi"), ("比甲", "bijia vest")]),
    "紧身服上衣": (100, [("紧身长袖上衣", "tight long-sleeve top"),
        ("紧身短袖上衣", "tight short-sleeve top"), ("紧身吊带", "tight camisole")]),
    "真空围裙装上衣": (100, [("真空围裙（作上装穿法）", "commando apron worn as top"),
        ("挂脖围裙上装", "halter apron top")]),
    "只穿着单一围裙装上衣": (100, [("仅一件围裙作上装", "a single apron as the only top")]),
    "深V连衣裙上衣部分": (100, [("深V连衣裙上身", "deep-V dress bodice")]),
    "深V礼服上衣部分": (100, [("深V礼服上身", "deep-V gown bodice")]),
    "牛仔装上衣": (100, [("牛仔衬衫", "denim shirt"), ("牛仔吊带背心", "denim camisole"),
        ("牛仔短外套", "cropped denim jacket")]),
    "休闲装上装": (100, [("宽松卫衣", "oversized sweatshirt"), ("白T恤", "white tee"),
        ("针织开衫", "knit cardigan"), ("polo衫", "polo shirt")]),
    "裸背装上装": (100, [("露背吊带", "backless cami"), ("系带露背上衣", "strappy backless top"),
        ("大露背衬衫", "open-back shirt")]),
    "裸背开衩至肛门处上衣": (100, [("后背开到肛门的长上衣", "top open at the back to the anus")]),
    "裸背开衩至尾骨处上衣": (100, [("后背开到尾骨的上衣", "top open at the back to the tailbone")]),
    "裸背至薄纱装上装": (100, [("薄纱露背上衣", "gauze backless top")]),
    "透视装上装": (100, [("全透视上衣", "fully sheer top"), ("半透视罩衫", "semi-sheer blouse")]),
    "瑜伽服上装": (100, [("运动内衣", "sports bra"), ("瑜伽短上衣", "cropped yoga top")]),
    "运动服上装": (100, [("运动背心", "athletic vest"), ("速干短袖", "quick-dry tee"),
        ("连帽运动外套", "hooded track jacket")]),
    "全世界各种职业服装的上衣部分": (100, [("白大褂", "white coat"), ("制服西装外套", "suit blazer"),
        ("水手服上衣", "sailor top"), ("工装衬衫", "workwear shirt")]),
}

BOTTOM = {
    "短裤": (100, [("古风短裤", "hanfu-style shorts"), ("透视短裤", "sheer shorts"),
        ("紧身短裤", "tight shorts"), ("运动短裤", "sport shorts"), ("瑜伽短裤", "yoga shorts"),
        ("薄纱短裤", "gauze shorts")]),
    "短裙": (100, [("古风短裙", "hanfu-style mini skirt"), ("透视短裙", "sheer mini skirt"),
        ("紧身短裙", "tight mini skirt"), ("运动短裙", "sport skort"), ("瑜伽短裙", "yoga skort"),
        ("薄纱短裙", "gauze mini skirt")]),
    "长裤": (100, [("古风长裤", "hanfu-style trousers"), ("透视长裤", "sheer trousers"),
        ("紧身长裤", "tight trousers"), ("运动长裤", "sport trousers"), ("瑜伽长裤", "yoga leggings"),
        ("薄纱长裤", "gauze trousers")]),
    "齐屄短裤（裤长在阴蒂水平）": (100, [("齐屄短裤", "crotch-length hot pants"),
        ("古风齐屄短裤", "hanfu-style crotch-length shorts"),
        ("透视齐屄短裤", "sheer crotch-length shorts"),
        ("紧身齐屄短裤", "tight crotch-length shorts"),
        ("运动齐屄短裤", "sport crotch-length shorts"),
        ("瑜伽齐屄短裤", "yoga crotch-length shorts"), ("薄纱齐屄短裤", "gauze crotch-length shorts")]),
    "齐屄短裙（裙长在阴蒂水平）": (100, [("齐屄短裙", "crotch-length mini skirt"),
        ("古风齐屄短裙", "hanfu-style crotch-length mini"),
        ("透视齐屄短裙", "sheer crotch-length mini"),
        ("紧身齐屄短裙", "tight crotch-length mini"),
        ("运动齐屄短裙", "sport crotch-length skort"),
        ("瑜伽齐屄短裙", "yoga crotch-length skort"), ("薄纱齐屄短裙", "gauze crotch-length mini")]),
}

SHOES = {
    "赤脚": (1, [("赤脚", "barefoot")]),
    "运动鞋": (10, [("白色运动鞋", "white sneakers"), ("复古跑鞋", "retro runners"),
        ("厚底老爹鞋", "chunky dad sneakers"), ("帆布运动鞋", "canvas trainers"),
        ("高帮运动鞋", "high-top sneakers")]),
    "平板鞋": (10, [("小白平板鞋", "white platform shoes"), ("帆布平板鞋", "canvas platforms"),
        ("厚底乐福平板鞋", "chunky loafer platforms"), ("魔术贴平板鞋", "strap platform shoes"),
        ("玛丽珍平板鞋", "mary-jane platforms")]),
    "皮鞋": (10, [("英伦小皮鞋", "british leather shoes"), ("乐福皮鞋", "loafers"),
        ("系带牛津鞋", "lace-up oxfords"), ("方头皮鞋", "square-toe leather shoes"),
        ("漆皮小皮鞋", "patent leather shoes")]),
    "高跟鞋": (10, [("尖头细高跟", "pointed stilettos"), ("粗高跟", "chunky heels"),
        ("防水台高跟", "platform heels"), ("缎面高跟", "satin heels"),
        ("细带高跟凉鞋", "strap heels")]),
    "休闲鞋": (10, [("帆布休闲鞋", "canvas casual shoes"), ("一脚蹬休闲鞋", "slip-ons"),
        ("勃肯休闲鞋", "birken-style casuals"), ("老爹休闲鞋", "dad casual shoes"),
        ("编织面休闲鞋", "woven-leather casuals")]),
    "水晶高跟鞋": (10, [("透明水晶细高跟", "clear crystal stilettos"),
        ("水钻水晶高跟", "rhinestone crystal heels"), ("冰晶粗高跟", "ice-crystal block heels"),
        ("渐变水晶高跟", "ombre crystal heels"), ("蝴蝶结水晶高跟", "bow-topped crystal heels")]),
    "靴子": (10, [("过膝长靴", "over-the-knee boots"), ("及踝短靴", "ankle boots"),
        ("马丁靴", "martens-style boots"), ("系带高筒靴", "lace-up tall boots"),
        ("西部牛仔靴", "western boots")]),
    "拖鞋": (10, [("毛绒拖鞋", "plush slippers"), ("一字拖", "slide slippers"),
        ("绑带家居拖", "strappy house slippers"), ("厚底棉拖", "platform padded slippers"),
        ("缎面拖鞋", "satin slippers")]),
    "中国古风类鞋子": (50, [("绣花弓鞋", "embroidered bow shoes"), ("翘头履", "upturned-toe slippers"),
        ("云头履", "cloud-head slippers"), ("木屐", "wooden clogs"),
        ("绣缎布鞋", "embroidered satin cloth shoes"), ("锦缎旗鞋", "brocade banner shoes"),
        ("系带绣鞋", "lace-up embroidered shoes"), ("珠饰绣履", "beaded embroidered slippers"),
        ("素面布履", "plain cloth slippers"), ("缎面绣花履", "satin embroidered slippers")]),
}

SOCKS = (100, [("长筒丝袜", "thigh-high stockings"), ("连裤丝袜", "pantyhose"),
    ("中筒袜", "mid-calf socks"), ("过膝袜", "over-knee socks"), ("吊带丝袜", "garter stockings"),
    ("网袜", "fishnet stockings"), ("无缝丝袜", "seamless stockings"),
    ("后背线丝袜", "back-seam stockings")])

BRAS = (100, [("软杯胸罩", "soft-cup bra"), ("硬杯胸罩", "padded bra"),
    ("无肩带胸罩", "strapless bra"), ("三角杯胸罩", "triangle bra"), ("全罩杯胸罩", "full-cup bra"),
    ("半杯胸罩", "demi bra"), ("蕾丝胸罩", "lace bra"), ("运动胸罩", "sports bra")])

PANTIES = (100, [("低腰内裤", "low-rise panties"), ("中腰内裤", "mid-rise panties"),
    ("丁字裤", "thong"), ("比基尼裤", "bikini briefs"), ("蕾丝内裤", "lace panties"),
    ("纯棉内裤", "cotton panties"), ("系带内裤", "side-tie panties"),
    ("开裆内裤", "open-gusset panties")])

TPL_FULL_ZH = "{subject}身穿{name}，以{f}面料制成，通体呈{c}，{d}作为点缀细节，剪裁上{fit}，{mood}。{tail}。"
TPL_FULL_EN = "The subject wears a {name_en}, crafted in {f} and rendered in {c}, accented with {d}; the cut {fit}, and {mood}. {tail}."
TPL_TOP_ZH = "上身上装为{name}，{f}质地、{c}色，{d}沿领口与前襟排布，版型{fit}，整体{mood}。{tail}。"
TPL_TOP_EN = "The upper garment is a {name_en} of {f} in {c}, {d} running along the collar and front placket, the fit {fit}, overall {mood}. {tail}."
TPL_BOTTOM_ZH = "下身为{name}，{f}面料、{c}色，{d}作为细节，版型{fit}，走动时布料贴着腿线与胯线滑动，{mood}。{tail}。"
TPL_BOTTOM_EN = "The lower half is a {name_en} in {f} and {c}, detailed with {d}; the fit {fit}, fabric sliding along the leg and hip lines as she walks, overall {mood}. {tail}."
TPL_SHOE_ZH = "脚上穿着{name}，{f}制、{c}色，{d}作为细节装饰，鞋型{fit}，上脚{mood}。{tail}。"
TPL_SHOE_EN = "She wears {name_en}, made of {f} in {c}, detailed with {d}; the shape sits {fit}, and {mood}. {tail}."
TPL_SOCK_ZH = "腿上穿着{name}，{f}材质、{c}色，透过薄薄一层织物能看见肌肤的温度与起伏，袜口在{d}处轻轻收束，走动时织物贴着肌肉滑动，{fit}，{mood}。{tail}。"
TPL_SOCK_EN = "She wears {name_en} in {f} and {c}, warmth and contours of the skin readable through the thin weave, the cuff gathering at the {d}, fabric sliding over muscle as she walks, the fit {fit}, and {mood}. {tail}."
TPL_BRA_ZH = "上身只穿一件{name}，{f}质地、{c}色，{d}沿罩杯边缘排布，托起{fit}的胸线，肩带走向清晰，{mood}。{tail}。"
TPL_BRA_EN = "Her upper body wears only a {name_en} of {f} in {c}, {d} lining the cup edges, lifting a bust with a fit that is {fit}, strap run clearly legible, overall {mood}. {tail}."
TPL_PANTY_ZH = "下身只穿一条{name}，{f}材质、{c}色，{d}沿腰边排布，布料贴着耻骨与胯线，{fit}，整体{mood}。{tail}。"
TPL_PANTY_EN = "Her lower half wears only a {name_en} in {f} and {c}, {d} running along the waistband, fabric lying over the pubic bone and hip lines, the fit {fit}, overall {mood}. {tail}."

BARE_SKIN_ZH = ["自然白皙", "健康小麦", "冷白", "蜜色", "粉白", "橄榄色", "瓷白",
                "暖黄色", "苍白", "日晒后的渐变", "足底粉白", "脚踝偏白而足背偏深",
                "薄透的浅粉", "偏深的棕调", "均匀的奶白"]
BARE_SKIN_EN = ["naturally fair", "healthy wheat", "cool white", "honey", "pinkish white",
                "olive", "porcelain", "warm yellow", "pale", "sun-graduated",
                "pale pink on the sole", "pale at the ankle and deeper across the instep",
                "sheer light pink", "deeper brown tone", "even milky white"]
BARE_STANCE_ZH = ["重心落在脚跟与跖骨，站姿稳定", "足弓的弓形线条清楚", "趾形并拢自然",
                  "脚尖朝向略偏外", "脚尖内收，朝向正前", "站立时脚趾微微抓地",
                  "行走时脚跟先着地", "足弓支撑清晰可见"]
BARE_STANCE_EN = ["weight settled on the heel and metatarsals, stance stable",
                  "the arch line of the foot is clearly readable", "toes held naturally together",
                  "toes pointing slightly outward", "toes converged, facing straight ahead",
                  "toes gently gripping the ground when standing",
                  "heel striking first while walking", "arch support legible in detail"]
BARE_TAIL_ZH = ["皮肤纹理、趾缝与脚踝骨点在光下交代清楚", "脚背的静脉与肌腱走向可辨",
                "光线在足弓凹陷处形成明暗分布", "趾甲的反光与皮肤反光层次分明",
                "赤足的轮廓在逆光中清晰可见", "足部与地面接触的压力形变真实"]
BARE_TAIL_EN = ["skin texture, toe gaps and ankle bones read clearly under light",
                "veins and tendons across the instep are distinguishable",
                "light forms a clear light-and-shadow split inside the arch hollow",
                "the sheen of the nails and of the skin layer separately",
                "the bare-foot outline stays crisp against backlight",
                "the pressure deformation where the foot meets the ground is believable"]


def plunge_entries(styles, n, kind, endpoint=None):
    """深V / 裸背专用句式：开口「从……一路开到……」，一路到底，中途不断开。
    kind='v' → 深V自胸口一路开到{end}处；kind='back' → 裸背开衩自肩背一路开到{end}处。
    措辞为版型/剪裁与光影的客观描述。"""
    out, seen = [], set()
    i = 0
    while len(out) < n and i < 200000:
        s = styles[i % len(styles)]
        f, c, dsc = (i * 7) % 30, (i * 11) % 30, (i * 13) % 30
        key = (s[0], f, c, dsc, i % 10, i % 15, i % 8)
        if key in seen:
            i += 1
            continue
        seen.add(key)
        if isinstance(endpoint, tuple):
            end_zh, end_en = endpoint
        else:
            end_zh = endpoint or POOL_END_ZH[kind][i % len(POOL_END_ZH[kind])]
            end_en = endpoint or POOL_END_EN[kind][i % len(POOL_END_EN[kind])]
        mz, me = MOOD_ZH[i % 15], MOOD_EN[i % 15]
        tz, te = TAIL_ZH[i % 8], TAIL_EN[i % 8]
        if kind == "v":
            zh = (f"主体身穿{s[0]}，深V领自胸口一路开到{end_zh}处，中途没有任何间断；"
                   f"开口以{FABRICS_ZH[f]}制成，通体呈{COLORS_ZH[c]}，边缘用{DECOR_ZH[dsc]}收边，"
                   f"开口随呼吸与身体起伏自然张合，剪裁上{FIT_ZH[i % 10]}，{mz}。{tz}。")
            en = (f"The subject wears a {s[1]}; the V-plunge runs all the way from the chest down to the {end_en}, "
                   f"unbroken along the whole length, made of {FABRICS_EN[f]} in {COLORS_EN[c]}, edged with "
                   f"{DECOR_EN[dsc]}, opening and closing naturally with each breath, the cut {FIT_EN[i % 10]}, "
                   f"overall {me}. {te}.")
        else:
            zh = (f"主体身穿{s[0]}，裸背开衩自肩胛处一路开到{end_zh}处，中途没有任何间断；"
                   f"背部布料以{FABRICS_ZH[f]}制成，通体呈{COLORS_ZH[c]}，开口边缘用{DECOR_ZH[dsc]}收边，"
                   f"背线在光下从肩到开口末端完整可见，剪裁上{FIT_ZH[i % 10]}，{mz}。{tz}。")
            en = (f"The subject wears a {s[1]}; the open back runs all the way from the shoulder blades down to the "
                  f"{end_en}, unbroken along the whole length, in {FABRICS_EN[f]} and {COLORS_EN[c]}, edged with "
                  f"{DECOR_EN[dsc]}, the back line fully visible from shoulder to the end of the opening under light, "
                  f"the cut {FIT_EN[i % 10]}, overall {me}. {te}.")
        name = f"{s[0]}·{FABRICS_ZH[f]}·{COLORS_ZH[c]}"
        out.append({"name": name, "zh": zh, "en": en})
        i += 1
    return out


POOL_END_ZH = {"v": ["腰际", "肚脐", "腹部", "胸口以下", "胯骨上沿"], "back": ["脊柱中段", "腰窝", "尾骨", "肩胛下沿"]}
POOL_END_EN = {"v": ["the waist", "the navel", "the abdomen", "below the chest", "the upper hip line"],
               "back": ["the mid-spine", "the lower back dimples", "the tailbone", "below the shoulder blades"]}


def barefoot_entries(n=10):
    out = []
    for i in range(n):
        sz, se = BARE_SKIN_ZH[i % 15], BARE_SKIN_EN[i % 15]
        tz, te = BARE_STANCE_ZH[i % 8], BARE_STANCE_EN[i % 8]
        lz, le = BARE_TAIL_ZH[i % 6], BARE_TAIL_EN[i % 6]
        mz, me = MOOD_ZH[i % 15], MOOD_EN[i % 15]
        name = f"裸足·{sz}"
        zh = (f"裸足未穿任何鞋袜，足部呈{sz}，站立时{tz}，{mz}。{lz}。")
        en = (f"She is barefoot, wearing no shoes or stockings, the foot showing {se}, "
              f"standing with {te}, overall {me}. {le}.")
        out.append({"name": name, "zh": zh, "en": en})
    return out


def gen_all():
    # 深V / 裸背各类一律使用「自……一路开到……处」句式（用户要求），终点按子类名固定
    # 值为 (中文终点, 英文终点)，套进句式：深V领自胸口一路开到{终点}处 / 裸背开衩自肩胛处一路开到{终点}处
    ENDPOINT = {
        "深V连衣裙": ("腰际", "waist"),
        "深V礼服-开衩至腹部处": ("腹部", "abdomen"),
        "深V礼服-至阴部处": ("阴部", "pubic area"),
        "深V礼服-至阴毛处": ("阴毛", "pubic hair"),
        "深V连衣裙上衣部分": ("腰际", "waist"),
        "深V礼服上衣部分": ("腹部", "abdomen"),
        "裸背装": ("腰窝", "lower back"),
        "裸背开衩至肛门处": ("肛门", "anus"),
        "裸背开衩至尾骨处": ("尾骨", "tailbone"),
        "裸背至薄纱装（含古风）": ("腰窝", "lower back"),
        "裸背装上装": ("腰窝", "lower back"),
        "裸背开衩至肛门处上衣": ("肛门", "anus"),
        "裸背开衩至尾骨处上衣": ("尾骨", "tailbone"),
        "裸背至薄纱装上装": ("腰窝", "lower back"),
    }
    def build(group, tmpl_zh, tmpl_en):
        res = {}
        for sub, (n, styles) in group.items():
            if sub in ENDPOINT:
                e_zh, e_en = ENDPOINT[sub]
                res[sub] = plunge_entries(styles, n, "v" if "深V" in sub else "back",
                                         endpoint=(e_zh, e_en))
            else:
                res[sub] = combo_plain(styles, n, tmpl_zh, tmpl_en)
        return res

    return {
        "全身服装": build(FULL, TPL_FULL_ZH, TPL_FULL_EN),
        "上衣选项": build(TOP, TPL_TOP_ZH, TPL_TOP_EN),
        "下装选项": build(BOTTOM, TPL_BOTTOM_ZH, TPL_BOTTOM_EN),
        "鞋子选项": dict(
            {k: combo_plain(v[1], v[0], TPL_SHOE_ZH, TPL_SHOE_EN) for k, v in SHOES.items()},
            **{"裸足": barefoot_entries(10)}),
        "丝袜选项": {"丝袜": combo_plain(SOCKS[1], SOCKS[0], TPL_SOCK_ZH, TPL_SOCK_EN)},
        "胸罩选项": {"胸罩": combo_plain(BRAS[1], BRAS[0], TPL_BRA_ZH, TPL_BRA_EN)},
        "内裤选项": {"内裤": combo_plain(PANTIES[1], PANTIES[0], TPL_PANTY_ZH, TPL_PANTY_EN)},
    }
