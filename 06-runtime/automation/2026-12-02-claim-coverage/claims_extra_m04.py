# -*- coding: utf-8 -*-
"""第4章补充 claim：为马格林《世界设计史》既有 KU 补写可核查陈述，不新建知识元。"""

CHAPTER = dict(
    key="m04",
    tag="vol1-ch04",
    doc_id="2015-margolin-world-history-design-ch04",
    source_file="02-sources/2015-margolin-world-history-design-ch04/original.md",
    citation=("维克多·马格林：《世界设计史》第一卷，王树良等译，南京：江苏凤凰美术出版社，出版年未载，"
              "第4章，pp. 075–094；原文 Victor Margolin, *World History of Design*, vol. 1 "
              "(London: Bloomsbury Academic, 2015)."),
)

CLAIMS = [
    dict(slug="viking-longship-expansion", type="factual_claim", span="L15–L15",
         statement="公元800—1000年维京人袭击欧洲沿海；其长船带桅杆与方形帆、船首弯曲且船身饰复杂抽象雕刻，造船业是维京经济的中心。",
         statement_en="From 800 to 1000 CE Vikings raided European coasts; their longships carried masts and square sails, had strongly curved bows and hulls carved with complex abstract ornament, and shipbuilding was the center of the Viking economy.",
         supported_by=["viking-longship"]),

    dict(slug="feudal-manor-scriptorium", type="factual_claim", span="L17–L17",
         statement="西欧农业经济围绕封建领主的大型庄园组织，农民耕种土地并以部分收成换取庇护；修道院则设缮写室（scriptoria）作为制作与装饰手抄本的专门工坊。",
         statement_en="The Western European agrarian economy was organized around large manors held by feudal lords, with peasants cultivating land and giving part of the harvest in exchange for protection; monasteries maintained scriptoria as specialized workshops for making and decorating manuscripts.",
         supported_by=["feudal-manor", "scriptorium"]),

    dict(slug="benedictine-cistercian-labor", type="factual_claim", span="L19–L19",
         statement="本笃会强调体力劳动与冥想、礼拜诵读之间的兼容，而12世纪的西多会则以采用机械装置组合而声名远播。",
         statement_en="The Benedictine order emphasized the compatibility of manual labor with meditation and liturgical reading, while the 12th-century Cistercian order became renowned for adopting combinations of mechanical devices.",
         supported_by=["benedictine-order", "cistercian-order"]),

    dict(slug="mechanical-clock-mumford", type="interpretive_claim", span="L21–L21",
         statement="芒福德在《技术与文明》中指出13世纪晚期已有机械钟记录、现代时钟于1370年在巴黎制成，并认为可量化时间有利于体力劳动的商品化。",
         statement_en="In Technics and Civilization Mumford noted records of mechanical clocks in the late 13th century and the making of a modern clock in Paris in 1370, arguing that quantifiable time facilitated the commodification of labor.",
         supported_by=["mechanical-clock"]),

    dict(slug="stirrup-rider-stability", type="interpretive_claim", span="L27–L27",
         statement="马镫是悬挂在马鞍两侧的轻型框架或吊环，用于固定骑手脚部；小林恩·怀特认为它使骑手在投掷或挥剑时能稳定地倚靠马匹。",
         statement_en="The stirrup is a light frame or loop hung on both sides of the saddle to secure the rider's feet; Lynn White Jr. held that it let a rider brace firmly against the horse while throwing or swinging a sword.",
         supported_by=["stirrup"]),

    dict(slug="chain-mail-to-plate-armour", type="factual_claim", span="L29–L29",
         statement="锁子甲由小铁环连成网格曲面，13世纪晚期或14世纪早期被胸甲、腿甲与头盔组成的板甲取代；15世纪枪支成为主武器后板甲失去效力，此后多用于仪式。",
         statement_en="Chain mail, made of small iron rings linked into a mesh, was replaced in the late 13th or early 14th century by plate armor of chest, leg and helmet pieces; after firearms became the main weapon in the 15th century plate armor lost effectiveness and was mostly used for ceremony.",
         supported_by=["chain-mail", "plate-armour"]),

    dict(slug="keyser-bellifortis-standardization", type="factual_claim", span="L31–L31",
         statement="康拉德·凯泽的《战争防御工事》涵盖攻城锤、大炮、战车、火箭、战舰与刑具，并强调枪支生产的标准方法；1540年的一套系统按标准内径和慕黎斯王子手枪膛内子弹数量对枪支分类。",
         statement_en="Konrad Keyser's Bellifortis covered siege hammers, cannons, war chariots, rockets, warships and instruments of torture and stressed standardized gun production; a 1540 system classified guns by standard bore and by the number of bullets in Prince Maurice's pistol chamber.",
         supported_by=["konrad-keyser", "bellifortis"]),

    dict(slug="dagobert-folding-chair", type="factual_claim", span="L55–L55",
         statement="墨洛温王朝国王达戈贝特的铁质折叠椅可追溯至7世纪，受X形凳启发，椅背与扶手饰复杂纹饰、椅腿作动物造型，体现中世纪早期金属匠人的高超技艺。",
         statement_en="The iron folding chair of the Merovingian king Dagobert dates to the 7th century, was inspired by the X-stool, has complex ornament on its back and armrests and animal-shaped legs, and demonstrates the skill of early medieval metalworkers.",
         supported_by=["dagobert", "dagobert-folding-chair"]),

    dict(slug="oak-bedside-cabinet-mobile", type="factual_claim", span="L57–L63",
         statement="橡木床头柜是13世纪英国可移动家具的经典，可运输与储物，通常带锁，多数不加装饰而有些饰有圆形或复杂环形雕刻，为移动设计的款式无柜脚且盖面呈曲面防水。",
         statement_en="The oak bedside cabinet was a classic piece of 13th-century English movable furniture for transport and storage; usually lockable, mostly undecorated though some had circular or complex ring carving, and transport versions lacked feet and had curved tops for waterproofing.",
         supported_by=["oak-bedside-cabinet"]),

    dict(slug="trebuchet-counterweight", type="factual_claim", span="L70–L70",
         statement="抛石机类似弹射弹弓，以配重投掷重石摧毁城堡或城墙，概念可追溯至中国周朝，法国早在公元500年已使用；重型投石机是其在低轨道投掷高速弹丸的变种。",
         statement_en="The trebuchet, like a catapult sling, threw heavy stones with a counterweight to destroy castles or walls; its concept traces to China's Zhou dynasty and France used it as early as 500 CE, with the heavy trebuchet a variant firing high-speed projectiles on a low trajectory.",
         supported_by=["trebuchet"]),

    dict(slug="bacon-epistola-predictions", type="factual_claim", span="L82–L82",
         statement="英国方济会修士罗吉尔·培根在1250年《论艺术和自然界的秘密以及论魔法荒诞的信》中预言无桨船、汽车、飞行器与潜水器，并给出欧洲最早的火药配方。",
         statement_en="The English Franciscan Roger Bacon, in his 1250 Epistola de Secretis Operibus Artis et Naturae, predicted ships without oarsmen, automobiles, flying machines and diving devices, and gave Europe's earliest gunpowder formula.",
         supported_by=["roger-bacon", "epistola-de-secretis"]),

    dict(slug="villard-portfolio-curiosity", type="factual_claim", span="L98–L98",
         statement="13世纪艺术家维拉尔·德·奥内库尔的绘画集描绘建筑平面与立面、装饰、教会雕刻、家具和机械装置，也观察动物、鸟类、昆虫与人体，展现以素描探索万物的广泛好奇心。",
         statement_en="The 13th-century artist Villard de Honnecourt's portfolio depicts building plans and elevations, ornament, church sculpture, furniture and mechanical devices, and also observes animals, birds, insects and the human figure, showing a broad curiosity pursued through drawing.",
         supported_by=["villard-de-honnecourt", "villard-portfolio"]),

    dict(slug="eyeglasses-frame-invention", type="factual_claim", span="L84–L84",
         statement="1286年前后眼镜在意大利比萨已十分常见，其核心发明是包绕凸透镜或水晶石的金属镜架，由薄金属拱连接置于鼻梁；第一张佩戴眼镜的图像出现于1352年。",
         statement_en="Eyeglasses were already common in Pisa around 1286; their core invention was a metal frame enclosing convex lenses or crystal, joined by a thin metal arch over the nose bridge, and the first image of a person wearing glasses dates to 1352.",
         supported_by=["eyeglasses"]),

    dict(slug="gothic-cathedrals-chartres-rouen", type="factual_claim", span="L90–L90",
         statement="哥特式大教堂建筑黄金时代始于12世纪并持续150余年，代表性建筑包括巴黎圣母院、沙特尔大教堂与鲁昂大教堂。",
         statement_en="The golden age of Gothic cathedral building began in the 12th century and lasted more than 150 years, with representative buildings including Notre-Dame de Paris, Chartres Cathedral and Rouen Cathedral.",
         supported_by=["chartres", "rouen"]),

    dict(slug="book-of-kells-iona-kells", type="factual_claim", span="L110–L110",
         statement="《凯尔经》可能于8世纪在苏格兰爱奥那岛修道院编撰完成，并于一个世纪后传入爱尔兰凯尔斯的修道院。",
         statement_en="The Book of Kells was probably compiled in the 8th century at the monastery on Iona in Scotland and was brought a century later to the monastery at Kells in Ireland.",
         supported_by=["iona", "kells"]),

    dict(slug="lindisfarne-gospels-celtic-peak", type="factual_claim", span="L110–L110",
         statement="《林迪斯法恩福音书》与《凯尔经》《杜若经》同属凯尔特福音书，饰稿员在这些抄本中达到了艺术水平的顶峰。",
         statement_en="The Lindisfarne Gospels, together with the Book of Kells and the Book of Durrow, belongs to the Celtic gospels, in which illuminators reached the peak of their art.",
         supported_by=["lindisfarne-gospels"]),

    dict(slug="books-of-hours-private-prayer", type="factual_claim", span="L114–L114",
         statement="13世纪晚期起，《祈祷书》作为私人祷告书日益流行，包含每日每时诵读的经文、祷告词与圣徒日历，并促使修道院之外的书写编辑室出现。",
         statement_en="From the late 13th century Books of Hours became increasingly popular as private prayer books containing texts read daily and hourly, prayers and a saints' calendar, and their rise prompted writing and editing rooms outside monasteries.",
         supported_by=["books-of-hours"]),

    dict(slug="duc-de-berry-limbourg-hours", type="factual_claim", span="L119–L119",
         statement="15世纪早期法国贝里公爵开办书写室，招募来自荷兰的林堡兄弟，三人于1412—1416年间创作《贝里公爵的豪华时祷书》，但未及在去世前完成。",
         statement_en="In the early 15th century the French Duc de Berry established a writing room and recruited the Limbourg brothers from Holland, who between 1412 and 1416 created the Très Riches Heures du Duc de Berry but did not finish it before their deaths.",
         supported_by=["duc-de-berry", "limbourg-brothers"]),

    dict(slug="uncial-script-revival", type="factual_claim", span="L121–L121",
         statement="约3世纪安色尔字体开始复兴，它是一种随性绘制的大写字母，比罗马方正体与粗糙大写体更适合书写；半安色尔字体在基准线上下有升降笔触，卡洛林小草书体则是现今小写字母的鼻祖。",
         statement_en="Around the 3rd century the uncial script was revived as casually drawn capitals better suited to writing than Roman square and rustic capitals; half-uncial had ascending and descending strokes, and the Carolingian minuscule was the ancestor of modern lowercase letters.",
         supported_by=["uncial-script"]),

    dict(slug="abd-al-malik-arabic-coinage", type="factual_claim", span="L139–L139",
         statement="7世纪末哈里发阿卜杜勒·麦利克宣布阿拉伯语为伊斯兰教官方语言，并下令用书写统治者名字的阿拉伯文替换硬币上的统治者肖像。",
         statement_en="In the late 7th century the caliph Abd al-Malik declared Arabic the official language of Islam and decreed that the ruler's portrait on coins be replaced by the ruler's name written in Arabic.",
         supported_by=["abd-al-malik"]),

    dict(slug="ibn-al-bawwab-muhaqqaq", type="factual_claim", span="L149–L149",
         statement="伊本·巴瓦卜（10世纪—1022年）在10至11世纪挑战伊本·穆格莱的书写规则，发明了通常用于抄写《古兰经》的学者体（muhaqqaq）与雷哈尼体。",
         statement_en="Ibn al-Bawwab (10th century–1022) challenged Ibn Muqlah's writing rules in the 10th–11th centuries and invented the muhaqqaq script, usually used for copying the Quran, and the rayhan script.",
         supported_by=["ibn-al-bawwab", "muhaqqaq"]),

    dict(slug="yaqut-bint-al-ibari", type="factual_claim", span="L149–L149",
         statement="雅古特·穆斯泰阿绥米（13世纪早期—1298年）通过缩短书法笔笔尖写出更精细多变的线条，被称为书法家“苏丹”；他师从曾随伊本·巴瓦卜学习的女性书法家本特·艾巴瑞，后者据说抄写《古兰经》达数千卷。",
         statement_en="Yaqut al-Mustasimi (early 13th century–1298) shortened the calligraphy pen's tip to produce finer and more varied lines and was called the \"Sultan\" of calligraphers; he studied under Bint al-Ibari, a female calligrapher who had studied with Ibn al-Bawwab and is said to have copied thousands of Qurans.",
         supported_by=["yaqut-al-mustasimi", "bint-al-ibari"]),

    dict(slug="herat-school-khurasan", type="factual_claim", span="L151–L151",
         statement="14世纪晚期至16世纪早期，一所著名的书法与袖珍画学院在呼罗珊（今伊朗）的赫拉特建立。",
         statement_en="From the late 14th to the early 16th century a renowned school of calligraphy and miniature painting was established at Herat in Khurasan, in present-day Iran.",
         supported_by=["herakh-school", "khurasan"]),

    dict(slug="behzad-realism", type="factual_claim", span="L151–L151",
         statement="卡马尔·丁·博扎德（1450—1535年）是赫拉特学院最著名的艺术家，他在袖珍画中加入现实主义元素，并对后世袖珍画家产生重要影响。",
         statement_en="Kamal ud-Din Behzad (1450–1535) was the most famous artist of the Herat school; he introduced realistic elements into miniature painting and strongly influenced later miniaturists.",
         supported_by=["kamal-ud-din-behzad"]),

    dict(slug="abbasid-baghdad-ingenious-devices", type="factual_claim", span="L169–L179",
         statement="750—1258年的阿拔斯王朝以巴格达为中心，与中国进行大量贸易；850年巴格达哈里发委任巴努·穆萨兄弟编著《精巧装置之书》。",
         statement_en="The Abbasid dynasty of 750–1258, centered on Baghdad, traded extensively with China; in 850 the caliph in Baghdad commissioned the Banu Musa brothers to compile the Book of Ingenious Devices.",
         supported_by=["abbasid-dynasty", "baghdad"]),

    dict(slug="crusades-water-mills", type="factual_claim", span="L177–L177",
         statement="11世纪十字军东征时期，伊斯兰世界各个地区都已在使用水磨，用于研磨谷物、稻谷脱壳、洗衣、锯木、造纸纸浆及压碎矿石等。",
         statement_en="By the time of the Crusades in the 11th century, water mills were already in use throughout the Islamic world for grinding grain, hulling rice, washing clothes, sawing wood, pulping paper and crushing ore.",
         supported_by=["crusades"]),

    dict(slug="epigraphic-lustre-ware", type="factual_claim", span="L169–L169",
         statement="9世纪后，表面呈金属光泽并产生虹彩效果的“光瓷”十分流行；9至11世纪，以阿拉伯铭文为主要装饰的“铭文器”风格特征鲜明。",
         statement_en="After the 9th century lustreware, whose metallic glaze produced an iridescent effect, was widespread; in the 9th–11th centuries epigraphic ware decorated chiefly with Arabic inscriptions formed a distinct style.",
         supported_by=["epigraphic-ware", "lustreware"]),

    dict(slug="moorish-albarello", type="factual_claim", span="L173–L173",
         statement="塞尔柱王朝之后，摩尔人在西班牙统辖区出现摩尔陶器，其典型作品为药店用于盛药膏与草药的阿尔巴雷洛罐；西班牙摩尔陶工将其带到意大利。",
         statement_en="After the Seljuk period, Moorish pottery appeared in Moorish Spain, its typical product being the albarello, a drug jar for ointments and herbs that Spanish Moorish potters brought to Italy.",
         supported_by=["moorish-spain", "albarello"]),

    dict(slug="faenza-albarello-production", type="factual_claim", span="L173–L173",
         statement="从15世纪上半叶开始，阿尔巴雷洛罐逐渐在佛罗伦萨、法恩扎及其他地区生产，随后传播至巴勒莫；意大利样式装饰精致、图案色彩丰富。",
         statement_en="From the first half of the 15th century the albarello was produced in Florence, Faenza and elsewhere and then spread to Palermo; Italian-style examples were richly decorated with colorful patterns.",
         supported_by=["faenza"]),

    dict(slug="1388-anti-pollution-act", type="factual_claim", span="L80–L80",
         statement="1388年英国议会通过第一个国家性反污染法案，针对空气与水污染，禁止向河道或城市公共场所倾倒垃圾，要求将垃圾运至城外。",
         statement_en="In 1388 the English Parliament passed the first national anti-pollution act, addressing air and water pollution, banning the dumping of garbage into rivers or public places and requiring it to be taken outside the city.",
         supported_by=["1388-anti-pollution-act"]),
]
