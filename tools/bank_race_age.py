# -*- coding: utf-8 -*-
"""人种选项（含肤色≥15种）与年龄选项——手写超级详细双语段落。"""

# name, zh, en
RACE = [
    ("中国人",
     "人物是一位典型的中国女性，东方面孔，眉目清秀，鼻梁挺直而秀气，唇形饱满润泽，肌肤呈现所设肤色的细腻质感，眼尾微微上挑，黑发如缎，通身气韵温婉端庄，东方古典美感从每一处五官细节中流露。",
     "The subject is a typically Chinese woman, an East-Asian face with refined delicate features, a straight graceful nose, full dewy lips, and skin showing a fine flawless texture in the chosen tone, eyes tilting slightly upward, hair black as satin; a gentle oriental composure radiates from every facial detail, classic Eastern beauty flowing through her features."),
    ("韩国人",
     "人物是一位典型的韩国女性，鹅蛋脸线条柔和，皮肤白皙通透如瓷，眉眼清淡素净，唇色自然粉嫩，整体妆造精致干净，气质清冷中带着甜美，像韩剧镜头里走出的都市女性。",
     "The subject is a typically Korean woman, a soft oval face, porcelain-translucent fair skin, clean understated brows and eyes, naturally pink lips, an overall polished and clean look, an airy sweet-yet-cool aura like a city woman stepping out of a K-drama frame."),
    ("日本人",
     "人物是一位典型的日本女性，面部轮廓柔和纤细，眉眼间距舒展，眼神含蓄内敛，唇形小巧，肌肤细腻，妆容清淡自然，气质安静克制，带着日式审美特有的纤细与留白感。",
     "The subject is a typically Japanese woman, delicate soft facial contours, relaxed brow-to-eye spacing, reserved inward gaze, small neat lips, fine-textured skin, light natural makeup, a quiet restrained aura carrying the delicacy and negative space unique to Japanese aesthetics."),
    ("欧美人",
     "人物是一位典型的欧美女性，五官立体深邃，眼窝深陷，睫毛浓密上扬，鼻梁高挺，唇峰明显，颧骨线条清晰，金棕色长发自然垂落，蓝灰色眼睛清澈透亮，身材高挑丰满，气质热烈外放。",
     "The subject is a typically Western woman, sculpted deep-set features, hollowed eye sockets, dense upturned lashes, a high prominent nose, defined cupid's bow, clear cheekbone lines, long golden-brown hair falling naturally, clear blue-grey eyes, a tall curvy frame, a warm outgoing aura."),
    ("高加索人",
     "人物是一位典型的高加索女性，颅顶饱满，面部折叠度高，眉眼深邃如雕，鼻梁窄而高，唇形丰厚，浅色瞳孔在光下呈琥珀或冰蓝，皮肤白皙透粉，发色可为金、亚麻或深棕，气质明艳大气。",
     "The subject is a typically Caucasian woman, a full cranial crown, high facial dimension, carved-deep brows and eyes, a narrow high nose, full lips, pale irises glowing amber or ice-blue in light, fair rosy skin, hair in gold, flaxen or deep brown, a striking stately presence."),
]

SKIN = [
    ("雪白皮肤", "她的肌肤是罕见的雪白质感，像初雪覆瓷，薄得几乎透出底下淡青的血管，光照下泛着柔和的珠光，锁骨与肩窝处细看有细密绒毛。", "Her skin is a rare snow-white texture, like fresh snow over porcelain, thin enough that faint blue veins show beneath, glowing with a soft pearlescent sheen under light, fine down visible on collarbone and shoulder hollows."),
    ("冷白皮肤", "她的肤色是冷调的白，不带一丝暖黄，像月光下的瓷器，冷光里越显通透，唇色与指尖自然透出粉调，与白发色形成清冷的对比。", "Her skin is a cool-toned white with not a hint of warmth, like porcelain under moonlight, growing more translucent in cold light, lips and fingertips flushing pink naturally, forming a crisp contrast against her hair."),
    ("暖白皮肤", "她的肤色是暖调的象牙白，像被阳光烘暖的奶油，白里透着淡淡的蜜色光泽，阳光下整层皮肤仿佛微微发亮，健康而柔和。", "Her skin is a warm ivory white, like cream warmed by sunlight, a faint honeyed glow within the whiteness, the whole surface seeming to shimmer softly in the sun, healthy and gentle."),
    ("自然白皙", "她的肤色是健康的自然白皙，白中带着正常的血色，脸颊与鼻尖有淡淡的粉，手臂内侧更白、外侧有轻微晒痕，真实而有生活感。", "Her skin is a healthy natural fairness, fairness laced with real blood color, a faint pink on cheeks and nose tip, inner arms paler with a light tan line outside, realistic and lived-in."),
    ("蜜色肌肤", "她的肌肤是均匀的蜜色，像浇了糖浆的杏仁糕点，光泽温暖饱满，锁骨凹陷处积着一层更深的光，健康性感，充满生命力。", "Her skin is an even honey tone, like an almond pastry drizzled with syrup, warm full-bodied shine, light pooling darker in the hollows of her collarbones, healthy, sensual, brimming with vitality."),
    ("小麦色肌肤", "她的肌肤是标准的小麦色，像被日光均匀烘烤过的谷物颜色，质感紧致，肌肉线条在肤色下隐约可见，肩膀与鼻梁有自然晒出的渐变。", "Her skin is a standard wheat tone, the color of grain evenly baked by sunlight, taut in texture, muscle lines faintly readable beneath, natural sun-faded gradients on shoulders and nose bridge."),
    ("象牙色肌肤", "她的肤色是温润的象牙色，比白多一分黄调，比蜜色少一分浓重，光泽内敛，像老钢琴的琴键，越看越显贵气。", "Her skin is a mellow ivory tone, a shade more yellow than white, a shade lighter than honey, an understated sheen like the keys of an old piano, growing nobler the longer you look."),
    ("瓷白肌肤", "她的肌肤白得近乎失真，像上好的骨瓷，看不见毛孔与瑕疵，只在唇与眼睑留下血色，冷光下像一尊会呼吸的瓷偶。", "Her skin is white to the edge of unreality, like fine bone china, pores and flaws nowhere visible, color existing only in lips and eyelids, in cold light she looks like a porcelain doll that breathes."),
    ("粉白肌肤", "她的肤色是透粉的白，像樱花汁浸进牛奶，耳尖、膝窝与指尖常年泛着粉，情绪一起脸颊就先红，皮肤薄得能看见青色血管网络。", "Her skin is a pink-tinged white, like cherry blossom juice steeped into milk, ear tips, knee hollows and fingertips permanently blushed, cheeks reddening at the slightest feeling, skin so thin a blue network of veins shows through."),
    ("奶白肌肤", "她的肌肤像浸了奶油一样白软，光照下是柔和的哑光白，动作之间皮肤荡起柔软的波纹，触感仿佛能透出画面，白得甜美可口。", "Her skin is cream-soaked soft and white, a gentle matte white under light, soft ripples rippling through the surface as she moves, the texture seemingly palpable through the frame, sweetly, deliciously white."),
    ("焦糖色肌肤", "她的肌肤是浓郁的焦糖色，像熬到拉丝的糖色，高光在肩头与胯骨上流成金棕，越往边缘颜色越深，饱满热烈，性感得直白。", "Her skin is a rich caramel tone, like sugar cooked to a pull, highlights running golden-brown over shoulders and hip bones, deepening toward the edges, full and ardent, blatantly sensual."),
    ("古铜色肌肤", "她的肤色是深沉的古铜色，像浇了铜水的雕塑，油亮的光泽贴着肌肉起伏，汗水会在这层肤色上凝成发亮的珠，充满力量感与野性美。", "Her skin is a deep bronze, like a casting poured in molten copper, glossy sheen hugging every muscle swell, sweat beading bright on this skin, charged with strength and wild beauty."),
    ("蜜糖棕肌肤", "她的肌肤是透亮的蜜糖棕，像上色的琥珀，光从侧面打过来时边缘透出暖橙，颜色均匀饱满，健康得发亮，每一寸都像涂了薄油。", "Her skin is a translucent honey-brown, like tinted amber, edges glowing warm orange when light strikes from the side, an even full-bodied tone, glowing with health, every inch looking faintly oil-coated."),
    ("橄榄色肌肤", "她的肤色是地中海式的橄榄色，白底下沉着淡淡的绿黄调，阳光下颜色变暖，阴影里泛青，独一无二，像上好的橄榄石雕。", "Her skin is a Mediterranean olive tone, a faint green-yellow resting under the fairness, warming in sunlight, cooling green in shadow, one of a kind, like a fine olive-stone carving."),
    ("小麦偏黑肌肤", "她的肤色是深小麦近黑的色调，像烘焙到深色的黑麦面包，光泽深沉，五官的立体感被肤色衬得更深，笑起来牙齿白得晃眼。", "Her skin sits at a deep-wheat near-black tone, like dark-roasted rye bread, a deep-set sheen, her features thrown into sharper relief by the dark, her smile dazzlingly white."),
    ("瓷粉肌肤", "她的肌肤白里透粉得均匀，像上了粉釉的瓷胎，全身上下血色极好，指尖、耳垂、唇瓣、膝头全是一样的粉，像通体染过樱花汁。", "Her skin is an even pink through the white, like porcelain body dipped in pink glaze, excellent blood color throughout — fingertips, earlobes, lips, knees all the same pink, as if her whole body were steeped in cherry-juice dye."),
    ("牛乳白肌肤", "她的肤色是浓郁的牛乳白，不带透感，是不透明的柔白，像刚倒出的牛奶覆在曲线上，边缘圆润，光打上去只留一层绒光。", "Her skin is an opaque milky white, no translucency, a soft opaque fairness like fresh-poured milk settled over her curves, rounded at the edges, light landing on it leaving only a velvety glow."),
    ("蜜蜡黄肌肤", "她的肤色是明亮的蜜蜡黄，像老蜜蜡珠子那样温润的暖黄色，黄而不土，亮而不浮，配黑发明珠般的瞳色，是标准的东方暖肤色之美。", "Her skin is a bright beeswax yellow, the mellow warm yellow of old amber beads, yellow without earthiness, bright without garishness, paired with black hair and pearl-dark eyes — the classic beauty of an Eastern warm complexion."),
    ("透黑肌肤", "她的肌肤是通透的黑珍珠色调，深棕近黑却泛着健康的紫红光泽，高光在颧骨与锁骨上亮成一线银，像黑曜石里透出火彩。", "Her skin is a translucent black-pearl tone, brown-black yet glowing with a healthy purplered sheen, highlights shining silver along cheekbones and collarbones, like fire flickering inside obsidian."),
    ("苍白肌肤", "她的肤色是病态感的苍白，几乎血色全无，血管在腕间与太阳穴清晰可见，唇是淡的，越显眼色的深，有一种脆弱而危险的美。", "Her skin is a sickly pallor, blood color almost absent, veins distinct at wrists and temples, lips faded, deepening the dark of her eyes — a fragile, dangerous sort of beauty."),
    ("晒伤粉肌肤", "她的肤色是晒后的粉，鼻梁与双颊晕着晒伤的玫瑰粉，肩头一层薄薄新皮，白里浮着大片淡红，带着夏日海滩留下的鲜活痕迹。", "Her skin wears post-sun pink, sunburned rose blooming over nose and cheeks, a fresh thin layer on her shoulders, broad faint reds floating in the pale, vivid traces of a summer beach left on her."),
    ("雾面白肌肤", "她的肤色像隔了雾的白，哑光的、朦胧的白，没有强烈反光，只在鼻尖与唇珠留一点湿光，像雾里发光的白梅，清冷出尘。", "Her skin is a misted white, a matte hazy fairness with no strong reflection, holding wet light only at nose tip and lip beads, like white plum blossoms glowing through fog — cold, otherworldly."),
]

AGE = [
    ("18岁", "她年仅十八，满脸都是未经世事的胶原蛋白，脸颊带着婴儿肥，眼神明亮好奇，笑起来牙龈微露，皮肤紧致得透光，是青涩与成熟之间最娇嫩的一瞬。", "She is only eighteen, her face all untrod-on collagen, baby fat on the cheeks, eyes bright with curiosity, gums showing faintly when she smiles, skin so taut it seems to glow — the most tender instant between green and grown."),
    ("20岁", "她二十岁，少女感与轻熟感正好平分，下颌线开始清晰，腰臀曲线初步长成，眼神里有了自己的主张，皮肤仍嫩得能掐出水，正是最好的年纪。", "She is twenty, girlishness and early maturity in perfect balance, the jawline sharpening, waist and hips coming into their own, a world of her own in her eyes, skin still juicy-fresh — precisely the prime of a life."),
    ("25岁", "她二十五岁，青涩褪尽，眼神笃定，身段完全长开，曲线丰满有致，妆容穿搭有了稳定审美，举手投足带着初阶轻熟的从容与妩媚。", "She is twenty-five, greenness fully shed, gaze settled, her figure fully bloomed, curves lush and deliberate, her makeup and styling a settled aesthetic, every gesture carrying the poise and allure of a woman just entered into her powers."),
    ("30岁", "她三十岁，岁月只给她加了质感没加痕迹，眼神里有故事，微笑里有分寸，身材管理得紧致丰盈，气质沉下来了，像熟透正好的果，甜而不腻。", "She is thirty; the years have added texture without a trace, stories in her eyes, measure in her smile, her figure trained taut and generous, her presence settled — a fruit perfectly ripe, sweet without cloying."),
    ("35岁", "她三十五年岁写在状态里而不是脸上，眼尾有了一丝极浅的纹，反而添了风情，身段是最丰腴成熟的时候，气定神闲，一个眼神就足够镇住全场。", "At thirty-five her age shows in her bearing, not her face — the faintest fine line at the eye corner, which only deepens her allure, her figure at its most lush and mature, utterly self-possessed, a single glance commanding the whole room."),
    ("40岁", "她四十岁，风华正茂的熟成期，皮肤依旧细腻，气质已完全是掌控者的，眼神慵懒而锐利，身形丰盈有致，岁月给她的全是加分项，是时间酿出来的女人味。", "At forty she is in her full-flowered maturity, skin still fine, her aura fully that of one in command, gaze languid yet razor-sharp, figure lush and deliberate — every year a dividend paid to her, womanhood brewed by time itself."),
]
