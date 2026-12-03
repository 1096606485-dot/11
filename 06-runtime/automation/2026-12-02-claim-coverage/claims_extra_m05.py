# -*- coding: utf-8 -*-
"""第5章补充 claim：为马格林《世界设计史》既有 KU 补写可核查陈述，不新建知识元。"""

CHAPTER = dict(
    key="m05",
    tag="vol1-ch05",
    doc_id="2015-margolin-world-history-design-ch05",
    source_file="02-sources/2015-margolin-world-history-design-ch05/original.md",
    citation=("维克多·马格林：《世界设计史》第一卷，王树良等译，南京：江苏凤凰美术出版社，出版年未载，"
              "第5章，pp. 095–114；原文 Victor Margolin, *World History of Design*, vol. 1 "
              "(London: Bloomsbury Academic, 2015)."),
)

CLAIMS = [
    dict(slug="qin-mausoleum-official-kilns", type="factual_claim", span="L19–L19",
         statement="秦始皇于公元前221年统一中国，其西安帝陵出土数千件等身兵马俑；陶俑由高度严密的官窑生产，每个由约七大部分塑造后以湿黏土粘接。",
         statement_en="Qin Shi Huang unified China in 221 BCE, and his mausoleum near Xi'an yielded thousands of life-size terracotta soldiers and horses; the figures were produced by highly organized official kilns, each built from about seven separately shaped parts joined with wet clay.",
         supported_by=["china", "qin-emperor-mausoleum"]),

    dict(slug="han-lacquerware-division", type="factual_claim", span="L27–L27",
         statement="汉代（公元前206—公元220年）官营漆器工场劳动分工明确，工匠包括漆匠、轮金工、画家与抛光工，并由监工监管；胸带马具也在汉代广泛使用。",
         statement_en="In the Han dynasty (206 BCE–220 CE) state-run lacquer workshops had a clear division of labor among lacquerers, gilders, painters and polishers under supervisors; the breast-strap horse harness was also widely used in the Han period.",
         supported_by=["han-dynasty", "han-lacquerware"]),

    dict(slug="junk-ship-design", type="factual_claim", span="L33–L33",
         statement="中式帆船具有方形船尾与平底船体，其帆可向内转向以适应顶风航行；汉代之后的朝代继续改良帆船，明代舰队规模可达400艘。",
         statement_en="The Chinese junk had a square stern and flat-bottomed hull, and its sails could be turned inward to sail into the wind; dynasties after the Han continued to improve the junk, and Ming fleets could number 400 ships.",
         supported_by=["junk-ship"]),

    dict(slug="kublai-khan-yuan", type="factual_claim", span="L41–L41",
         statement="蒙古可汗忽必烈于1279年击败南宋，并在中国南部建立元朝，宋朝统治至此结束。",
         statement_en="The Mongol khan Kublai defeated the Southern Song in 1279 and established the Yuan dynasty in southern China, ending Song rule.",
         supported_by=["kublai-khan"]),

    dict(slug="cizhou-pillow-symbolism", type="factual_claim", span="L57–L57",
         statement="北宋磁州窑瓷枕常绘不寻常图案，并有树叶或动物造型，因为人们认为枕头能传递所表现物象的特殊品质。",
         statement_en="Northern Song Cizhou ware pillows often bore unusual painted patterns and leaf or animal shapes, because people believed a pillow could convey the special qualities of the object depicted.",
         supported_by=["cizhou-pillow"]),

    dict(slug="curved-shaft-plow-song", type="factual_claim", span="L59–L59",
         statement="宋代改良了唐代的曲辕犁，铁犁专用于开垦荒地，并附加短厚刀片以切断芦苇与根茎。",
         statement_en="The Song improved the Tang curved-shaft plow; the iron plow was designed specifically for reclaiming wasteland and carried a short, thick blade to cut reeds and roots.",
         supported_by=["curved-shaft-plow"]),

    dict(slug="needham-paddle-wheel-navy", type="interpretive_claim", span="L67–L67",
         statement="李约瑟认为，1162—1183年间宋朝海军建造了大量不同大小的明轮船，有的船单侧就有十一个桨轮。",
         statement_en="Joseph Needham held that between 1162 and 1183 the Song navy built many paddle-wheel ships of different sizes, some with eleven paddle wheels on one side alone.",
         supported_by=["joseph-needham"]),

    dict(slug="zhang-xu-cursive", type="factual_claim", span="L81–L81",
         statement="张旭是唐玄宗时期官员、饮中八仙之一，以草书闻名，其风格据说受一位舞者启发，传为他的《古诗四帖》可见其笔法韵律。",
         statement_en="Zhang Xu was an official under Emperor Xuanzong and one of the Eight Immortals of the Wine Cup, famous for cursive script whose style was said to be inspired by a dancer; the attributed Four Ancient Poems shows the rhythm of his brushwork.",
         supported_by=["zhang-xu"]),

    dict(slug="shen-kuo-dream-pool-bi-sheng", type="factual_claim", span="L83–L83",
         statement="沈括（1031—1095年）在1088年《梦溪笔谈》中记载毕昇于1045年左右发明活字印刷术，用胶泥刻字烧制成陶字模，可重复使用。",
         statement_en="Shen Kuo (1031–1095) recorded in his 1088 Dream Pool Essays that Bi Sheng invented movable type around 1045, using clay characters fired into ceramic type that could be reused.",
         supported_by=["shen-kuo", "dream-pool-essays"]),

    dict(slug="huang-tingjian-lianpo-scroll", type="factual_claim", span="L90–L90",
         statement="黄庭坚（1045—1105年）是宋代书法家、画家与诗人，相信书法是自我表达的媒介；其1095年《廉颇蔺相如列传》卷轴近60英尺、约1200字，述战国赵国两名官员的竞争，被解读为北宋党争隐喻。",
         statement_en="Huang Tingjian (1045–1105) was a Song calligrapher, painter and poet who believed calligraphy was a medium of self-expression; his 1095 scroll Biographies of Lian Po and Lin Xiangru is nearly 60 feet long with about 1,200 characters, recounts the rivalry of two Warring States Zhao officials, and was read as an allegory of Northern Song factional strife.",
         supported_by=["huang-tingjian", "lianpo-linxiangru-liezhuan"]),

    dict(slug="heian-period-culture", type="factual_claim", span="L100–L100",
         statement="794年日本迁都平安京（今京都），平安时代大部分时期朝廷盛行纯粹的高雅审美文化，与日本其他地区大不相同。",
         statement_en="In 794 Japan moved its capital to Heian-kyo, present-day Kyoto; for most of the Heian period the court cultivated a refined aesthetic culture that set it sharply apart from the rest of Japan.",
         supported_by=["heian-period"]),

    dict(slug="koken-printed-sutras", type="factual_claim", span="L102–L102",
         statement="孝谦天皇于764年下令将雕版印刷的佛经微型卷轴置于木塔中，分发到全日本寺庙供奉，以感念平息叛乱。",
         statement_en="In 764 Empress Kōken ordered miniature scrolls of woodblock-printed Buddhist sutras to be placed in wooden towers and distributed to temples throughout Japan as offerings in gratitude for the suppression of a rebellion.",
         supported_by=["empress-koken"]),

    dict(slug="yoritomo-kamakura-shogunate", type="factual_claim", span="L106–L106",
         statement="源赖朝在长期部落战争获胜后于镰仓建立军事政府，开启持续到1868年明治维新的长期武家政权，被视为日本幕府时代的开始。",
         statement_en="After winning long tribal wars, Minamoto Yoritomo established a military government at Kamakura, beginning a long period of warrior rule that lasted until the Meiji Restoration of 1868 and is regarded as the start of Japan's shogunate era.",
         supported_by=["minamoto-yoritomo"]),

    dict(slug="sei-shonagon-pillow-book", type="factual_claim", span="L118–L118",
         statement="清少纳言是平安时代宫廷女官，其宫廷生活回忆录《枕草子》是平安女性文学的代表作之一。",
         statement_en="Sei Shonagon was a Heian-period court lady whose memoir of court life, The Pillow Book, is one of the representative works of Heian women's literature.",
         supported_by=["sei-shonagon"]),

    dict(slug="ono-michikaze-three-brushes", type="factual_claim", span="L120–L120",
         statement="小野道风（894—966年）是官员、诗人与书法家，为日本新书法风格的创始人，与藤原佐理、藤原行成并称日本书法史上的“三迹”。",
         statement_en="Ono Michikaze (894–966) was an official, poet and calligrapher who founded a new Japanese calligraphic style and, with Fujiwara Sukemasa and Fujiwara Yukinari, is counted among the \"Three Brushes\" of Japanese calligraphy.",
         supported_by=["ono-michikaze"]),

    dict(slug="gupta-classical-period", type="factual_claim", span="L124–L124",
         statement="笈多王朝（320—500年）时期印度艺术、哲学与文学繁荣，但关于该时期及之前的工艺记载极少。",
         statement_en="During the Gupta dynasty (320–500) Indian art, philosophy and literature flourished, yet very little is known about the crafts of this period or earlier.",
         supported_by=["gupta-dynasty"]),

    dict(slug="chandela-khajuraho-temples", type="factual_claim", span="L126–L126",
         statement="印度中部的昌德拉王朝以克久拉霍为首都，以建立80余座印度教与耆那教寺庙闻名，其特色是精心雕刻的情色雕塑。",
         statement_en="The Chandela dynasty of central India made Khajuraho its capital and is known for building more than 80 Hindu and Jain temples, characterized by intricately carved erotic sculpture.",
         supported_by=["chandela-dynasty"]),

    dict(slug="delhi-sultanate-fusion", type="factual_claim", span="L128–L128",
         statement="12至13世纪土耳其人与阿富汗人入侵印度北部，约1206年德里苏丹国成立，开创了印度与穆斯林文化融合的时期。",
         statement_en="Turks and Afghans invaded northern India in the 12th–13th centuries, and around 1206 the Delhi Sultanate was founded, opening a period of fusion between Indian and Muslim cultures.",
         supported_by=["delhi-sultanate"]),

    dict(slug="damascus-steel-india", type="factual_claim", span="L134–L134",
         statement="印度虽缺乏金银矿，但早在公元200年已能生产优质钢并远销欧洲、中国与阿拉伯世界，这种钢被称为大马士革钢，用于制作匕首与钢刃剑。",
         statement_en="Although India lacked gold and silver mines, by 200 CE it could produce high-quality steel traded widely to Europe, China and the Arab world; known as Damascus steel, it was used for daggers and steel-bladed swords.",
         supported_by=["damascus-steel"]),

    dict(slug="nok-culture-terracotta", type="factual_claim", span="L149–L149",
         statement="非洲西部的诺克文化（公元前1000—公元500年）以陶俑与早期铁器著称，其雕塑家被认为是撒哈拉以南地区的第一批陶俑生产者。",
         statement_en="The Nok culture of western Africa (1000 BCE–500 CE) is known for terracotta figures and early ironwork, and its sculptors are regarded as the first producers of terracotta figurines in sub-Saharan Africa.",
         supported_by=["nok-culture"]),

    dict(slug="igbo-ukwu-bronzes", type="factual_claim", span="L151–L154",
         statement="9世纪尼日利亚东南部伊博乌科渥的青铜铸造兴盛，出土黄铜、青铜与铁制工艺品，包括盆、碗、刀、剑及统治者坟墓的随葬品。",
         statement_en="In the 9th century bronze casting flourished at Igbo-Ukwu in southeastern Nigeria, where excavations found brass, bronze and iron objects including basins, bowls, knives, swords and grave goods of rulers.",
         supported_by=["igbo-ukwu", "igbo-ukwu-bronzes"]),

    dict(slug="igbo-lost-wax-casting", type="factual_claim", span="L151–L154",
         statement="伊博乌科渥9世纪出土的青铜器皿以脱蜡铸造工艺制作，与当地黄铜、青铜和铁制工艺品同出。",
         statement_en="The 9th-century bronze vessels excavated at Igbo-Ukwu were made by the lost-wax casting process and were found together with local brass, bronze and iron objects.",
         supported_by=["igbo-lost-wax-casting"]),

    dict(slug="bantu-iron-migration", type="factual_claim", span="L175–L175",
         statement="非洲南部的班图部落继承铁器时代技术，从大陆中部缓慢南迁，定居于今赞比亚、津巴布韦与南非；公元500年在夸祖鲁-纳塔尔引入铁器时代文化，1050年左右建立早期钢铁厂。",
         statement_en="Bantu peoples of southern Africa inherited Iron Age technology and migrated slowly south from the continent's center, settling in present-day Zambia, Zimbabwe and South Africa; they introduced Iron Age culture to KwaZulu-Natal around 500 CE and established early steel furnaces around 1050.",
         supported_by=["bantu"]),

    dict(slug="zapotec-monte-alban", type="factual_claim", span="L179–L179",
         statement="萨巴特克文化起源于瓦哈卡山谷，其中心阿尔班山是举行仪式的地区，公元前500至前200年为其最早繁荣期；萨巴特克文字是中美洲最早的文字系统之一，但阿尔班山石碑文字尚未破译。",
         statement_en="The Zapotec culture originated in the Oaxaca valley, its center Monte Albán was a ceremonial area, and its earliest flourishing was between 500 and 200 BCE; the Zapotec script is among Mesoamerica's earliest writing systems, though the glyphs on Monte Albán stelae remain undeciphered.",
         supported_by=["monte-alban", "zapotec-culture"]),

    dict(slug="zapotec-urn-ancestors", type="factual_claim", span="L179–L179",
         statement="萨巴特克陶工以制造动物与拟人形瓮棺闻名，一些学者认为高级官员与精英坟墓中的人形瓮棺描绘的是祖先而非神。",
         statement_en="Zapotec potters were known for animal-shaped and anthropomorphic burial urns; some scholars believe the human-shaped urns in tombs of high officials and elites depict ancestors rather than gods.",
         supported_by=["zapotec-urn"]),

    dict(slug="maya-civilization-script", type="factual_claim", span="L191–L191",
         statement="玛雅文明于公元前250年至公元900年达到鼎盛，拥有复杂历法与中美洲最先进的文字系统；玛雅文字由代表语言的符号组成，见于彩绘花瓶、插图书籍、石碑与壁画。",
         statement_en="Maya civilization reached its height between 250 and 900 CE and possessed a complex calendar and Mesoamerica's most advanced writing system; Maya script consists of signs representing the Maya language and appears on painted vases, illustrated books, stelae and murals.",
         supported_by=["maya-civilization", "maya-script"]),

    dict(slug="woodland-period", type="factual_claim", span="L203–L203",
         statement="北美“林地时期”指公元前1000年至公元1000年，期间出现农业定居点与广泛贸易网络，但工具生产发展缓慢；人们制作陶器，晚期才以弓箭替代长矛。",
         statement_en="The North American Woodland period spans 1000 BCE to 1000 CE; agricultural settlements and extensive trade networks appeared, but tool production developed slowly, with pottery and spears, the bow and arrow replacing the spear only in the later phase.",
         supported_by=["woodland-period"]),
]
