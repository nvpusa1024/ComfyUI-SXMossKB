# -*- coding: utf-8 -*-
"""镜头词库：通用镜头≥30 + 特写≥30（段落式双语）。"""
from common import combo_plain, COLORS_ZH, DECOR_ZH, TAIL_ZH

LENSES = [
    ("14mm超广角", "14mm ultra-wide"), ("20mm广角", "20mm wide"), ("24mm广角", "24mm wide"),
    ("35mm人文镜头", "35mm street lens"), ("50mm标准镜头", "50mm standard"), ("85mm人像镜头", "85mm portrait"),
    ("105mm人像镜头", "105mm portrait"), ("135mm长焦", "135mm telephoto"), ("200mm长焦", "200mm telephoto"),
    ("400mm超长焦", "400mm super-telephoto"), ("微距镜头100mm", "100mm macro"), ("微距镜头65mm", "65mm macro"),
    ("移轴镜头", "tilt-shift lens"), ("鱼眼镜头8mm", "8mm fisheye"), ("老镜头(手动)", "vintage manual lens"),
    ("电影镜头", "cinema prime"), ("变形宽银幕镜头", "anamorphic lens"), ("长焦变焦70-200", "70-200 zoom"),
    ("标准变焦24-70", "24-70 zoom"), ("广角变焦16-35", "16-35 zoom"), ("定焦28mm", "28mm prime"),
    ("85mm f1.2", "85mm f/1.2"), ("50mm f1.8", "50mm f/1.8"), ("35mm f1.4", "35mm f/1.4"),
    ("85mm f1.4", "85mm f/1.4"), ("100mm f2.8", "100mm f/2.8"), ("200mm f2", "200mm f/2"),
    ("反射式镜头(折返)", "mirror lens"), ("增距镜1.4x", "1.4x teleconverter"), ("增距镜2x", "2x teleconverter"),
    ("近摄接圈", "extension tube"), ("半画幅50mm等效", "50mm-equivalent on APS-C"),
    ("中画幅80mm", "medium-format 80mm"), ("大画幅150mm", "large-format 150mm"),
    ("手机主摄", "phone main camera"), ("手机长焦", "phone telephoto"), ("无人机镜头", "drone camera"),
    ("运动相机广角", "action-camera wide"), ("监控视角镜头", "surveillance-camera lens"),
    ("车载广角", "in-car wide lens"),
]

CLOSEUPS = [
    ("面部特写", "face close-up"), ("眼部特写", "eye close-up"), ("唇部特写", "lip close-up"),
    ("手部特写", "hand close-up"), ("手指特写", "finger close-up"), ("耳部特写", "ear close-up"),
    ("颈部特写", "neck close-up"), ("锁骨特写", "collarbone close-up"), ("肩线特写", "shoulder-line close-up"),
    ("胸部轮廓特写", "bust-outline close-up"), ("腰部特写", "waist close-up"), ("臀部特写", "hip close-up"),
    ("腿部特写", "leg close-up"), ("膝盖特写", "knee close-up"), ("脚踝特写", "ankle close-up"),
    ("足部特写", "foot close-up"), ("鞋面特写", "shoe close-up"), ("织物纹理特写", "fabric-texture close-up"),
    ("纽扣特写", "button close-up"), ("拉链特写", "zipper close-up"), ("系带特写", "lace-up close-up"),
    ("发丝特写", "hair-strand close-up"), ("睫毛特写", "eyelash close-up"), ("皮肤质感特写", "skin-texture close-up"),
    ("乳沟特写", "cleavage close-up"), ("背部线条特写", "back-line close-up"), ("尾骨区域特写", "tailbone-area close-up"),
    ("臀部中线特写", "centerline-of-hips close-up"), ("大腿内侧特写", "inner-thigh close-up"),
    ("膝盖窝特写", "knee-pit close-up"), ("脚弓特写", "arch-of-foot close-up"), ("锁骨窝特写", "collar-hollow close-up"),
    ("下颌线特写", "jawline close-up"), ("鼻梁特写", "nose-bridge close-up"), ("唇峰特写", "cupid-bow close-up"),
    ("指尖特写", "fingertip close-up"), ("手腕特写", "wrist close-up"), ("耳垂特写", "earlobe close-up"),
    ("发饰特写", "hair-ornament close-up"), ("袜口特写", "stocking-top close-up"), ("肩带特写", "strap close-up"),
    ("腰边特写", "waistband close-up"), ("裙摆特写", "hem close-up"), ("褶皱特写", "fold close-up"),
    ("阴影过渡特写", "shadow-gradient close-up"), ("高光点特写", "highlight-point close-up"),
    ("逆光轮廓特写", "backlit-outline close-up"), ("瞳孔特写", "pupil close-up"),
    ("面部侧面轮廓特写", "side-profile close-up"), ("后颈特写", "nape close-up"),
]

def gen_all():
    assert len(LENSES) >= 30 and len(CLOSEUPS) >= 30
    lens = combo_plain(LENSES, len(LENSES),
        "镜头为{name}：景深与透视按该镜头的物理特性呈现，虚化过渡、边缘画质与畸变特征可辨，画面{mood}，主体在{d}的位置被清晰交代，色彩倾向为{c}，空间压缩感与拍摄距离一致。整体画质稳定，纪实感强。",
        "The lens is a {name_en}: depth of field and perspective follow this lens's physical behavior, bokeh transition, edge quality and distortion characteristics readable, the frame {mood}, the subject clearly stated at the {d} position, color tendency {c}, compression and shooting distance consistent. Image quality is steady with a documentary feel.")
    cu = combo_plain(CLOSEUPS, len(CLOSEUPS),
        "镜头为{name}：取景范围仅限于该部位的局部结构，表面质感、纹理与光影过渡被完整记录，光线自一侧进入形成明确的明暗分布，背景被压成均匀的{c}色散景，细节锐利，构图紧凑，{mood}，{tail}。",
        "The shot is a {name_en}: framing is limited to the local structure of that area, surface texture, grain and light transitions fully recorded, light entering from one side creating a clear tonal distribution, the background compressed into an even {c} bokeh, detail sharp, framing tight, {mood}, {tail}.")
    return {"镜头选项": {"通用镜头（≥30）": lens, "特写镜头（≥30）": cu}}
