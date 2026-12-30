# -*- coding: utf-8 -*-
"""SXMossKB —— ComfyUI 提示词预设插件，节点名称：mosskb

面板形式（按参考截图）：
  语言 / 随机提示词 / 连接分隔符
  lora_trigger 文本框
  16 个分类行（每行一个下拉，显示「子类 / 条目名」，含「无」）
  输出接口：提示词

已按要求移除：seed、生成后控制（含重复的那一行）。

随机规则（严格执行）：
  * 随机提示词 = 开启 → 启用随机：各分类随机取一条自动组装，手动选择不生效；
    例外：「胸罩」与「内裤」不参与随机 —— 开启随机时这两类仍只按手动选择输出，
    手动值为「无」则不输出，不会被随机填补；
  * 随机提示词 = 关闭 → 手动选择才生效，绝不随机，值为「无」的行不输出；
  * 「全身服装」与「上衣+下装」为一组，只能取其中一组；每个分类的值互不重复；
  * 连接分隔符：「，」或「，+换行」（英文时用 ", "），条目尾部标点自动去掉以免拼接错乱。
"""
import json
import os
import random
import time

try:
    import folder_paths  # ComfyUI runtime
except Exception:
    folder_paths = None

try:
    from nodes import prompt_server
except Exception:
    prompt_server = None

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(HERE, "data", "presets.json")

NONE_VALUE = "无"

# 面板行顺序（与参考截图一致，新增「发色」行）
ROW_LABELS = [
    "人种", "年龄", "全身服装", "上衣", "下装", "鞋子", "丝袜", "胸罩",
    "内裤", "场景", "角度", "镜头", "发型", "发色", "表情", "状态", "长短",
]
# 行标签 -> 词库分类名
LABEL2CAT = {
    "人种": "人种选项", "年龄": "年龄选项", "全身服装": "全身服装",
    "上衣": "上衣选项", "下装": "下装选项", "鞋子": "鞋子选项",
    "丝袜": "丝袜选项", "胸罩": "胸罩选项", "内裤": "内裤选项",
    "场景": "场景选项", "角度": "角度选项", "镜头": "镜头选项",
    "发型": "发型选项", "发色": "发色选项", "表情": "表情选项",
    "状态": "状态选项", "长短": "长短选项",
}
GROUP_A = ["全身服装"]
GROUP_B = ["上衣", "下装"]
# 不参与随机的分类：开启随机时这两类仍只按手动选择输出
NO_RANDOM = ("胸罩", "内裤")
TEXT_FIELD = "lora_trigger"

# 固定输出顺序（人种与年龄合成「主体描述」，按 主体→服装→鞋袜内衣→场景→构图→发型→表情→状态→长短）
ORDER = ["人种", "年龄", "全身服装", "上衣", "下装", "鞋子", "丝袜", "胸罩",
         "内裤", "场景", "角度", "镜头", "发型", "发色", "表情", "状态", "长短"]


def load_presets():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def option_values(cat, data):
    """下拉可选项：无 / 子类 / 条目名（不再有「随机」）"""
    subs = data.get(LABEL2CAT[cat], {})
    out = [NONE_VALUE]
    for sub, lst in subs.items():
        for it in lst:
            out.append(f"{sub} / {it['name']}")
    return out


def lookup(data, cat, value):
    """value 形如「子类 / 条目名」，返回 (sub, item)"""
    subs = data.get(LABEL2CAT[cat], {})
    if " / " in value:
        sub, name = value.split(" / ", 1)
        it = next((x for x in subs.get(sub, []) if x["name"] == name), None)
        if it:
            return sub, it
    for sub, lst in subs.items():          # 退化匹配：只给条目名
        for it in lst:
            if it["name"] == value:
                return sub, it
    return None, None


def pick_random(data, cat, rng):
    subs = data.get(LABEL2CAT[cat], {})
    pool = [(sub, it) for sub, lst in subs.items() for it in lst]
    return rng.choice(pool) if pool else (None, None)


def clean(text):
    """去掉条目首尾多余标点/空格，避免与连接分隔符拼接出「。 ，」这类乱串。"""
    t = str(text).strip()
    while t and t[-1] in "。.；;，,":
        t = t[:-1].rstrip()
    return t


def build_prompt(data, language, random_on, separator, selection,
                 prefix, seed=None):
    """返回 (提示词, {分类: '子类 / 条目名'})

    严格执行：
      * 「胸罩」「内裤」不参与随机：开启随机时这两类不随机抽取，只有手动选择的
        条目才输出（值为「无」则不输出）；
      * 其余分类：开启随机时全部随机抽取（手动选择不生效）；
        关闭随机时手动选择才生效，值为「无」的行不输出；
      * 「全身服装」与「上衣+下装」只能取其中一组；每类不重复；
      * 输出顺序固定：主体(人种·年龄) → 服装 → 鞋袜内衣 → 场景 → 构图(角度·镜头)
        → 发型 → 表情 → 状态 → 长短。
    """
    lang_key = "zh" if str(language).startswith("中") else "en"
    rng = random.Random(seed if seed is not None else time.time_ns())
    used = {}

    def chosen(cat):
        return selection.get(cat, NONE_VALUE) not in (None, NONE_VALUE)

    if random_on:
        # 开启随机：手动选择不生效，分组也随机二选一
        group = GROUP_A if rng.random() < 0.5 else GROUP_B
    else:
        # 关闭随机：手动选择才生效
        has_full, has_tb = chosen("全身服装"), (chosen("上衣") or chosen("下装"))
        if has_full and has_tb:
            group = GROUP_A
        elif has_tb:
            group = GROUP_B
        else:
            group = GROUP_A

    seen = set()

    def take(cat):
        val = selection.get(cat, NONE_VALUE)
        if val == NONE_VALUE:
            # 值为「无」的行：一律不参与随机、也不输出
            return None
        if cat in NO_RANDOM:
            # 胸罩 / 内裤：永不随机，只认手动条目
            sub, item = lookup(data, cat, val)
        elif random_on:
            # 开启随机：参与随机的行在该类内随机重抽
            sub, item = pick_random(data, cat, rng)
        else:
            # 关闭随机：严格按手动条目
            sub, item = lookup(data, cat, val)
        if item is None:
            return None
        key = (cat, item["name"])
        if key in seen:
            return None
        seen.add(key)
        used[cat] = {"sub": sub, "name": item["name"],
                     "text": clean(item[lang_key]),
                     "random": bool(random_on) and cat not in NO_RANDOM}
        return used[cat]

    for cat in ORDER:
        if cat in GROUP_A or cat in GROUP_B:
            continue
        take(cat)
    for cat in group:
        take(cat)

    # 分隔符按语言取对应写法：中文用「，」，英文用 ", "（避免英文段落后接中文逗号）
    base = "，" if lang_key == "zh" else ", "
    sep = base + "\n" if str(separator).endswith("换行") else base
    parts = ([prefix.strip()] if prefix and prefix.strip() else [])
    parts += [used[c]["text"] for c in ORDER if c in used]
    return sep.join(p for p in parts if p), used


class SXMossKBNode:
    """节点名称：mosskb"""

    @classmethod
    def INPUT_TYPES(cls):
        data = load_presets()
        required = {
            "语言": (["中文", "英文"], {"default": "中文"}),
            "随机提示词": (["关闭", "开启"], {"default": "开启"}),
            "连接分隔符": (["，", "，+换行"], {"default": "，"}),
            TEXT_FIELD: ("STRING", {"default": "", "multiline": True}),
        }
        for label in ROW_LABELS:
            required[label] = (option_values(label, data), {"default": NONE_VALUE})
        return {"required": required}

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("提示词",)
    FUNCTION = "build"
    CATEGORY = "SXMossKB"
    OUTPUT_NODE = True

    def build(self, **kw):
        data = load_presets()
        selection = {label: kw.get(label, NONE_VALUE) for label in ROW_LABELS}
        random_on = kw.get("随机提示词", "关闭") == "开启"
        prompt, used = build_prompt(
            data,
            kw.get("语言", "中文"),
            random_on,
            kw.get("连接分隔符", "，"),
            selection,
            kw.get(TEXT_FIELD, ""),
        )
        # 开启随机时：手动选择已不生效，回写所有实际使用的条目到行显示
        # 关闭随机时：行显示即输入，不回写
        # 胸罩/内裤不参与随机 → 行显示就是手动输入，不回写
        ui = {}
        for label in ROW_LABELS:
            if label in NO_RANDOM:
                continue
            u = used.get(label)
            if u and random_on:
                ui[label] = f"{u['sub']} / {u['name']}"
        return {"result": (prompt,), "ui": ui}

    @classmethod
    def IS_CHANGED(cls, **kw):
        """关键修复：开启随机时每次都返回唯一值，避免 ComfyUI 缓存复用上一次结果。
        （「开启随机却不随机」的根因：输入没变化时 ComfyUI 直接跳过节点、返回缓存，
        于是每次跑出来的都是同一串提示词。）关闭随机时按输入值判断，缓存行为正常。"""
        if str(kw.get("随机提示词", "关闭")) == "开启":
            return time.time_ns()
        return tuple(sorted(kw.items()))


# ---------------- 词库数据接口（供前端搜索） ----------------

async def get_presets(request):
    from aiohttp import web
    try:
        return web.json_response(load_presets())
    except Exception as e:
        return web.json_response({"error": str(e)}, status=500)


if prompt_server is not None:
    try:
        prompt_server.routes.get("/sxmosskb/presets")(get_presets)
    except Exception as e:
        print(f"[SXMossKB] route register failed: {e}")


NODE_CLASS_MAPPINGS = {"mosskb": SXMossKBNode, "SXMossKB": SXMossKBNode}
NODE_DISPLAY_NAME_MAPPINGS = {
    "mosskb": "SXMossKB 提示词预设 (mosskb)",
    "SXMossKB": "SXMossKB 提示词预设 (mosskb)",
}

WEB_DIRECTORY = "./web"
