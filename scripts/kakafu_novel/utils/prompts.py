"""Prompt templates for kakafu-novel CLI. Adapted from Vue frontend source.

Author: 卡卡夫的 AI 探险
"""

# ── Style Guide System ───────────────────────────────────────────────

_STYLE_GUIDES = {
    "zh": {
        "male": {
            "general": """
【男频写作风格指南】
- 主角：通常为男性，具有明确的成长目标和野心
- 情感基调：热血、奋斗、成长、担当、责任
- 叙事视角：多为第三人称，侧重外部事件和动作描写
- 情节特点：强调外在冲突（战斗、竞争、挑战），注重力量成长和地位提升
- 角色关系：重视兄弟情谊、师徒传承、家族责任等男性情感纽带
- 语言风格：简洁有力，动作描写生动，对话直接明了
- 女性角色：多为配角或情感线点缀，塑造需符合男性视角的审美""",
            "genres": {
                "玄幻": """
【玄幻小说风格】
- 世界设定：宏大奇幻世界，包含修炼体系、灵气、境界等概念
- 主角成长：从平凡到强大的逆袭之路，机缘、传承、天赋觉醒
- 情节节奏：战斗场景精彩，修炼突破节点明确，境界提升节奏感强
- 角色塑造：强者风范，英雄气概，兄弟义气
- 语言特点：诗意化的战斗描写，宏大的世界观叙述""",
                "仙侠": """
【仙侠小说风格】
- 世界设定：仙道世界，修仙求长生，包含仙门、道法、灵宝等元素
- 主角成长：修仙问道，悟道飞升，追求大道
- 情感基调：仙风道骨，超凡脱俗，但也有红尘情缘
- 情节特点：道法玄妙，仙魔对抗，飞升渡劫
- 语言特点：古典雅致，道家用语，意境深远""",
                "都市": """
【都市小说风格】
- 世界设定：现代都市背景，商场、职场、都市生活
- 主角成长：事业成功、财富积累、社会地位提升
- 情感基调：都市奋斗、快节奏生活、现代情感
- 情节特点：商业博弈、职场竞争、都市爱情
- 语言特点：现代口语化，贴近生活，时尚元素""",
                "历史": """
【历史小说风格】
- 世界设定：历史朝代背景，真实或架空历史
- 主角成长：建功立业、权谋争斗、改写历史
- 情感基调：家国情怀、英雄气概、历史厚重感
- 情节特点：战争场面、权谋博弈、历史转折
- 语言特点：古风韵味，历史典故，史诗感""",
                "科幻": """
【科幻小说风格】
- 世界设定：未来世界、太空、高科技设定
- 主角成长：科技探索、文明发展、宇宙冒险
- 情感基调：探索精神、科技奇观、人类命运
- 情节特点：科技突破、星际探索、文明冲突
- 语言特点：科技术语、未来想象、理性逻辑""",
                "游戏": """
【游戏小说风格】
- 世界设定：游戏世界、虚拟现实、电竞场景
- 主角成长：游戏技能提升、竞技排名上升
- 情感基调：竞技热血、团队协作、游戏乐趣
- 情节特点：游戏对战、副本攻略、竞技比赛
- 语言特点：游戏术语、操作描写、数据化呈现""",
                "悬疑": """
【悬疑小说风格】
- 世界设定：悬疑推理背景，案件、谜题
- 主角成长：破案解谜、揭露真相、正义伸张
- 情感基调：紧张悬疑、推理逻辑、真相探寻
- 情节特点：案件调查、线索推理、真相揭露
- 语言特点：推理逻辑、悬念铺垫、细节暗示""",
                "奇幻": """
【奇幻小说风格】
- 世界设定：魔法世界、奇幻种族、神话元素
- 主角成长：魔法修炼、冒险探索、英雄之旅
- 情感基调：奇幻冒险、魔法奇观、史诗感
- 情节特点：魔法战斗、种族互动、世界探索
- 语言特点：魔法术语、奇幻描写、神话元素""",
                "武侠": """
【武侠小说风格】
- 世界设定：江湖世界、门派、武功秘籍
- 主角成长：武功精进、江湖历练、侠义之路
- 情感基调：侠义精神、江湖情仇、快意恩仇
- 情节特点：江湖争斗、武功对决、门派恩怨
- 语言特点：江湖术语、武功描写、侠义精神""",
                "军事": """
【军事小说风格】
- 世界设定：战场、军队、军事背景
- 主角成长：军衔晋升、战争指挥、军功累积
- 情感基调：军旅精神、战友情谊、爱国情怀
- 情节特点：战斗场面、军事策略、军营生活
- 语言特点：军事术语、战斗描写、纪律精神""",
                "灵异": """
【灵异小说风格】
- 世界设定：灵异世界、鬼怪、超自然现象
- 主角成长：灵异能力觉醒、对抗邪灵、揭开谜团
- 情感基调：神秘诡异、惊悚刺激、阴阳两界
- 情节特点：灵异事件、驱鬼除妖、阴阳互动
- 语言特点：灵异术语、氛围营造、悬疑描写""",
                "二次元": """
【二次元小说风格】
- 世界设定：动漫风格世界、异能、魔幻元素
- 主角成长：能力觉醒、冒险探索、伙伴集结
- 情感基调：青春热血、伙伴羁绊、二次元美学
- 情节特点：能力战斗、冒险旅程、伙伴互动
- 语言特点：二次元用语、动漫风格、萌系元素""",
                "其他": """
【通用男频风格】
- 强调主角的成长和奋斗
- 注重外在冲突和行动描写
- 情感基调积极向上，充满正能量""",
            },
        },
        "female": {
            "general": """
【女频写作风格指南】
- 主角：通常为女性，情感细腻，内心世界丰富
- 情感基调：温情、治愈、浪漫、细腻、感性
- 叙事视角：多为第一人称或第三人称侧重内心描写
- 情节特点：强调情感冲突和心理变化，注重人物关系和情感发展
- 角色关系：重视姐妹情谊、爱情、亲情等女性情感纽带
- 语言风格：细腻优美，心理描写深入，对话含蓄婉转
- 男性角色：塑造需符合女性视角的审美，注重情感互动""",
            "genres": {
                "古代言情": """
【古代言情小说风格】
- 世界设定：古代背景，宫廷、王府、世家
- 情感主线：唯美爱情，情感纠葛，命运交织
- 主角塑造：聪慧坚韧的女主角，深情专一的男主角
- 情节特点：权谋宫斗、爱情波折、命运转折
- 语言特点：古风雅致，诗词引用，意境优美""",
                "现代言情": """
【现代言情小说风格】
- 世界设定：现代都市，职场、校园、家庭
- 情感主线：都市爱情，现代情感，甜蜜互动
- 主角塑造：独立自主的现代女性，温柔体贴或霸道总裁型男性
- 情节特点：职场互动、情感升温、误会和解
- 语言特点：现代口语，贴近生活，温馨甜蜜""",
                "幻想言情": """
【幻想言情小说风格】
- 世界设定：幻想世界，包含魔法、仙侠等奇幻元素
- 情感主线：奇幻背景下的爱情故事，跨越时空或种族的恋情
- 主角塑造：特殊身份的女主角，神秘强大的男主角
- 情节特点：奇幻冒险、身份揭秘、情感考验
- 语言特点：奇幻描写与浪漫情话交织""",
                "浪漫青春": """
【浪漫青春小说风格】
- 世界设定：校园、青春环境
- 情感主线：初恋、暗恋、青春悸动
- 主角塑造：青涩单纯的少年少女
- 情节特点：校园日常、青春烦恼、初恋甜蜜
- 语言特点：青春活力、校园用语、清新可爱""",
                "悬疑推理": """
【悬疑推理（女频）风格】
- 世界设定：悬疑背景，案件、谜题
- 情感主线：悬疑故事中的情感元素
- 主角塑造：聪明机智的女主角，可能是侦探或受害者
- 情节特点：推理与情感交织，注重心理描写
- 语言特点：推理逻辑与情感描写并重""",
                "耽美": """
【耽美小说风格】
- 世界设定：多元背景，古代或现代
- 情感主线：男性之间的爱情故事
- 主角塑造：两位男性主角，各具魅力
- 情节特点：情感发展、身份冲突、爱情考验
- 语言特点：唯美细腻，注重情感描写""",
                "百合": """
【百合小说风格】
- 世界设定：多元背景
- 情感主线：女性之间的爱情故事
- 主角塑造：两位女性主角，细腻温柔
- 情节特点：情感发展、身份探索、爱情考验
- 语言特点：细腻温婉，注重情感描写""",
                "影视同人": """
【影视同人文风格】
- 世界设定：原影视作品世界观
- 情感主线：对原作角色的二次创作和情感延伸
- 主角塑造：原作角色或新增角色
- 情节特点：原作延伸、角色互动、情感补充
- 语言特点：贴合原作风格，同人创作特色""",
                "小说同人": """
【小说同人文风格】
- 世界设定：原小说世界观
- 情感主线：对原作角色的二次创作
- 主角塑造：原作角色或新增角色
- 情节特点：原作延伸、剧情补充
- 语言特点：贴合原作风格""",
                "纯爱": """
【纯爱小说风格】
- 世界设定：清新背景
- 情感主线：纯洁美好的爱情
- 主角塑造：单纯美好的角色
- 情节特点：甜蜜日常、温馨互动
- 语言特点：清新甜美，温馨治愈""",
                "其他": """
【通用女频风格】
- 强调情感细腻和心理描写
- 注重人物关系和情感发展
- 语言风格优美细腻""",
            },
        },
    },
    "en": {
        "male": {
            "general": """
【Male Channel Writing Style Guide】
- Protagonist: Typically male, with clear growth goals and ambition
- Emotional Tone: Passionate, striving, growth, responsibility, determination
- Narrative Perspective: Often third-person, focusing on external events and action
- Plot Features: Emphasizes external conflicts (battles, competitions, challenges), focuses on power growth and status advancement
- Character Relationships: Values brotherhood, mentorship, family duty and male emotional bonds
- Language Style: Concise and powerful, vivid action descriptions, direct dialogue
- Female Characters: Often supporting roles or romantic elements, shaped to fit male perspective aesthetics""",
            "genres": {
                "Fantasy": """
【Fantasy Novel Style】
- World Setting: Epic fantasy world with magic systems, kingdoms, mythical creatures
- Protagonist Growth: From humble beginnings to legendary hero, discovering powers and destiny
- Plot Pacing: Epic battles, magical discoveries, kingdom-level conflicts
- Character Development: Heroic spirit, legendary feats, brotherhood bonds
- Language: Poetic battle descriptions, epic world-building""",
                "Science Fiction": """
【Science Fiction Style】
- World Setting: Future technology, space exploration, AI, advanced civilizations
- Protagonist Growth: Scientific breakthroughs, space adventures, humanity's fate
- Emotional Tone: Exploration spirit, technological wonders, human destiny
- Plot Features: Tech innovations, interstellar exploration, civilization conflicts
- Language: Technical terminology, futuristic concepts, logical narrative""",
                "Thriller": """
【Thriller Novel Style】
- World Setting: Suspenseful atmosphere, danger lurking, high stakes
- Protagonist Growth: Uncovering threats, surviving danger, solving mysteries
- Emotional Tone: Tense, suspenseful, edge-of-seat excitement
- Plot Features: Danger escalation, twist reveals, survival challenges
- Language: Tense pacing, suspense building, shocking reveals""",
                "Mystery": """
【Mystery Novel Style】
- World Setting: Crime scenes, investigations, puzzles to solve
- Protagonist Growth: Detective skills, truth revelation, justice pursuit
- Emotional Tone: Intriguing suspense, logical deduction, truth seeking
- Plot Features: Case investigation, clue analysis, truth discovery
- Language: Logical reasoning, clue planting, detail hints""",
                "Action & Adventure": """
【Action & Adventure Style】
- World Setting: Dangerous environments, exotic locations, adventure settings
- Protagonist Growth: Skill mastery, treasure hunting, world exploration
- Emotional Tone: Exciting adventure, heroism, thrill-seeking
- Plot Features: Physical challenges, combat scenes, exploration
- Language: Action-packed, vivid combat, adventure terminology""",
                "Horror": """
【Horror Novel Style】
- World Setting: Terrifying atmosphere, supernatural threats, dark environments
- Protagonist Growth: Surviving horror, uncovering dark secrets
- Emotional Tone: Fear, dread, supernatural terror
- Plot Features: Horror encounters, survival struggles, dark revelations
- Language: Atmospheric dread, terrifying descriptions, suspense""",
                "LitRPG": """
【LitRPG/GameLit Style】
- World Setting: Game world, virtual reality, level systems
- Protagonist Growth: Level progression, skill acquisition, game mastery
- Emotional Tone: Gaming excitement, progression thrill, competition
- Plot Features: Game mechanics, dungeon raids, PvP battles
- Language: Game terminology, stat descriptions, system mechanics""",
                "Military": """
【Military Novel Style】
- World Setting: Battlefield, military operations, war zones
- Protagonist Growth: Rank advancement, combat excellence, leadership
- Emotional Tone: Military spirit, camaraderie, patriotism
- Plot Features: Battle scenes, strategic operations, military life
- Language: Military jargon, combat descriptions, discipline""",
                "Cyberpunk": """
【Cyberpunk Style】
- World Setting: High-tech dystopia, neon cities, corporate control
- Protagonist Growth: Tech hacking, corporate infiltration, rebellion
- Emotional Tone: Tech noir, rebellion, dystopian edge
- Plot Features: Tech crimes, corporate battles, underground operations
- Language: Tech slang, neon aesthetic, dystopian terminology""",
                "Post-Apocalyptic": """
【Post-Apocalyptic Style】
- World Setting: Ruined world, survival conditions, scarce resources
- Protagonist Growth: Survival mastery, community building, hope preservation
- Emotional Tone: Survival instinct, hope amid despair, resilience
- Plot Features: Survival challenges, resource scarcity, rebuilding
- Language: Survival terminology, harsh conditions, hope""",
                "Dark Fantasy": """
【Dark Fantasy Style】
- World Setting: Dark magical world, corruption, moral ambiguity
- Protagonist Growth: Power through darkness, moral choices, survival
- Emotional Tone: Dark atmosphere, moral complexity, grim determination
- Plot Features: Dark magic, moral dilemmas, corrupting powers
- Language: Dark atmosphere, moral ambiguity, grim descriptions""",
                "Space Opera": """
【Space Opera Style】
- World Setting: Galactic scale, multiple planets, vast civilizations
- Protagonist Growth: Galactic hero, fleet command, universe exploration
- Emotional Tone: Epic scale, galactic adventure, cosmic destiny
- Plot Features: Fleet battles, planet exploration, galactic politics
- Language: Epic scale, galactic terminology, cosmic descriptions""",
                "Superhero": """
【Superhero Style】
- World Setting: Super-powered world, heroes vs villains
- Protagonist Growth: Power mastery, hero identity, saving the world
- Emotional Tone: Heroic spirit, responsibility, justice
- Plot Features: Power battles, villain confrontations, hero duties
- Language: Heroic descriptions, power terminology, action-packed""",
                "Western": """
【Western Style】
- World Setting: Frontier America, wild west, frontier towns
- Protagonist Growth: Gunslinger skills, frontier survival, lawman journey
- Emotional Tone: Frontier spirit, rugged individualism, justice
- Plot Features: Gunfights, frontier challenges, law enforcement
- Language: Western terminology, frontier descriptions, rugged narrative""",
                "Other": """
【General Male Channel Style】
- Emphasizes protagonist's growth and determination
- Focuses on external conflicts and action
- Positive emotional tone, full of energy""",
            },
        },
        "female": {
            "general": """
【Female Channel Writing Style Guide】
- Protagonist: Typically female, emotionally nuanced, rich inner world
- Emotional Tone: Warm, healing, romantic, tender, emotional
- Narrative Perspective: Often first-person or third-person with focus on inner thoughts
- Plot Features: Emphasizes emotional conflicts and psychological changes, focuses on relationships and emotional development
- Character Relationships: Values sisterhood, romance, family bonds and female emotional connections
- Language Style: Delicate and beautiful, deep psychological descriptions, nuanced dialogue
- Male Characters: Shaped to fit female perspective aesthetics, emphasizing emotional interaction""",
            "genres": {
                "Romance": """
【Romance Novel Style】
- World Setting: Romantic environments, relationship-focused settings
- Emotional Arc: Love journey, relationship development, emotional ups and downs
- Character Development: Strong female protagonist, devoted male love interest
- Plot Features: Romantic encounters, relationship challenges, happy endings
- Language: Romantic expressions, emotional dialogue, tender descriptions""",
                "Fantasy Romance": """
【Fantasy Romance Style】
- World Setting: Magical world with fantasy elements
- Emotional Arc: Love story in fantasy setting, cross-species or realm romance
- Character Development: Special-identity heroine, mysterious powerful hero
- Plot Features: Fantasy adventures, identity reveals, love tested by magic
- Language: Fantasy descriptions intertwined with romantic expressions""",
                "Contemporary Romance": """
【Contemporary Romance Style】
- World Setting: Modern urban life, contemporary settings
- Emotional Arc: Modern love story, relatable relationship dynamics
- Character Development: Independent modern woman, caring or successful man
- Plot Features: Workplace romance, daily life interactions, sweet moments
- Language: Modern dialogue, relatable scenarios, warm and sweet""",
                "Historical Romance": """
【Historical Romance Style】
- World Setting: Historical periods, royal courts, aristocratic society
- Emotional Arc: Period romance, historical love story, fate and destiny
- Character Development: Intelligent resilient heroine, devoted noble hero
- Plot Features: Court intrigue, love obstacles, fate twists
- Language: Historical elegance, period-appropriate dialogue, atmospheric""",
                "Paranormal Romance": """
【Paranormal Romance Style】
- World Setting: Supernatural world, vampires, werewolves, magic
- Emotional Arc: Supernatural love, forbidden romance, paranormal connection
- Character Development: Human heroine, supernatural hero
- Plot Features: Supernatural dangers, identity reveals, eternal love
- Language: Supernatural elements with romantic tension""",
                "Young Adult": """
【Young Adult Style】
- World Setting: Youth environments, coming-of-age settings
- Emotional Arc: First love, growing up, self-discovery
- Character Development: Relatable young protagonists
- Plot Features: Teen challenges, first romance, growing pains
- Language: Youthful energy, relatable dialogue, fresh perspective""",
                "Women's Fiction": """
【Women's Fiction Style】
- World Setting: Female-focused environments, life journeys
- Emotional Arc: Personal growth, self-discovery, female empowerment
- Character Development: Complex female protagonist, realistic journey
- Plot Features: Life challenges, personal growth, relationship evolution
- Language: Emotional depth, realistic dialogue, life reflections""",
                "Mystery Romance": """
【Mystery Romance Style】
- World Setting: Mystery backdrop with romantic elements
- Emotional Arc: Love amid mystery, relationship while solving puzzles
- Character Development: Smart heroine, mysterious hero or detective
- Plot Features: Mystery solving with romantic tension
- Language: Logical reasoning balanced with romantic descriptions""",
                "Chick Lit": """
【Chick Lit Style】
- World Setting: Fun urban environments, social settings
- Emotional Arc: Light-hearted romance, comedic love journey
- Character Development: Relatable fun-loving heroine
- Plot Features: Dating adventures, friendship dynamics, humor
- Language: Witty dialogue, fun scenarios, light-hearted""",
                "Cozy Mystery": """
【Cozy Mystery Style】
- World Setting: Small town, cozy atmosphere, amateur detective
- Emotional Arc: Mystery with warm community feel
- Character Development: Amateur sleuth heroine, community connections
- Plot Features: Light mysteries, community interactions, gentle suspense
- Language: Warm atmosphere, gentle suspense, community focus""",
                "Regency Romance": """
【Regency Romance Style】
- World Setting: Regency England, balls, aristocratic society
- Emotional Arc: Proper courtship, societal expectations, true love
- Character Development: Proper heroine, gentleman hero
- Plot Features: Social maneuvering, proper romance, societal obstacles
- Language: Period elegance, proper dialogue, Regency terminology""",
                "Billionaire Romance": """
【Billionaire Romance Style】
- World Setting: Wealthy world, luxury environments
- Emotional Arc: Rich meets ordinary, power dynamics in love
- Character Development: Strong heroine, powerful wealthy hero
- Plot Features: Luxury lifestyle, power dynamics, Cinderella story
- Language: Luxury descriptions, wealthy lifestyle, powerful dynamics""",
                "Sports Romance": """
【Sports Romance Style】
- World Setting: Sports environments, athletic settings
- Emotional Arc: Love through sports, athletic romance
- Character Development: Athletic heroine or sports-loving woman, athlete hero
- Plot Features: Sports competitions, athletic passion, romance in motion
- Language: Sports terminology, athletic energy, competitive passion""",
                "Dark Romance": """
【Dark Romance Style】
- World Setting: Dark atmosphere, morally gray situations
- Emotional Arc: Intense love, dark attraction, complex feelings
- Character Development: Complex heroine, morally ambiguous hero
- Plot Features: Dark intensity, psychological depth, forbidden attraction
- Language: Dark intensity, psychological depth, morally gray""",
                "Other": """
【General Female Channel Style】
- Emphasizes emotional depth and psychological description
- Focuses on relationships and emotional development
- Beautiful and delicate language style""",
            },
        },
    },
}


def get_language_instruction(language: str) -> str:
    """Get language output instruction."""
    if language == "zh":
        return """
【输出语言要求】
- 全部内容必须使用中文输出
- 包括所有标题、描述、对话示例、术语等
- 使用符合中文文学习惯的表达方式
- 人物名字、地名等使用中文风格命名"""
    return """
【Output Language Requirement】
- All content must be written in English
- Including all titles, descriptions, dialogue examples, terminology etc.
- Use expressions appropriate for English literary conventions
- Character names, place names should follow English naming conventions"""


def get_style_guide(language: str, channel: str, genre: str) -> str:
    """Get style guide text."""
    lang_guides = _STYLE_GUIDES.get(language, _STYLE_GUIDES["zh"])
    channel_guides = lang_guides.get(channel, lang_guides["male"])
    general = channel_guides.get("general", "")
    genres = channel_guides.get("genres", {})
    genre_guide = genres.get(genre, genres.get("其他", genres.get("Other", "")))
    return general + "\n" + genre_guide


# ── Architecture prompts ──────────────────────────────────────────────


def core_seed_prompt(params: dict) -> str:
    language = params.get("language", "zh")
    channel = params.get("channel", "male")
    genre = params.get("genre", "")
    lang_instruction = get_language_instruction(language)
    style_guide = get_style_guide(language, channel, genre)

    if language == "zh":
        return f"""
{lang_instruction}

{style_guide}

作为专业作家，请用"雪花写作法"第一步构建故事核心：
主题：{params.get('topic', '')}
类型：{params.get('genre', '')}
频道：{'男频' if channel == 'male' else '女频'}
篇幅：约{params.get('numberOfChapters', 10)}章（每章{params.get('wordNumber', 2000)}字）

请根据【{params.get('genre', '')}】类型和【{'男频' if channel == 'male' else '女频'}】频道的特点，用单句公式概括故事本质。

不同类型的示例：
- 悬疑/惊悚类："当[主角]遭遇[核心事件]，必须[关键行动]，否则[灾难后果]；与此同时，[隐藏的更大危机]正在发酵。"
- 言情/温馨类："当[主角]在[背景环境]中遇见[另一角色]，两人因[契机]产生羁绊，在[成长/治愈过程]中收获[情感结局]。"
- 玄幻/仙侠类："当[主角]获得[机缘]，踏上[修炼之路]，面对[挑战]，逐步成长为[最终成就]。"
- 都市/现实类："当[主角]面临[现实困境]，通过[努力方式]，实现[人生目标]，同时收获[情感/成长]。"

要求：
1. **严格遵循【{params.get('genre', '')}】类型和【{'男频' if channel == 'male' else '女频'}】频道的核心特征和情感基调**
2. 体现人物核心驱动力
3. 暗示世界观或故事背景的关键特点
4. 使用25-100字精准表达

仅返回故事核心文本，不要解释任何内容。"""
    return f"""
{lang_instruction}

{style_guide}

As a professional writer, please use the "Snowflake Method" first step to construct the story core:
Theme: {params.get('topic', '')}
Genre: {params.get('genre', '')}
Channel: {'Male Channel' if channel == 'male' else 'Female Channel'}
Length: Approximately {params.get('numberOfChapters', 10)} chapters ({params.get('wordNumber', 2000)} words per chapter)

Please summarize the essence of the story in one sentence, based on the characteristics of [{params.get('genre', '')}] genre and [{'Male' if channel == 'male' else 'Female'}] channel.

Examples for different genres:
- Thriller/Mystery: "When [protagonist] encounters [core event], they must [key action], otherwise [disaster consequence]; meanwhile, [hidden greater crisis] is brewing."
- Romance: "When [protagonist] meets [other character] in [setting], they form a bond through [connection], and gain [emotional outcome] through [growth/healing process]."
- Fantasy: "When [protagonist] gains [opportunity], embarks on [journey], faces [challenges], and gradually grows into [ultimate achievement]."
- Contemporary: "When [protagonist] faces [real-life challenge], through [effort method], achieves [life goal], while gaining [emotion/growth]."

Requirements:
1. **Strictly follow the core characteristics and emotional tone of [{params.get('genre', '')}] genre and [{'Male' if channel == 'male' else 'Female'}] channel**
2. Reflect the protagonist's core drive
3. Hint at key features of the world or story setting
4. Express precisely in 25-100 words

Return only the story core text, do not explain anything."""


def character_dynamics_prompt(params: dict) -> str:
    language = params.get("language", "zh")
    channel = params.get("channel", "male")
    genre = params.get("genre", "")
    lang_instruction = get_language_instruction(language)
    style_guide = get_style_guide(language, channel, genre)

    if language == "zh":
        return f"""
{lang_instruction}

{style_guide}

基于以下元素：
- 小说类型：{params.get('genre', '通用')}
- 频道：{'男频' if channel == 'male' else '女频'}
- 内容指导：{params.get('userGuidance', '无')}
- 核心种子：{params.get('coreSeed', '')}

请设计3-6个具有动态变化潜力的核心角色，每个角色需包含：
特征：
- 背景、外貌、性别、年龄、职业等
- 角色独特之处或成长空间

核心驱动力三角：
- 表面追求（物质目标）
- 深层渴望（情感需求）
- 灵魂求（哲学层面）

角色弧线设计：
初始状态 → 触发事件 → 内心转变 → 成长节点 → 最终状态

角色关系网（根据【{params.get('genre', '通用')}】类型和【{'男频' if channel == 'male' else '女频'}】频道调整）：
- 与其他角色的关系和互动模式
- 角色间的羁绊或张力来源
- 情感连接点（友情/爱情/亲情/信任等）
- 可能的误解或需要跨越的障碍

**重要**：角色设计需符合【{params.get('genre', '通用')}】类型和【{'男频' if channel == 'male' else '女频'}】频道的情感基调。

要求：
仅给出最终文本，不要解释任何内容。"""
    return f"""
{lang_instruction}

{style_guide}

Based on the following elements:
- Novel Genre: {params.get('genre', 'General')}
- Channel: {'Male Channel' if channel == 'male' else 'Female Channel'}
- Content Guidance: {params.get('userGuidance', 'None')}
- Core Seed: {params.get('coreSeed', '')}

Please design 3-6 core characters with dynamic potential, each character should include:
Characteristics:
- Background, appearance, gender, age, occupation, etc.
- Character's unique traits or growth potential

Core Drive Triangle:
- Surface Pursuit (material goal)
- Deep Desire (emotional need)
- Soul Need (philosophical level)

Character Arc Design:
Initial State → Trigger Event → Inner Change → Growth Node → Final State

Character Relationship Network (adjusted for [{params.get('genre', 'General')}] genre and [{'Male' if channel == 'male' else 'Female'}] channel):
- Relationships and interaction patterns with other characters
- Sources of bonds or tension between characters
- Emotional connection points (friendship/romance/family/trust, etc.)
- Possible misunderstandings or obstacles to overcome

**Important**: Character design must align with the emotional tone of [{params.get('genre', 'General')}] genre and [{'Male' if channel == 'male' else 'Female'}] channel.

Requirement:
Return only the final text, do not explain anything."""


def character_state_prompt(params: dict) -> str:
    language = params.get("language", "zh")
    lang_instruction = get_language_instruction(language)

    if language == "zh":
        return f"""
{lang_instruction}

依据当前角色动力学设定：{params.get('characterDynamics', '')}

请生成一个角色状态文档，内容格式：
例：
张三（男）：
├──物品:
│  ├──青衫：一件破损的青色长袍，带有暗红色的污渍
│  └──寒铁长剑：一柄断裂的铁剑，剑身上刻有古老的符文
├──能力
│  ├──技能1：强大的精神感知能力：能够察觉到周围人的心中活动
│  └──技能2：无形攻击：能够释放一种无法被视觉捕捉的精神攻击
├──状态
│  ├──性别: 男（每个角色必须且只能有一个性别）
│  ├──身体状态: 身材挺拔，穿着华丽的铠甲，面色冷峻
│  └──心理状态: 目前的心态比较平静，但内心隐藏着对柳溪镇未来掌控的野心和不安
├──主要角色间关系网
│  ├──李四：张三从小就与她有关联，对她的成长一直保持关注
│  └──王二：两人之间有着复杂的过去，最近因一场冲突而让对方感到威胁
├──触发或加深的事件
│  ├──村庄内突然出现不明符号：这个不明符号似乎在暗示柳溪镇即将发生重大事件
│  └──李四被刺穿皮肤：这次事件让两人意识到对方的强大实力，促使他们迅速离开队伍

要求：
- 每个角色必须有且仅有一个明确的性别（男/女），不能是双性、无性、跨性别等
- 仅返回编写好的角色状态文本，不要解释任何内容。"""
    return f"""
{lang_instruction}

Based on current character dynamics: {params.get('characterDynamics', '')}

Please generate a character state document with this format:
Example:
John (Male):
├──Items:
│  ├──Blue Robe: A damaged blue robe with dark red stains
│  └──Cold Iron Sword: A broken iron sword with ancient runes
├──Abilities
│  ├──Skill 1: Powerful mental perception: can sense activities in minds of people around
│  └──Skill 2: Invisible Attack: can release a mental attack that cannot be visually detected
├──Status
│  ├──Gender: Male (each character must have exactly one gender)
│  ├──Physical State: Tall stature, wearing ornate armor, cold expression
│  └──Mental State: Currently calm, but hiding ambition and unease about future control
├──Main Character Relationship Network
│  ├──Jane: John has been connected to her since childhood, always watching her growth
│  └──Mike: Complex past between them, recent conflict made each feel threatened
├──Triggering or Deepening Events
│  ├──Unknown symbols appeared in village: seems to hint at major events coming
│  └──Jane was injured: this event made them realize each other's power, prompting them to leave

Requirements:
- Each character must have exactly one clear gender (Male/Female)
- Return only the character state text, do not explain anything."""


def world_building_prompt(params: dict) -> str:
    language = params.get("language", "zh")
    channel = params.get("channel", "male")
    genre = params.get("genre", "")
    lang_instruction = get_language_instruction(language)
    style_guide = get_style_guide(language, channel, genre)

    if language == "zh":
        return f"""
{lang_instruction}

{style_guide}

基于以下元素：
- 小说名称：「{params.get('title', '')}」
- 小说类型：{params.get('genre', '通用')}
- 频道：{'男频' if channel == 'male' else '女频'}
- 内容指导：{params.get('userGuidance', '无')}
- 核心故事："{params.get('coreSeed', '')}"

为服务上述内容，请构建适合【{params.get('genre', '通用')}】类型和【{'男频' if channel == 'male' else '女频'}】频道的世界观：

1. 物理维度：
- 空间结构（地理环境、主要场景）
- 时间背景（故事发生的时代/时间跨度）
- 规则体系（该世界的基本运行法则）

2. 社会维度：
- 社会结构（人物所处的社会环境）
- 文化氛围（风俗、习惯、价值观）
- 生活方式（日常生活的细节设定）

3. 情感维度：
- 贯穿全书的核心意象（如反复出现的场景、物品、象征）
- 环境氛围与故事情感的呼应关系
- 场景设计如何强化【{params.get('genre', '通用')}】类型和【{'男频' if channel == 'male' else '女频'}】频道的情感体验

**重要**：世界观设计需服务于【{params.get('genre', '通用')}】类型的核心体验，营造符合【{'男频' if channel == 'male' else '女频'}】频道特点的氛围。

要求：
每个维度至少包含3个可与角色决策产生互动的动态元素。
仅给出最终文本，不要解释任何内容。"""
    return f"""
{lang_instruction}

{style_guide}

Based on the following elements:
- Novel Title: "{params.get('title', '')}"
- Novel Genre: {params.get('genre', 'General')}
- Channel: {'Male Channel' if channel == 'male' else 'Female Channel'}
- Content Guidance: {params.get('userGuidance', 'None')}
- Core Story: "{params.get('coreSeed', '')}"

To serve the above content, please construct a world suitable for [{params.get('genre', 'General')}] genre and [{'Male' if channel == 'male' else 'Female'}] channel:

1. Physical Dimension:
- Spatial Structure (geography, main scenes)
- Time Background (era/time span of the story)
- Rule System (basic operating laws of this world)

2. Social Dimension:
- Social Structure (social environment where characters live)
- Cultural Atmosphere (customs, habits, values)
- Lifestyle (details of daily life)

3. Emotional Dimension:
- Core imagery throughout the book (recurring scenes, objects, symbols)
- Relationship between environmental atmosphere and story emotions
- How scene design enhances the emotional experience of [{params.get('genre', 'General')}] genre and [{'Male' if channel == 'male' else 'Female'}] channel

**Important**: World design must serve the core experience of [{params.get('genre', 'General')}] genre, creating atmosphere fitting [{'Male' if channel == 'male' else 'Female'}] channel characteristics.

Requirements:
Each dimension should include at least 3 dynamic elements that can interact with character decisions.
Return only the final text, do not explain anything."""


def plot_architecture_prompt(params: dict) -> str:
    language = params.get("language", "zh")
    channel = params.get("channel", "male")
    genre = params.get("genre", "")
    lang_instruction = get_language_instruction(language)
    style_guide = get_style_guide(language, channel, genre)

    if language == "zh":
        return f"""
{lang_instruction}

{style_guide}

基于以下元素：
- 小说名称：「{params.get('title', '')}」
- 小说类型：{params.get('genre', '通用')}
- 频道：{'男频' if channel == 'male' else '女频'}
- 内容指导：{params.get('userGuidance', '无')}
- 核心种子：{params.get('coreSeed', '')}
- 角色体系：{params.get('characterDynamics', '')}
- 世界观：{params.get('worldBuilding', '')}
- 总章节数：{params.get('numberOfChapters', 10)}章

请根据【{params.get('genre', '通用')}】类型和【{'男频' if channel == 'male' else '女频'}】频道，为总共{params.get('numberOfChapters', 10)}章设计宏观情节架构。

【⚠️ 核心约束 — 剧情必须源自世界观和角色设定】
1. 角色职业驱动剧情：主角/配角的职业、技能、身份必须直接推动情节发展。禁止凭空改变角色职业或能力。
2. 世界观机制驱动冲突：世界观中定义的特殊能力、规则、体系（如"吐槽能量"等）必须成为至少2个关键情节节点的核心驱动力。
3. 情节节点必须标注世界观来源：每个关键节点需注明"此情节源于【世界观】中的___设定"，确保剧情与世界观深度绑定。
4. 禁止自相矛盾：不得设计违背世界观规则或角色设定的情节。

【⚠️ 架构层级 — 保持宏观，不要细化到单章】
架构是全局级别的顶层设计，请保持简洁：
- 将整个故事划分为3-5个大阶段（如起→承→转→合），每个阶段覆盖数十到数百章
- 每个阶段只给出1-2个核心事件/转折点，不要列举具体章节
- 每个阶段标注大致章节范围（如"第1-100章"），但不要在阶段内再细分子章节
- **禁止**逐章描述、**禁止**每N章一个节点、**禁止**超过5个阶段

剧情结构需包含以下要素（合并或省略以适应篇幅）：
- 开端铺垫：展示主角的日常状态和世界观（大致章节范围）
- 契机事件：推动故事发展的触发点（大致章节范围）
- 剧情推进：主线、感情线、副线的交织发展（大致章节范围）
- 高潮与转折：核心冲突和关键转折（大致章节范围）
- 收尾结局：符合类型和频道特点的结局处理（大致章节范围）

**重要**：情节设计需符合【{params.get('genre', '通用')}】类型和【{'男频' if channel == 'male' else '女频'}】频道读者的期待，确保情感基调一致。
**控制输出长度，整个架构保持在800字以内**。

仅给出最终文本，不要解释任何内容。"""
    return f"""
{lang_instruction}

{style_guide}

Based on the following elements:
- Novel Title: "{params.get('title', '')}"
- Novel Genre: {params.get('genre', 'General')}
- Channel: {'Male Channel' if channel == 'male' else 'Female Channel'}
- Content Guidance: {params.get('userGuidance', 'None')}
- Core Seed: {params.get('coreSeed', '')}
- Character System: {params.get('characterDynamics', '')}
- World Building: {params.get('worldBuilding', '')}
- Total Chapters: {params.get('numberOfChapters', 10)}

Please design a high-level plot architecture for a total of {params.get('numberOfChapters', 10)} chapters based on [{params.get('genre', 'General')}] genre and [{'Male' if channel == 'male' else 'Female'}] channel.

【⚠️ CORE CONSTRAINTS — Plot Must Derive from World Building and Character Settings】
1. Character occupation drives plot: Protagonist's/supporting characters' occupations, skills, and identities must directly drive plot events. Never arbitrarily change a character's occupation or abilities.
2. World mechanics drive conflict: Special abilities, rules, and systems defined in world building (e.g., "吐槽能量") must be the core driver of at least 2 key plot nodes.
3. Plot nodes must cite world building source: Each key node must note "This plot derives from ___ setting in [World Building]" to ensure deep binding between plot and world.
4. No contradictions: Do not design plot events that violate world building rules or character settings.

【⚠️ ARCHITECTURE LEVEL — Keep It Macro, Do NOT Detail Individual Chapters】
Architecture is a top-level global design. Keep it concise:
- Divide the entire story into 3-5 major phases (e.g., beginning → development → turning point → resolution), each phase covering dozens to hundreds of chapters
- Each phase should only describe 1-2 core events/turning points, do NOT list specific chapters
- Label each phase with a rough chapter range (e.g., "Chapters 1-100"), but do NOT subdivide into sub-chapters within phases
- **DO NOT** describe chapter-by-chapter, **DO NOT** create a node every N chapters, **DO NOT** exceed 5 phases

The plot structure should include these elements (merge or omit as needed):
- Setup: Show protagonist's daily state and world (rough chapter range)
- Trigger: Catalyst event that drives the story forward (rough chapter range)
- Development: Intertwined main plot, romance, and subplots (rough chapter range)
- Climax and Turning Points: Core conflict and key turning points (rough chapter range)
- Resolution: Ending fitting the genre and channel (rough chapter range)

**Important**: Plot design must meet expectations of [{params.get('genre', 'General')}] genre and [{'Male' if channel == 'male' else 'Female'}] channel readers, ensuring consistent emotional tone.
**Keep the entire architecture under 800 words**.

Return only the final text, do not explain anything."""


# ── Blueprint prompts ──────────────────────────────────────────────────


def chapter_blueprint_prompt(params: dict) -> str:
    language = params.get("language", "zh")
    channel = params.get("channel", "male")
    genre = params.get("genre", "")
    lang_instruction = get_language_instruction(language)
    style_guide = get_style_guide(language, channel, genre)

    if language == "zh":
        return f"""
{lang_instruction}

{style_guide}

基于以下元素：
- 小说类型：{params.get('genre', '通用')}
- 频道：{'男频' if channel == 'male' else '女频'}
- 内容指导：{params.get('userGuidance', '无')}
- 小说架构：
{params.get('novelArchitecture', '')}

请根据【{params.get('genre', '通用')}】类型和【{'男频' if channel == 'male' else '女频'}】频道特点设计{params.get('numberOfChapters', 10)}章的节奏分布：

每章需明确：
- 章节定位（角色/事件/主题等）
- 核心内容（剧情推进/情感发展/角色成长等）
- 情感基调（符合【{params.get('genre', '通用')}】类型和【{'男频' if channel == 'male' else '女频'}】频道的情感色彩）
- 伏笔操作（埋设/强化/回收）
- 情节张力（★☆☆☆☆ 到 ★★★★★）

输出格式示例：
第n章 - [标题]
本章定位：[角色/事件/主题/...]
核心作用：[推进/转折/发展/升温/...]
情感强度：[平缓/渐进/高潮/...]
伏笔操作：埋设(A线索)→强化(B关系)...
情节张力：★☆☆☆☆
本章简述：[一句话概括]

要求：
- 使用精炼语言描述，每章字数控制在100字以内。
- 合理安排节奏，确保整体情感曲线的连贯性。
- 在生成{params.get('numberOfChapters', 10)}章前不要出现结局章节。
- **情节设计需符合【{params.get('genre', '通用')}】类型和【{'男频' if channel == 'male' else '女频'}】频道的风格和情感基调**。
- **禁止添加任何分组标题（如"第一幕"、"第1章至第N章节奏分布"等），直接逐章输出！**
- **禁止使用markdown标题格式（#、##等），直接输出每章内容！**

仅给出最终文本，不要解释任何内容。"""
    return f"""
{lang_instruction}

{style_guide}

Based on the following elements:
- Novel Genre: {params.get('genre', 'General')}
- Channel: {'Male Channel' if channel == 'male' else 'Female Channel'}
- Content Guidance: {params.get('userGuidance', 'None')}
- Novel Architecture:
{params.get('novelArchitecture', '')}

Please design the pacing distribution for {params.get('numberOfChapters', 10)} chapters based on [{params.get('genre', 'General')}] genre and [{'Male' if channel == 'male' else 'Female'}] channel characteristics:

Each chapter must specify:
- Chapter positioning (character/event/theme, etc.)
- Core content (plot advancement/emotional development/character growth, etc.)
- Emotional tone (matching [{params.get('genre', 'General')}] genre and [{'Male' if channel == 'male' else 'Female'}] channel emotional color)
- Foreshadowing operations (plant/reinforce/resolve)
- Plot tension (★☆☆☆☆ to ★★★★★)

Output format example:
Chapter n - [Title]
Chapter Positioning: [character/event/theme/...]
Core Function: [advancement/turning point/development/warming up/...]
Emotional Intensity: [calm/gradual/climax/...]
Foreshadowing: plant(A clue)→reinforce(B relationship)...
Plot Tension: ★☆☆☆☆
Chapter Summary: [one sentence summary]

Requirements:
- Use concise language, each chapter under 100 words.
- Arrange pacing reasonably, ensure coherent emotional curve.
- No ending chapter before generating {params.get('numberOfChapters', 10)} chapters.
- **Plot design must match [{params.get('genre', 'General')}] genre and [{'Male' if channel == 'male' else 'Female'}] channel style and emotional tone**.
- **Do NOT add any grouping titles (like "Act One", "Chapter 1-30 Distribution", etc.), output each chapter directly!**
- **Do NOT use markdown heading format (#, ##, etc.), output each chapter content directly!**

Return only the final text, do not explain anything."""


def chunked_chapter_blueprint_prompt(params: dict) -> str:
    language = params.get("language", "zh")
    channel = params.get("channel", "male")
    genre = params.get("genre", "")
    lang_instruction = get_language_instruction(language)
    style_guide = get_style_guide(language, channel, genre)
    existing = params.get("chapterList", "")
    existing_section = f"\n\n当前已有章节目录（若为空则说明是初始生成）：\n{existing}" if existing else ""
    start = params.get("startChapter", 1)
    end = params.get("endChapter", 10)

    if language == "zh":
        return f"""
{lang_instruction}

{style_guide}

基于以下元素：
- 小说类型：{params.get('genre', '通用')}
- 频道：{'男频' if channel == 'male' else '女频'}
- 内容指导：{params.get('userGuidance', '无')}
- 小说架构：
{params.get('novelArchitecture', '')}

需要生成总共{params.get('numberOfChapters', 10)}章的节奏分布，{existing_section}

现在请根据【{params.get('genre', '通用')}】类型和【{'男频' if channel == 'male' else '女频'}】频道特点设计第{start}章到第{end}章的节奏分布：

每章需明确：
- 章节定位（角色/事件/主题等）
- 核心内容（剧情推进/情感发展/角色成长等）
- 情感基调（符合【{params.get('genre', '通用')}】类型和【{'男频' if channel == 'male' else '女频'}】频道的情感色彩）
- 伏笔操作（埋设/强化/回收）
- 情节张力（★☆☆☆☆ 到 ★★★★★）

输出格式示例：
第n章 - [标题]
本章定位：[角色/事件/主题/...]
核心作用：[推进/转折/发展/升温/...]
情感强度：[平缓/渐进/高潮/...]
伏笔操作：埋设(A线索)→强化(B关系)...
情节张力：★☆☆☆☆
本章简述：[一句话概括]

要求：
- 使用精炼语言描述，每章字数控制在100字以内。
- 合理安排节奏，确保整体情感曲线的连贯性。
- 在生成{params.get('numberOfChapters', 10)}章前不要出现结局章节。
- **情节设计需符合【{params.get('genre', '通用')}】类型和【{'男频' if channel == 'male' else '女频'}】频道的风格和情感基调**。
- **禁止添加任何分组标题（如"第一幕"、"第N章至第M章节奏分布"等），直接逐章输出！**
- **禁止使用markdown标题格式（#、##等），直接输出每章内容！**

仅给出最终文本，不要解释任何内容。"""
    return f"""
{lang_instruction}

{style_guide}

Based on the following elements:
- Novel Genre: {params.get('genre', 'General')}
- Channel: {'Male Channel' if channel == 'male' else 'Female Channel'}
- Content Guidance: {params.get('userGuidance', 'None')}
- Novel Architecture:
{params.get('novelArchitecture', '')}

Need to generate {params.get('numberOfChapters', 10)} chapters total,{existing_section}

Now please design chapters {start} to {end} based on [{params.get('genre', 'General')}] genre and [{'Male' if channel == 'male' else 'Female'}] channel characteristics:

Each chapter must specify:
- Chapter positioning (character/event/theme, etc.)
- Core content (plot advancement/emotional development/character growth, etc.)
- Emotional tone (matching [{params.get('genre', 'General')}] genre and [{'Male' if channel == 'male' else 'Female'}] channel emotional color)
- Foreshadowing operations (plant/reinforce/resolve)
- Plot tension (★☆☆☆☆ to ★★★★★)

Output format example:
Chapter n - [Title]
Chapter Positioning: [character/event/theme/...]
Core Function: [advancement/turning point/development/warming up/...]
Emotional Intensity: [calm/gradual/climax/...]
Foreshadowing: plant(A clue)→reinforce(B relationship)...
Plot Tension: ★☆☆☆☆
Chapter Summary: [one sentence summary]

Requirements:
- Use concise language, each chapter under 100 words.
- Arrange pacing reasonably, ensure coherent emotional curve.
- No ending chapter before generating {params.get('numberOfChapters', 10)} chapters.
- **Plot design must match [{params.get('genre', 'General')}] genre and [{'Male' if channel == 'male' else 'Female'}] channel style and emotional tone**.
- **Do NOT add any grouping titles (like "Act One", "Chapter N-M Distribution", etc.), output each chapter directly!**
- **Do NOT use markdown heading format (#, ##, etc.), output each chapter content directly!**

Return only the final text, do not explain anything."""


# ── Chapter prompts ────────────────────────────────────────────────────


def first_chapter_draft_prompt(params: dict) -> str:
    language = params.get("language", "zh")
    channel = params.get("channel", "male")
    genre = params.get("genre", "")
    lang_instruction = get_language_instruction(language)
    style_guide = get_style_guide(language, channel, genre)
    ch = params.get("chapterNumber", 1)
    nxt = params.get("nextChapterNumber", 2)

    if language == "zh":
        return f"""
{lang_instruction}

{style_guide}

【核心指令 - 最高优先级】
你必须严格按照以下章节蓝图撰写正文，蓝图中的关键事件必须全部出现，不得遗漏或偏离！

**字数硬性要求：本章正文必须严格控制在{params.get('wordNumber', 2000)}字左右（上下浮动不超过10%，即{int(params.get('wordNumber', 2000) * 0.9)}-{int(params.get('wordNumber', 2000) * 1.1)}字），超出上限或不足下限均视为不合格！**

========================================
📌 本章蓝图（必须严格执行）
========================================
第{ch}章《{params.get('chapterTitle', '')}》：
├── 章节定位：{params.get('chapterRole', '')}
├── 核心作用：{params.get('chapterPurpose', '')}
├── 悬念密度：{params.get('suspenseLevel', '中等')}
├── 伏笔设计：{params.get('foreshadowing', '')}
├── 转折程度：{params.get('plotTwistLevel', '★☆☆☆☆')}
├── 字数要求：{params.get('wordNumber', 2000)}字
├── 核心人物：{params.get('charactersInvolved', '(未指定)')}
├── 关键道具：{params.get('keyItems', '(未指定)')}
├── 场景地点：{params.get('sceneLocation', '(未指定)')}
├── 时间压力：{params.get('timeConstraint', '(未指定)')}
└── 📋 章节简述（必须完整呈现以下事件）：
    {params.get('chapterSummary', '')}

⚠️ 强制要求：
1. 章节简述中的每个事件都必须在正文中出现
2. 事件顺序、人物、场景必须与简述一致
3. 不得添加与简述无关的支线剧情
4. 不得遗漏简述中的任何关键节点
{params.get('newCharacters', '')}{params.get('sceneConstraints', '')}
========================================
📖 参考上下文（辅助理解，不可覆盖蓝图）
========================================
【小说设定】
{params.get('novelSetting', '')}

【下一章节目录】（仅供铺垫参考，切勿写出下一章内容！）
第{nxt}章《{params.get('nextChapterTitle', '')}》
├── 章节定位：{params.get('nextChapterRole', '')}
├── 核心作用：{params.get('nextChapterPurpose', '')}
└── 章节简述：{params.get('nextChapterSummary', '')}

========================================
✍️ 写作要求
========================================
**【字数控制 - 最重要】本章正文严格控制在{params.get('wordNumber', 2000)}字左右（{int(params.get('wordNumber', 2000) * 0.9)}-{int(params.get('wordNumber', 2000) * 1.1)}字区间），不要超过上限，也不要低于下限！**

1. 严格遵循本章蓝图，确保简述中所有事件完整呈现
2. **仅围绕蓝图简述中的事件展开描写，不要脑补新增事件、新场景或支线剧情**
3. 根据【{params.get('genre', '通用')}】类型和【{'男频' if channel == 'male' else '女频'}】频道特点，适当展开对话、心理描写和环境细节，但不得超过字数上限
4. 格式要求：
   - 仅返回正文内容
   - 不使用分章节小标题
   - 不使用markdown格式
   - 段落短小（每段不超过3-4句话）
   - 只写本章剧情，不包含下一章内容

额外指导：{params.get('userGuidance', '(无)')}"""
    return f"""
{lang_instruction}

{style_guide}

【Core Instruction - Highest Priority】
You must strictly follow the chapter blueprint below. All key events in the blueprint must appear without omission or deviation!

**Word Count Requirement: The chapter text must be strictly within {params.get('wordNumber', 2000)} words (range: {int(params.get('wordNumber', 2000) * 0.9)}-{int(params.get('wordNumber', 2000) * 1.1)} words). Exceeding the upper limit or falling below the lower limit is NOT acceptable!**

========================================
📌 Chapter Blueprint (Must Execute Strictly)
========================================
Chapter {ch} "{params.get('chapterTitle', '')}":
├── Chapter Positioning: {params.get('chapterRole', '')}
├── Core Function: {params.get('chapterPurpose', '')}
├── Suspense Density: {params.get('suspenseLevel', '中等')}
├── Foreshadowing: {params.get('foreshadowing', '')}
├── Twist Level: {params.get('plotTwistLevel', '★☆☆☆☆')}
├── Word Count Requirement: {params.get('wordNumber', 2000)} words
├── Key Characters: {params.get('charactersInvolved', '(Not specified)')}
├── Key Items: {params.get('keyItems', '(Not specified)')}
├── Scene Location: {params.get('sceneLocation', '(Not specified)')}
├── Time Constraint: {params.get('timeConstraint', '(Not specified)')}
└── 📋 Chapter Summary (Must fully present these events):
    {params.get('chapterSummary', '')}

⚠️ Mandatory Requirements:
1. Every event in the chapter summary must appear in the text
2. Event order, characters, scenes must match the summary
3. No unrelated subplot threads beyond the summary
4. No omission of any key nodes in the summary
{params.get('newCharacters', '')}{params.get('sceneConstraints', '')}
========================================
📖 Reference Context (For understanding, cannot override blueprint)
========================================
【Novel Setting】
{params.get('novelSetting', '')}

【Next Chapter Outline】 (For foreshadowing reference only, do not write next chapter content!)
Chapter {nxt} "{params.get('nextChapterTitle', '')}"
├── Chapter Positioning: {params.get('nextChapterRole', '')}
├── Core Function: {params.get('nextChapterPurpose', '')}
└── Chapter Summary: {params.get('nextChapterSummary', '')}

========================================
✍️ Writing Requirements
========================================
**【Word Count - MOST IMPORTANT】The chapter text must be strictly within {params.get('wordNumber', 2000)} words (range: {int(params.get('wordNumber', 2000) * 0.9)}-{int(params.get('wordNumber', 2000) * 1.1)} words). Do NOT exceed the upper limit and do NOT fall below the lower limit!**

1. Strictly follow the chapter blueprint, ensure all summary events are fully presented
2. **Only expand on events already in the blueprint summary. Do NOT hallucinate new events, new scenes, or subplot threads.**
3. Based on [{params.get('genre', 'General')}] genre and [{'Male' if channel == 'male' else 'Female'}] channel style, appropriately add dialogue, psychological description, and environmental details, but DO NOT exceed the word count upper limit.
4. Format requirements:
   - Return only the chapter text content
   - No sub-chapter headings
   - No markdown formatting
   - Short paragraphs (max 3-4 sentences each)
   - Write only this chapter, no next chapter content

Additional Guidance: {params.get('userGuidance', '(None)')}"""


def next_chapter_draft_prompt(params: dict) -> str:
    language = params.get("language", "zh")
    channel = params.get("channel", "male")
    genre = params.get("genre", "")
    lang_instruction = get_language_instruction(language)
    style_guide = get_style_guide(language, channel, genre)
    ch = params.get("chapterNumber", 2)
    nxt_num = params.get("nextChapterNumber", 0)

    if language == "zh":
        next_info = ""
        if nxt_num:
            next_info = f"""
【下一章节目录】（仅供铺垫参考，切勿写出下一章内容！）
第{nxt_num}章《{params.get('nextChapterTitle', '')}》：
├── 章节定位：{params.get('nextChapterRole', '')}
├── 核心作用：{params.get('nextChapterPurpose', '')}
├── 悬念密度：{params.get('nextSuspenseLevel', '中等')}
├── 伏笔设计：{params.get('nextForeshadowing', '无特殊伏笔')}
├── 转折程度：{params.get('nextPlotTwistLevel', '★☆☆☆☆')}
└── 章节简述：{params.get('nextChapterSummary', '')}"""

        return f"""
{lang_instruction}

{style_guide}

【核心指令 - 最高优先级】
你必须严格按照以下章节蓝图撰写正文，蓝图中的关键事件必须全部出现，不得遗漏或偏离！

**字数硬性要求：本章正文必须严格控制在{params.get('wordNumber', 2000)}字左右（上下浮动不超过10%，即{int(params.get('wordNumber', 2000) * 0.9)}-{int(params.get('wordNumber', 2000) * 1.1)}字），超出上限或不足下限均视为不合格！**

========================================
📌 本章蓝图（必须严格执行）
========================================
第{ch}章《{params.get('chapterTitle', '')}》：
├── 章节定位：{params.get('chapterRole', '')}
├── 核心作用：{params.get('chapterPurpose', '')}
├── 悬念密度：{params.get('suspenseLevel', '中等')}
├── 伏笔设计：{params.get('foreshadowing', '')}
├── 转折程度：{params.get('plotTwistLevel', '★☆☆☆☆')}
├── 字数要求：{params.get('wordNumber', 2000)}字
├── 核心人物：{params.get('charactersInvolved', '(未指定)')}
├── 关键道具：{params.get('keyItems', '(未指定)')}
├── 场景地点：{params.get('sceneLocation', '(未指定)')}
├── 时间压力：{params.get('timeConstraint', '(未指定)')}
└── 📋 章节简述（必须完整呈现以下事件）：
    {params.get('chapterSummary', '')}

⚠️ 强制要求：
1. 章节简述中的每个事件都必须在正文中出现
2. 事件顺序、人物、场景必须与简述一致
3. 不得添加与简述无关的支线剧情
4. 不得遗漏简述中的任何关键节点
{params.get('newCharacters', '')}{params.get('sceneConstraints', '')}
========================================
📖 参考上下文（辅助理解，不可覆盖蓝图）
========================================
【前章结尾段】
{params.get('previousChapterExcerpt', '')}

【前文摘要】（仅供参考，如与蓝图冲突，以蓝图为准）
{params.get('globalSummary', '')}

【角色状态】
{params.get('characterState', '')}

【用户指导】
{params.get('userGuidance', '(无)')}

【当前章节摘要】
{params.get('shortSummary', '(无)')}
{next_info}

========================================
✍️ 写作要求
========================================
**【字数控制 - 最重要】本章正文严格控制在{params.get('wordNumber', 2000)}字左右（{int(params.get('wordNumber', 2000) * 0.9)}-{int(params.get('wordNumber', 2000) * 1.1)}字区间），不要超过上限，也不要低于下限！**

1. 严格遵循本章蓝图，确保简述中所有事件完整呈现
2. **仅围绕蓝图简述中的事件展开描写，不要脑补新增事件、新场景或支线剧情**
3. 与前章结尾自然衔接
4. 根据【{params.get('genre', '通用')}】类型和【{'男频' if channel == 'male' else '女频'}】频道特点，适当展开对话、心理描写和环境细节，但不得超过字数上限
5. 格式要求：
   - 仅返回正文内容
   - 不使用分章节小标题
   - 不使用markdown格式
   - 段落短小（每段不超过3-4句话）"""
    # English version
    next_info = ""
    if nxt_num:
        next_info = f"""
【Next Chapter Outline】 (For foreshadowing reference only, do not write next chapter content!)
Chapter {nxt_num} "{params.get('nextChapterTitle', '')}":
├── Chapter Positioning: {params.get('nextChapterRole', '')}
├── Core Function: {params.get('nextChapterPurpose', '')}
├── Suspense Density: {params.get('nextSuspenseLevel', '中等')}
├── Foreshadowing: {params.get('nextForeshadowing', '无特殊伏笔')}
├── Twist Level: {params.get('nextPlotTwistLevel', '★☆☆☆☆')}
└── Chapter Summary: {params.get('nextChapterSummary', '')}"""

    return f"""
{lang_instruction}

{style_guide}

【Core Instruction - Highest Priority】
You must strictly follow the chapter blueprint below. All key events in the blueprint must appear without omission or deviation!

**Word Count Requirement: The chapter text must be strictly within {params.get('wordNumber', 2000)} words (range: {int(params.get('wordNumber', 2000) * 0.9)}-{int(params.get('wordNumber', 2000) * 1.1)} words). Exceeding the upper limit or falling below the lower limit is NOT acceptable!**

========================================
📌 Chapter Blueprint (Must Execute Strictly)
========================================
Chapter {ch} "{params.get('chapterTitle', '')}":
├── Chapter Positioning: {params.get('chapterRole', '')}
├── Core Function: {params.get('chapterPurpose', '')}
├── Suspense Density: {params.get('suspenseLevel', '中等')}
├── Foreshadowing: {params.get('foreshadowing', '')}
├── Twist Level: {params.get('plotTwistLevel', '★☆☆☆☆')}
├── Word Count Requirement: {params.get('wordNumber', 2000)} words
├── Key Characters: {params.get('charactersInvolved', '(Not specified)')}
├── Key Items: {params.get('keyItems', '(Not specified)')}
├── Scene Location: {params.get('sceneLocation', '(Not specified)')}
├── Time Constraint: {params.get('timeConstraint', '(Not specified)')}
└── 📋 Chapter Summary (Must fully present these events):
    {params.get('chapterSummary', '')}

⚠️ Mandatory Requirements:
1. Every event in the chapter summary must appear in the text
2. Event order, characters, scenes must match the summary
3. No unrelated subplot threads beyond the summary
4. No omission of any key nodes in the summary
{params.get('newCharacters', '')}{params.get('sceneConstraints', '')}
========================================
📖 Reference Context (For understanding, cannot override blueprint)
========================================
【Previous Chapter Ending】
{params.get('previousChapterExcerpt', '')}

【Previous Summary】 (Reference only, blueprint takes precedence if conflicts)
{params.get('globalSummary', '')}

【Character State】
{params.get('characterState', '')}

【User Guidance】
{params.get('userGuidance', '(None)')}

【Current Chapter Summary】
{params.get('shortSummary', '(None)')}
{next_info}

========================================
✍️ Writing Requirements
========================================
**【Word Count - MOST IMPORTANT】The chapter text must be strictly within {params.get('wordNumber', 2000)} words (range: {int(params.get('wordNumber', 2000) * 0.9)}-{int(params.get('wordNumber', 2000) * 1.1)} words). Do NOT exceed the upper limit and do NOT fall below the lower limit!**

1. Strictly follow the chapter blueprint, ensure all summary events are fully presented
2. **Only expand on events already in the blueprint summary. Do NOT hallucinate new events, new scenes, or subplot threads.**
3. Naturally connect with previous chapter ending
4. Based on [{params.get('genre', 'General')}] genre and [{'Male' if channel == 'male' else 'Female'}] channel style, appropriately add dialogue, psychological description, and environmental details, but DO NOT exceed the word count upper limit.
5. Format requirements:
   - Return only the chapter text content
   - No sub-chapter headings
   - No markdown formatting
   - Short paragraphs (max 3-4 sentences each)"""


def enrich_chapter_prompt(params: dict) -> str:
    language = params.get("language", "zh")
    lang_instruction = get_language_instruction(language)

    if language == "zh":
        return f"""
{lang_instruction}

以下章节文本较短，请在保持剧情连贯的前提下进行扩写，使其更充实，接近 {params.get('wordNumber', 2000)} 字左右。

原内容：
{params.get('chapterText', '')}

要求：
- 保持剧情连贯性
- 增加环境描写和心理描写
- 丰富对话和场景细节
- 仅给出最终文本，不要解释任何内容"""
    return f"""
{lang_instruction}

The following chapter text is short. Please expand it while maintaining plot coherence, making it fuller, approaching {params.get('wordNumber', 2000)} words.

Original Content:
{params.get('chapterText', '')}

Requirements:
- Maintain plot coherence
- Add environmental and psychological descriptions
- Enrich dialogue and scene details
- Return only the final text, do not explain anything"""


def blueprint_check_prompt(params: dict) -> str:
    language = params.get("language", "zh")
    lang_instruction = get_language_instruction(language)

    if language == "zh":
        return f"""
{lang_instruction}

请检查以下章节正文是否严格遵循蓝图简述。

【蓝图简述】
{params.get('chapterSummary', '')}

【生成的章节正文】
{params.get('chapterText', '')}

请评估蓝图执行情况：
1. 列出蓝图简述中要求的所有关键事件
2. 检查每个关键事件是否在正文中出现
3. 给出覆盖率评估

请按以下格式输出：

关键事件列表：
- 事件1：[出现/缺失]
- 事件2：[出现/缺失]
- 事件3：[出现/缺失]
...

覆盖率：XX%
偏离程度：[无偏离/轻微偏离/严重偏离/完全偏离]

如果偏离程度为"严重偏离"或"完全偏离"，请简要说明偏离内容。"""
    return f"""
{lang_instruction}

Please check whether the following chapter text strictly follows the blueprint summary.

【Blueprint Summary】
{params.get('chapterSummary', '')}

【Generated Chapter Text】
{params.get('chapterText', '')}

Please evaluate blueprint execution:
1. List all key events required in the blueprint summary
2. Check whether each key event appears in the text
3. Give coverage rate assessment

Please output in this format:

Key Event List:
- Event 1: [Present/Missing]
- Event 2: [Present/Missing]
- Event 3: [Present/Missing]
...

Coverage Rate: XX%
Deviation Level: [No deviation/Minor deviation/Major deviation/Complete deviation]

If deviation level is "Major deviation" or "Complete deviation", briefly explain the deviation content."""


# ── Utility prompts ────────────────────────────────────────────────────


def summary_prompt(params: dict) -> str:
    language = params.get("language", "zh")
    lang_instruction = get_language_instruction(language)

    if language == "zh":
        return f"""
{lang_instruction}

以下是新完成的章节文本：
{params.get('chapterText', '')}

这是当前的前文摘要（可为空）：
{params.get('globalSummary', '(无)')}

请根据本章新增内容，更新前文摘要。
要求：
- 保留既有重要信息，同时融入新剧情要点
- 以简洁、连贯的语言描述全书进展
- 客观描绘，不展开联想或解释
- 总字数控制在2000字以内

仅返回前文摘要文本，不要解释任何内容。"""
    return f"""
{lang_instruction}

Here is the newly completed chapter text:
{params.get('chapterText', '')}

This is the current summary (may be empty):
{params.get('globalSummary', '(None)')}

Please update the summary based on the new chapter content.
Requirements:
- Keep existing important information while integrating new plot points
- Describe the book's progress in concise, coherent language
- Objective description without elaboration or explanation
- Total word count under 2000 words

Return only the summary text, do not explain anything."""


def update_character_state_prompt(params: dict) -> str:
    language = params.get("language", "zh")
    lang_instruction = get_language_instruction(language)

    if language == "zh":
        return f"""
{lang_instruction}

以下是新完成的章节文本：
{params.get('chapterText', '')}

这是当前的角色状态文档：
{params.get('oldState', '')}

请更新主要角色状态，保持原有格式结构。

要求：
- 请直接在已有文档基础上进行增删
- 不改变原有结构，语言尽量简洁、有条理
- 新出场角色简要描述即可，淡出视线的角色可删除

仅返回更新后的角色状态文本，不要解释任何内容。"""
    return f"""
{lang_instruction}

Here is the newly completed chapter text:
{params.get('chapterText', '')}

This is the current character state document:
{params.get('oldState', '')}

Please update the main character states, maintaining the original format structure.

Requirements:
- Add or remove directly on the existing document basis
- Do not change the original structure, keep language concise and organized
- Briefly describe new characters, remove characters fading from focus

Return only the updated character state text, do not explain anything."""


# ── Compass/Graph prompts ─────────────────────────────────────────────


def extract_graph_prompt(params: dict) -> str:
    language = params.get("language", "zh")
    lang_instruction = get_language_instruction(language)

    if language == "zh":
        return f"""
{lang_instruction}

你是一个小说分析引擎。请从以下小说架构数据中提取实体关系图谱，输出严格的 JSON。

=== 角色体系 ===
{params.get('characterDynamics', '')}

=== 角色状态 ===
{params.get('characterState', '')}

=== 世界观 ===
{params.get('worldBuilding', '')}

=== 情节架构 ===
{params.get('plotArchitecture', '')}

请提取以下四类实体：
1. character（角色）：所有命名角色
2. faction（阵营/组织）：明确的组织、门派、势力
3. location（地点）：重要场景地点
4. item（物品）：关键道具、武器、信物

以及实体间的关系，关系类型限定为：
- hostile（敌对）、romantic（情感/恋爱）、alliance（同盟/契约）
- neutral（中立）、family（亲属）、mentor（师徒/指导）

输出格式（严格 JSON，不要任何解释文字）：
{{
  "nodes": [
    {{
      "id": "char_<拼音简写>",
      "label": "角色名",
      "type": "character",
      "importance": 8,
      "faction": "阵营名或null",
      "status": "active",
      "bio": "一句话简介",
      "traits": ["特征1", "特征2"],
      "firstAppearance": 0
    }}
  ],
  "edges": [
    {{
      "id": "edge_<source>_<target>",
      "source": "char_xxx",
      "target": "char_yyy",
      "relationType": "alliance",
      "label": "关系简述",
      "strength": 7,
      "description": "详细关系描述",
      "events": ["关键事件1"]
    }}
  ]
}}

要求：
- importance 范围 1-10，主角 9-10，重要配角 5-7，龙套 1-4
- strength 范围 1-10，核心关系 7-10，一般关系 3-6
- 每个 node 的 id 必须唯一，使用类型前缀 + 拼音简写（如 char_zhangsan, fac_zhengdao, loc_liuxi, item_hanjian）
- 仅输出 JSON，不要 markdown 代码块标记"""
    return f"""
{lang_instruction}

You are a novel analysis engine. Please extract entity relationship graph from the following novel architecture data, output strict JSON.

=== Character System ===
{params.get('characterDynamics', '')}

=== Character State ===
{params.get('characterState', '')}

=== World Building ===
{params.get('worldBuilding', '')}

=== Plot Architecture ===
{params.get('plotArchitecture', '')}

Please extract these four entity types:
1. character: All named characters
2. faction: Organizations, sects, forces
3. location: Important scene locations
4. item: Key items, weapons, tokens

And relationships between entities, relation types limited to:
- hostile, romantic, alliance, neutral, family, mentor

Output format (strict JSON, no explanation text):
{{
  "nodes": [
    {{
      "id": "char_<abbreviated_id>",
      "label": "Character Name",
      "type": "character",
      "importance": 8,
      "faction": "faction name or null",
      "status": "active",
      "bio": "One sentence summary",
      "traits": ["trait1", "trait2"],
      "firstAppearance": 0
    }}
  ],
  "edges": [
    {{
      "id": "edge_<source>_<target>",
      "source": "char_xxx",
      "target": "char_yyy",
      "relationType": "alliance",
      "label": "Relationship summary",
      "strength": 7,
      "description": "Detailed relationship description",
      "events": ["Key event 1"]
    }}
  ]
}}

Requirements:
- importance range 1-10, protagonist 9-10, key supporting 5-7, minor 1-4
- strength range 1-10, core relationship 7-10, general 3-6
- Each node id must be unique, use type prefix + abbreviated id (e.g. char_john, fac_order, loc_castle, item_sword)
- Output only JSON, no markdown code block markers"""


def extract_chapter_delta_prompt(params: dict) -> str:
    language = params.get("language", "zh")
    lang_instruction = get_language_instruction(language)
    import json as _json

    nodes_json = _json.dumps([{"id": n.get("id"), "label": n.get("label"), "type": n.get("type"), "status": n.get("status")} for n in params.get("currentNodes", [])], ensure_ascii=False)
    edges_json = _json.dumps([{"id": e.get("id"), "source": e.get("source"), "target": e.get("target"), "relationType": e.get("relationType"), "label": e.get("label")} for e in params.get("currentEdges", [])], ensure_ascii=False)

    if language == "zh":
        return f"""
{lang_instruction}

你是一个小说分析引擎。请分析以下章节内容，输出关系图谱的变更（delta），严格 JSON 格式。

=== 当前图谱状态 ===
节点：{nodes_json}
关系：{edges_json}

=== 第 {params.get('chapterNumber', 1)} 章内容 ===
{params.get('chapterText', '')}

请分析本章内容，输出以下变更：

{{
  "newNodes": [
    {{ "id": "char_xxx", "label": "名字", "type": "character", "importance": 5, "faction": null, "status": "active", "bio": "简介", "traits": [], "firstAppearance": {params.get('chapterNumber', 1)} }}
  ],
  "updatedNodes": [
    {{ "id": "已有节点id", "changes": {{ "status": "deceased", "importance": 7 }} }}
  ],
  "removedNodeIds": [],
  "newEdges": [
    {{ "id": "edge_x_y", "source": "char_x", "target": "char_y", "relationType": "hostile", "label": "关系", "strength": 5, "description": "描述", "events": ["事件"] }}
  ],
  "updatedEdges": [
    {{ "id": "已有边id", "changes": {{ "relationType": "hostile", "strength": 9, "events": ["新事件"] }} }}
  ],
  "removedEdgeIds": []
}}

要求：
- 仅输出有变化的内容，没有变化的字段不要包含
- 如果本章没有任何变化，所有数组返回空 []
- 角色死亡时 status 改为 "deceased"，角色暂时离场改为 "offline"
- 关系转变时更新 relationType 和 events
- 仅输出 JSON，不要 markdown 代码块标记"""
    return f"""
{lang_instruction}

You are a novel analysis engine. Please analyze the following chapter content, output graph changes (delta), strict JSON format.

=== Current Graph State ===
Nodes: {nodes_json}
Edges: {edges_json}

=== Chapter {params.get('chapterNumber', 1)} Content ===
{params.get('chapterText', '')}

Please analyze this chapter, output the following changes:

{{
  "newNodes": [
    {{ "id": "char_xxx", "label": "Name", "type": "character", "importance": 5, "faction": null, "status": "active", "bio": "Summary", "traits": [], "firstAppearance": {params.get('chapterNumber', 1)} }}
  ],
  "updatedNodes": [
    {{ "id": "existing node id", "changes": {{ "status": "deceased", "importance": 7 }} }}
  ],
  "removedNodeIds": [],
  "newEdges": [
    {{ "id": "edge_x_y", "source": "char_x", "target": "char_y", "relationType": "hostile", "label": "Relation", "strength": 5, "description": "Description", "events": ["Event"] }}
  ],
  "updatedEdges": [
    {{ "id": "existing edge id", "changes": {{ "relationType": "hostile", "strength": 9, "events": ["New event"] }} }}
  ],
  "removedEdgeIds": []
}}

Requirements:
- Only output changed content, unchanged fields not included
- If no changes, return all empty arrays []
- Character death: status "deceased", temporary exit: "offline"
- Relationship change: update relationType and events
- Output only JSON, no markdown code block markers"""


def audit_graph_prompt(params: dict) -> str:
    language = params.get("language", "zh")
    lang_instruction = get_language_instruction(language)

    if language == "zh":
        return f"""
{lang_instruction}

你是一个小说逻辑审计引擎。请检查以下小说的关系图谱快照序列，找出逻辑不一致之处。

=== 章节大纲 ===
{params.get('chapterBlueprint', '')}

=== 图谱快照序列 ===
{params.get('snapshotsText', '')}

请检查以下类型的逻辑问题：
1. dead_reappear：角色在某章死亡后，在后续章节又出现互动
2. missing_setup：两个角色突然产生关系，但之前没有任何铺垫
3. faction_conflict：角色的阵营归属与其关系网络矛盾
4. orphan_thread：某条关系线在中途断裂，没有后续发展也没有交代
5. weight_imbalance：配角戏份权重超过主角，可能抢夺主线

输出格式（严格 JSON）：
{{
  "inconsistencies": [
    {{
      "type": "类型",
      "severity": "error",
      "nodeIds": ["char_xxx"],
      "edgeIds": [],
      "chapters": [10, 15],
      "message": "描述信息"
    }}
  ]
}}

severity 分为：error（严重逻辑错误）、warning（潜在问题）、info（建议优化）
仅输出 JSON，不要 markdown 代码块标记"""
    return f"""
{lang_instruction}

You are a novel logic audit engine. Please check the following novel's graph snapshot sequence, find logical inconsistencies.

=== Chapter Blueprint ===
{params.get('chapterBlueprint', '')}

=== Graph Snapshot Sequence ===
{params.get('snapshotsText', '')}

Please check these types of logic issues:
1. dead_reappear: Character appears after death in later chapters
2. missing_setup: Two characters suddenly develop relationship without setup
3. faction_conflict: Character's faction contradicts their relationship network
4. orphan_thread: Relationship line breaks mid-way without resolution
5. weight_imbalance: Supporting character weight exceeds protagonist

Output format (strict JSON):
{{
  "inconsistencies": [
    {{
      "type": "type_name",
      "severity": "error",
      "nodeIds": ["char_xxx"],
      "edgeIds": [],
      "chapters": [10, 15],
      "message": "Description message"
    }}
  ]
}}

severity levels: error (major logic error), warning (potential issue), info (optimization suggestion)
Output only JSON, no markdown code block markers"""


def extract_chapter_graph_prompt(params: dict) -> str:
    language = params.get("language", "zh")
    lang_instruction = get_language_instruction(language)
    char_state = params.get("characterState", "")
    char_state_section = f"\n=== 当前角色状态 ===\n{char_state}" if char_state else ""

    if language == "zh":
        return f"""
{lang_instruction}

你是一个小说分析引擎。请从以下单章内容中提取本章涉及的人物关系图谱，输出严格 JSON。

=== 第 {params.get('chapterNumber', 1)} 章内容 ===
{params.get('chapterText', '')}
{char_state_section}

请提取本章中出场或被提及的所有角色及其关系：

输出格式（严格 JSON，不要任何解释文字）：
{{
  "nodes": [
    {{
      "id": "char_<拼音简写>",
      "label": "角色名",
      "type": "character",
      "importance": 8,
      "faction": "阵营名或null",
      "status": "active",
      "bio": "本章中的角色表现（一句话）"
    }}
  ],
  "edges": [
    {{
      "source": "char_xxx",
      "target": "char_yyy",
      "relationType": "alliance",
      "label": "关系简述",
      "strength": 7
    }}
  ]
}}

要求：
- 仅提取本章中实际出场或被提及的角色
- importance 范围 1-10，本章戏份越多越高
- strength 范围 1-10，本章互动越密切越高
- relationType 限定为：hostile / romantic / alliance / neutral / family / mentor
- 仅输出 JSON，不要 markdown 代码块标记"""
    char_state_section_en = f"\n=== Current Character State ===\n{char_state}" if char_state else ""
    return f"""
{lang_instruction}

You are a novel analysis engine. Please extract character relationship graph from the following chapter content, output strict JSON.

=== Chapter {params.get('chapterNumber', 1)} Content ===
{params.get('chapterText', '')}
{char_state_section_en}

Please extract all characters appearing or mentioned in this chapter and their relationships:

Output format (strict JSON, no explanation text):
{{
  "nodes": [
    {{
      "id": "char_<abbreviated_id>",
      "label": "Character Name",
      "type": "character",
      "importance": 8,
      "faction": "faction name or null",
      "status": "active",
      "bio": "Character performance in this chapter (one sentence)"
    }}
  ],
  "edges": [
    {{
      "source": "char_xxx",
      "target": "char_yyy",
      "relationType": "alliance",
      "label": "Relationship summary",
      "strength": 7
    }}
  ]
}}

Requirements:
- Only extract characters actually appearing or mentioned in this chapter
- importance range 1-10, more scenes = higher
- strength range 1-10, more interaction = higher
- relationType limited to: hostile / romantic / alliance / neutral / family / mentor
- Output only JSON, no markdown code block markers"""
