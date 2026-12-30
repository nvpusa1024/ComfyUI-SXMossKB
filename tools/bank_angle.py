# -*- coding: utf-8 -*-
"""角度词库：≥100 种拍摄角度（段落式双语，摄影语言口径）。"""
from common import (COLORS_ZH, COLORS_EN, DECOR_ZH, DECOR_EN, TAIL_ZH, TAIL_EN)

POS_ZH = ["贴近地面的高度", "膝盖的高度", "腰部的高度", "胸部的高度", "眼平的高度", "肩线的高度",
          "高于头顶的顶部位置", "斜上方四十五度", "正对主体的轴线", "侧向偏移的位置",
          "从前景遮挡物后方", "从镜面反射的路径", "从纵深消失点方向", "环绕主体的轨道位置",
          "从人物背后越过肩线", "从人物侧面平行方向"]
POS_EN = ["at ground level", "at knee height", "at waist height", "at chest height", "at eye level",
          "at shoulder line", "above the head", "at forty-five degrees from above",
          "on the axis straight facing the subject", "offset to one side",
          "behind a foreground obstruction", "via a mirror-reflection path",
          "from the vanishing-point direction", "on an orbit around the subject",
          "over the shoulder from behind", "parallel from the subject's side"]

LIGHT_ZH = ["侧向", "正前", "正后逆光", "顶部", "底部补光", "窗口方向", "斜上方", "低角度掠射",
            "漫射均匀", "点光源硬光", "环形灯", "双色温", "冷暖对比", "单侧硬光", "柔光箱"]
LIGHT_EN = ["from the side", "from the front", "as backlight from behind", "from directly above",
            "as bottom fill", "from the window direction", "from diagonally above",
            "as a low grazing angle", "as diffused even light", "as a hard point source",
            "from a ring light", "in dual color temperature", "in warm-cool contrast",
            "as single-side hard light", "from a softbox"]

ANGLES = [
    ("仰拍", "low-angle shot"), ("俯拍", "high-angle shot"), ("正视", "straight-on shot"),
    ("斜视", "oblique angle"), ("全身机位", "full-body framing"),
    ("中景", "medium shot"), ("广角", "wide-angle shot"), ("全景", "full shot"),
    ("远景", "long shot"), ("特写", "close-up"), ("大特写", "extreme close-up"),
    ("侧面", "side profile"), ("背面", "from behind"), ("正面半身", "front half-body"),
    ("四分之三侧面", "three-quarter angle"), ("顶视", "top-down view"), ("脚部机位", "camera at foot level"),
    ("膝部机位", "knee-level camera"), ("腰部机位", "waist-level camera"), ("胸部机位", "chest-level camera"),
    ("眼部机位", "eye-level camera"), ("肩部机位", "shoulder-level camera"), ("过肩镜头", "over-the-shoulder shot"),
    ("镜面反射角度", "mirror-reflection angle"), ("水面倒影角度", "water-reflection angle"),
    ("玻璃透视角度", "through-glass angle"), ("门缝视角", "view through a door gap"),
    ("窗帘后视角", "view from behind a curtain"), ("栏杆间隙视角", "view through railing gaps"),
    ("楼梯俯视", "looking down a staircase"), ("楼梯仰视", "looking up a staircase"),
    ("电梯内视角", "interior elevator angle"), ("车内视角", "in-car angle"),
    ("后座视角", "rear-seat angle"), ("副驾视角", "passenger-side angle"), ("后备箱视角", "from the trunk"),
    ("阳台俯瞰", "balcony overlook"), ("楼顶俯视", "rooftop overlook"), ("街头平视", "street-level eye line"),
    ("贴地机位", "ground-level camera"), ("贴地仰角", "ground-level upward angle"),
    ("荷兰角（倾斜构图）", "Dutch angle"), ("对称构图", "symmetrical composition"),
    ("三分法构图", "rule-of-thirds composition"), ("引导线构图", "leading-line composition"),
    ("框中框构图", "frame-within-frame"), ("前景遮挡构图", "foreground-obstructed frame"),
    ("逆光剪影角度", "backlit silhouette angle"), ("侧逆光角度", "rim-light angle"),
    ("顶光直打", "straight top light"), ("底光补光", "bottom fill light"),
    ("窗光侧入角度", "window-light angle"), ("闪光灯正面角度", "front flash angle"),
    ("长焦压缩角度", "telephoto compression angle"), ("微距角度", "macro angle"),
    ("移轴视角", "tilt-shift view"), ("鱼眼视角", "fisheye view"),
    ("超广角畸变角度", "ultra-wide distortion angle"), ("无人机航拍", "aerial drone shot"),
    ("无人机近距俯拍", "close aerial top shot"), ("手持跟拍", "handheld follow shot"),
    ("稳定器平移", "stabilizer tracking shot"), ("推镜头", "push-in shot"), ("拉镜头", "pull-out shot"),
    ("摇镜头", "pan"), ("移镜头", "truck shot"), ("升降镜头", "crane shot"),
    ("环绕轨道视角", "orbit view"), ("旋转俯视", "rotating top view"),
    ("主观视角POV", "point-of-view shot"), ("反打镜头", "reverse shot"),
    ("双人反打", "two-shot reverse"), ("独白机位", "solo monologue camera"),
    ("镜像自拍角度", "mirror self-shot angle"), ("手机竖构图", "vertical phone framing"),
    ("宽画幅构图", "wide-letterbox framing"), ("方形构图", "square framing"),
    ("对角线构图", "diagonal composition"), ("中心构图", "centered composition"),
    ("留白构图", "negative-space composition"), ("低角度带前景", "low angle with foreground"),
    ("高角度斜俯", "high oblique overhead"), ("平行透视角度", "parallel perspective"),
    ("消失点角度", "vanishing-point angle"), ("贴脸角度", "tight-to-face angle"),
    ("回眸角度", "over-the-shoulder glance"), ("背影角度", "back view"),
    ("侧脸轮廓角度", "profile-contour angle"), ("下颌仰角", "under-chin angle"),
    ("肩部以上角度", "above-shoulder angle"), ("腰以上裁切", "cropped above the waist"),
    ("膝上裁切", "cropped above the knees"), ("脚踝机位", "ankle-level camera"),
    ("鞋面水平机位", "shoe-level horizontal camera"), ("桌面高度机位", "table-height camera"),
    ("坐姿高度机位", "seated-height camera"), ("卧姿贴地机位", "lying-level camera"),
    ("橱窗玻璃反射", "showcase glass reflection"), ("水面低角度", "low water-level angle"),
    ("船头平视", "bow-level horizontal view"), ("台阶上俯视", "looking down from the steps"),
    ("台阶下仰视", "looking up from below the steps"), ("走廊纵深角度", "corridor depth angle"),
    ("房间对角线角度", "room-diagonal angle"), ("门口纵深角度", "doorway depth angle"),
    ("天窗俯视", "skylight overhead view"), ("吊臂俯视", "arm overhead view"),
    ("楼梯转角视角", "stair-corner view"),
]

def gen_all():
    n = len(ANGLES)
    assert n >= 100, f"angles {n} < 100"
    out = []
    for i, (zh, en) in enumerate(ANGLES):
        p, l, c, d, t = (i * 3) % 16, (i * 11) % 15, (i * 7) % 30, (i * 13) % 30, (i * 5) % 8
        out.append({
            "name": zh,
            "zh": f"拍摄角度为{zh}：机位取自{POS_ZH[p]}，光线自{LIGHT_ZH[l]}方向进入，构图纵深完整，前景与背景层次分明，{DECOR_ZH[d]}位置被角度强调为视觉重心，整体呈{COLORS_ZH[c]}的色温倾向。人物与空间的透视关系清楚，{TAIL_ZH[t]}。",
            "en": f"The shooting angle is a {en}: the camera is placed {POS_EN[p]}, light entering {LIGHT_EN[l]}, the depth of frame fully described with clear foreground and background layers, the {DECOR_EN[d]} position emphasized as the visual weight by the angle, with an overall {COLORS_EN[c]} color-temperature tendency. Perspective between figure and space reads clearly, and {TAIL_EN[t]}.",
        })
    return {"角度选项": {"拍摄角度（≥100）": out}}
