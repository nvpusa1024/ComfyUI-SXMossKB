# -*- coding: utf-8 -*-
"""生成 data/presets.json —— 按 mosskb.xlsx 表格的数量要求逐类校验。"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import bank_race_age, bank_clothing, bank_scene, bank_angle, bank_lens, bank_hair, bank_hair_color, bank_expression, bank_state, bank_length

MIN = {  # 表格硬性数量要求
    "人种选项": {"人种（≥5）": 5, "肤色（≥15）": 15},
    "年龄选项": {"年龄": 6},
    "场景选项": {"城市（≥50）": 50, "通用场景（≥200）": 200},
    "镜头选项": {"通用镜头（≥30）": 30, "特写镜头（≥30）": 30},
    "发型选项": {"中国古风发型（≥50）": 50, "中国古风发饰（≥30）": 30,
                 "全世界发型（≥50）": 50, "全世界发饰与配饰（≥50）": 50},
    "发色选项": {"发色（≥10种，含黑色）": 10, "头发长短（≥10种）": 10},
    "鞋子选项": {"赤脚": 1, "裸足": 10, "运动鞋": 10, "平板鞋": 10, "皮鞋": 10, "高跟鞋": 10, "休闲鞋": 10,
                 "水晶高跟鞋": 10, "靴子": 10, "拖鞋": 10, "中国古风类鞋子": 50},
    "表情选项": {"表情（≥90种）": 90},
    "状态选项": {"状态（≥100种）": 100},
    "长短选项": {"裙裤长度（≥100种）": 100},
    "角度选项": {"拍摄角度（≥100）": 100},
}

def hand_map(lst, label):
    return {label: [{"name": n, "zh": z, "en": e} for (n, z, e) in lst]}

presets = {}
presets["人种选项"] = dict(
    hand_map(bank_race_age.RACE, "人种（≥5）"),
    **hand_map(bank_race_age.SKIN, "肤色（≥15）"))
presets["年龄选项"] = hand_map(bank_race_age.AGE, "年龄")
presets.update(bank_clothing.gen_all())
presets.update(bank_scene.gen_all())
presets.update(bank_angle.gen_all())
presets.update(bank_lens.gen_all())
presets.update(bank_hair.gen_all())
presets.update(bank_hair_color.gen_all())
presets.update(bank_expression.gen_all())
presets.update(bank_state.gen_all())
presets.update(bank_length.gen_all())

# 随机模式规则（表格第18行）
presets["_rules"] = {
    "group_rule": "随机模式下：全身服装与（上衣+下装）二选一，只能选其中一组；各组内每项不重复；随机开启时手动选择项不生效。",
    "group_a": ["全身服装"],
    "group_b": ["上衣选项", "下装选项"],
    "categories": ["人种选项", "年龄选项", "鞋子选项", "丝袜选项", "胸罩选项", "内裤选项",
                   "场景选项", "角度选项", "镜头选项", "发型选项", "表情选项", "状态选项", "长短选项"],
    "random_when_off": "关闭随机时，手动选择生效。",
    "separators": {"，": "，", "，+换行": "，\\n"},
}

out_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "presets.json"), "w", encoding="utf-8") as f:
    json.dump(presets, f, ensure_ascii=False, indent=1)

# 校验报告
report = []
total = 0
for cat, subs in presets.items():
    if cat == "_rules":
        continue
    for sub, items in subs.items():
        total += len(items)
        need = MIN.get(cat, {}).get(sub, 100)
        flag = "OK" if len(items) >= need else "SHORT"
        report.append((cat, sub, len(items), need, flag))

print("=== 数量校验 ===")
bad = [r for r in report if r[4] == "SHORT"]
for cat, sub, n, need, flag in report:
    print(f"{flag:5} {cat} / {sub}: {n} (要求≥{need})")
print("总条目:", total)
print("不达标:", bad if bad else "无")
