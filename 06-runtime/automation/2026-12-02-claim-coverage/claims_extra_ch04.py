# -*- coding: utf-8 -*-
"""第4章补充 claim：为既有 KU 补写可核查陈述，不新建知识元。"""

CHAPTER = dict(
    key="ch04",
    tag="wgd-ch04",
    doc_id="wang-shouzhi-world-graphic-design-ch04",
    source_file="02-sources/wang-shouzhi-world-graphic-design-ch04/original.md",
    citation="王受之：《世界平面设计史》，北京：中国青年出版社，出版年未载，第4章 “工艺美术”运动的平面设计。",
)

CLAIMS = [
    dict(slug="honest-art-against-machine-aesthetic", type="factual_claim", span="L8–L10",
         statement="拉斯金与莫里斯、布朗、柏恩-琼斯、罗塞蒂、韦伯等拉斐尔前派成员主张“诚实的艺术”，提倡恢复中世纪手工艺传统，反对“机器美学”。",
         statement_en="Ruskin and Morris, with Brown, Burne-Jones, Rossetti and Webb of the Pre-Raphaelite Brotherhood, advocated “Honest Art” and a revival of medieval craft while opposing the “machine aesthetic”.",
         supported_by=["honest-art", "machine-aesthetic"]),

    dict(slug="chicago-school-sullivan-influence", type="factual_claim", span="L19–L19",
         statement="19世纪80年代后工艺美术运动影响美国芝加哥建筑学派，其主将路易斯·苏利文（1856—1924）与弗兰克·莱特均受其影响。",
         statement_en="After the 1880s the Arts and Crafts Movement influenced the Chicago School of Architecture, notably Louis Sullivan (1856–1924) and Frank Lloyd Wright.",
         supported_by=["chicago-school-of-architecture", "louis-sullivan"]),

    dict(slug="greene-brothers-california", type="factual_claim", span="L19–L19",
         statement="格林兄弟——查尔斯·萨姆纳·格林（1868—1957）与亨利·马瑟·格林（1870—1954）——是加利福尼亚受工艺美术运动影响的建筑师。",
         statement_en="The Greene brothers, Charles Sumner Greene (1868–1957) and Henry Mather Greene (1870–1954), were California architects influenced by the Arts and Crafts Movement.",
         supported_by=["charles-sumner-greene", "henry-mather-greene"]),

    dict(slug="marx-communist-manifesto-1848", type="factual_claim", span="L31–L31",
         statement="卡尔·马克思（1818—1883）于1848年发表《共产党宣言》，明确提出无产阶级只有自己解放自己。",
         statement_en="Karl Marx (1818–1883) published The Communist Manifesto in 1848, declaring that the proletariat could liberate itself only through its own action.",
         supported_by=["karl-marx", "the-communist-manifesto"]),

    dict(slug="dickens-industrial-childhood", type="factual_claim", span="L39–L39",
         statement="查尔斯·狄更斯（1812—1870）的小说描写大工业化中受摧残的儿童，他提出的解决办法是社会怜悯、良心解救与慈善事业的局部补救。",
         statement_en="Charles Dickens (1812–1870) portrayed children damaged by industrialism and proposed only social pity, conscience and piecemeal charity as remedies.",
         supported_by=["charles-dickens"]),

    dict(slug="great-exhibition-organizers-sydenham", type="factual_claim", span="L43–L47",
         statement="1851年伦敦世界博览会由阿尔伯特亲王主持，亨利·科尔、乔治·沃利斯、查尔斯·迪尔克具体筹办；水晶宫闭幕后完整迁至伦敦南部西德纳姆，1936年毁于大火。",
         statement_en="The 1851 London Great Exhibition was presided over by Prince Albert and organized by Henry Cole, George Wallis and Charles Dilke; the Crystal Palace was moved intact to Sydenham in south London after closing and burned down in 1936.",
         supported_by=["charles-dilke", "sydenham"]),

    dict(slug="morris-street-pre-raphaelite", type="factual_claim", span="L88–L90",
         statement="莫里斯牛津毕业后进入哥特复兴建筑师乔治·埃德蒙·斯特里特（1824—1881）的事务所；1848年罗塞蒂、米莱斯与威廉·霍尔曼·亨特（1827—1910）发起拉斐尔前派兄弟会。",
         statement_en="After Oxford, Morris worked in the office of Gothic Revival architect George Edmund Street (1824–1881); in 1848 Rossetti, Millais and William Holman Hunt (1827–1910) founded the Pre-Raphaelite Brotherhood.",
         supported_by=["george-edmund-street", "william-holman-hunt"]),

    dict(slug="morris-and-co-1864", type="factual_claim", span="L99–L99",
         statement="莫里斯1864年买下两位合伙人的股份，成立独资的莫里斯设计事务所，被视为世界上最早的由艺术家主导的设计事务所。",
         statement_en="In 1864 Morris bought out his two partners and founded the sole-owner Morris & Co., regarded as the world's earliest designer-led design firm.",
         supported_by=["morris-and-co-founded-1864"]),

    dict(slug="chiswick-whittingham-pickering", type="factual_claim", span="L167–L167",
         statement="奇斯维克出版社负责人查尔斯·惠廷汉姆（1795—1876）与出版家威廉·皮克林合作，采用卡斯隆字体与哥特式简洁版面出版善本诗集。",
         statement_en="Charles Whittingham (1795–1876) of the Chiswick Press collaborated with publisher William Pickering, using Caslon type and plain Gothic-style layouts to print fine editions of poetry.",
         supported_by=["chiswick-press", "charles-whittingham"]),

    dict(slug="hand-press-anti-industrial-printing", type="interpretive_claim", span="L178–L178",
         statement="工艺美术运动把工业化大批量印刷与“廉价”“恶劣”相联系，主张以小批量手工印刷和精心设计维持书籍水准，凯尔姆斯科特等出版社即依赖手工活字印刷。",
         statement_en="The Arts and Crafts Movement equated industrial mass printing with cheapness and poor quality, advocating small-run hand-press printing and careful design; the Kelmscott Press and other private presses relied on hand-set type.",
         supported_by=["hand-press-printing"]),

    dict(slug="kelmscott-press-hammersmith-1890", type="factual_claim", span="L246–L246",
         statement="1890年莫里斯在伦敦哈默史密斯的凯尔姆斯科特古堡附近租屋设印刷厂，并据古堡名称成立凯尔姆斯科特出版社。",
         statement_en="In 1890 Morris rented a house near Kelmscott House in Hammersmith, London, as a press and named the new Kelmscott Press after the house.",
         supported_by=["kelmscott-press-founded-1890", "hammersmith"]),

    dict(slug="golden-legend-golden-type", type="factual_claim", span="L246–L246",
         statement="莫里斯以沃拉金（约1230—1298）约1275年编纂的《金色传说》首印其“金体”，并把出版社设在哈默史密斯的凯尔姆斯科特古堡旁，出版社因此得名。",
         statement_en="Morris first used his Golden type to print Jacobus de Varagine's (c. 1230–1298) Golden Legend, compiled around 1275, and named the press after Kelmscott House in Hammersmith.",
         supported_by=["jacobus-de-varagine", "kelmscott-house"]),

    dict(slug="chaucer-works-kelmscott-1896", type="factual_claim", span="L279–L279",
         statement="凯尔姆斯科特出版社1896年出版乔叟（1343—1400）《杰弗雷·乔叟作品集》，含伯恩-琼斯87张木刻插图，装订完成后送病中的莫里斯与伯恩-琼斯审阅。",
         statement_en="The Kelmscott Press published Chaucer's (1343–1400) Works in 1896 with 87 woodcuts by Burne-Jones; bound copies were sent to the ailing Morris and Burne-Jones for approval.",
         supported_by=["geoffrey-chaucer", "bookbinding"]),

    dict(slug="collins-eric-jessie-king", type="factual_claim", span="L295–L310",
         statement="杰茜·金为20世纪初柯林斯公司出版的《埃里克》设计封面和封底，并于1904年为《吉妮薇尔的辩护》绘制插图。",
         statement_en="Jessie King designed the cover and back cover of Eric published by Collins in the early 20th century, and in 1904 illustrated The Defence of Guenevere.",
         supported_by=["collins-publishers", "jessie-king"]),

    dict(slug="roycroft-warner-stevenson", type="factual_claim", span="L338–L344",
         statement="罗克洛夫特公司1900年出版英国诗人塞缪尔·华纳（1872—1947）的《莉莉·伊斯》与苏格兰作家史蒂文森（1850—1894）的《论沃尔特·惠特曼》，后者扉页设计明显受莫里斯影响。",
         statement_en="The Roycrofters published Samuel Warner's (1872–1947) Lily Ess and Robert Louis Stevenson's (1850–1894) Essay on Walt Whitman in 1900; the latter's title page clearly echoes Morris.",
         supported_by=["samuel-warner", "robert-louis-stevenson"]),

    dict(slug="hornby-ashendene-1895", type="factual_claim", span="L366–L366",
         statement="约翰·霍恩比（1867—1946）1895年在伦敦成立阿辛顿出版公司，其版面、字体与插图具有浓厚的哥特风格。",
         statement_en="C. H. St. John Hornby (1867–1946) founded the Ashendene Press in London in 1895, with strongly Gothic layouts, type and illustrations.",
         supported_by=["john-hornby"]),

    dict(slug="camille-pissarro-influence", type="factual_claim", span="L370–L370",
         statement="法国印象派画家卡米耶·毕沙罗（1830—1903）是卢西安·毕沙罗之父，其印象派风格间接影响了卢西安木刻印刷作品中的色彩与表现。",
         statement_en="The French Impressionist Camille Pissarro (1830–1903) was Lucien Pissarro's father, and his Impressionist style indirectly shaped the colour and expression of Lucien's woodcut printing.",
         supported_by=["camille-pissarro"]),

    dict(slug="pissarro-eragny-brook", type="factual_claim", span="L407–L407",
         statement="卢西安·毕沙罗（1863—1944）以其出生地伊拉格尼命名在英国创办的出版公司，并创造融合中世纪与新艺术风格的“布鲁克体”。",
         statement_en="Lucien Pissarro (1863–1944) named his English press Eragny after his birthplace and created the Brook type, blending medieval and Art Nouveau traits.",
         supported_by=["lucien-pissarro", "eragny"]),

    dict(slug="koch-neuland-offenbach", type="factual_claim", span="L413–L413",
         statement="鲁道夫·科赫（1876—1934）曾在德国奥芬巴赫的艺术学校任教，后与克林斯波字体铸造厂合作，于1922—1923年创制全部大写的“纽兰体”。",
         statement_en="Rudolf Koch (1876–1934) taught at the art school in Offenbach, Germany, and later created the all-capital Neuland type for the Klingspor Foundry in 1922–23.",
         supported_by=["offenbach"]),

    dict(slug="gamble-house-pasadena", type="factual_claim", span="L419–L419",
         statement="格林兄弟1904年在加州帕萨迪纳为根堡家族设计根堡住宅及其内部家具。",
         statement_en="In 1904 the Greene brothers designed the Gamble House and its furniture in Pasadena, California.",
         supported_by=["pasadena"]),

    dict(slug="clark-american-arts-crafts", type="historiographic_claim", span="L421–L421",
         statement="普林斯顿大学教授罗伯特·克拉克（1937—2011）在《美国的工艺美术运动》中提出，1878年美国已有运动苗头，1893年哥伦比亚世界博览会为重要转折。",
         statement_en="Robert Judson Clark (1937–2011) of Princeton argued in The Arts and Crafts Movement in America that the movement appeared in America as early as 1878 and turned at the 1893 World's Columbian Exposition.",
         supported_by=["robert-judson-clark"]),

    dict(slug="boston-morris-society-american", type="factual_claim", span="L423–L423",
         statement="1897年波士顿成立波士顿工艺美术协会并举办第一届美国工艺美术展览，1903年芝加哥成立威廉·莫里斯协会研究英国工艺美术设计。",
         statement_en="The Boston Society of Arts and Crafts was founded in 1897 and held the first American Arts and Crafts exhibition; the William Morris Society was founded in Chicago in 1903 to study British Arts and Crafts design.",
         supported_by=["boston-society-of-arts-and-crafts", "william-morris-society"]),

    dict(slug="goudy-kennerley-old-style", type="factual_claim", span="L457–L465",
         statement="高迪1911年设计“肯尼利体”，1915年结合正宗罗马体与法国文艺复兴字体特点创制“高迪旧体”，两者都坚持简单、明确、严肃、整洁的原则。",
         statement_en="Goudy designed Kennerley in 1911 and, in 1915, Goudy Old Style by combining true Roman and French Renaissance letterforms, both adhering to principles of simplicity, clarity, seriousness and neatness.",
         supported_by=["goudy-old-style", "kennerley"]),

    dict(slug="copperplate-village-foundry", type="factual_claim", span="L465–L467",
         statement="高迪1901年设计“铜版哥特体”，1923年在纽约州哈德逊河畔的老磨坊开设乡村字体铸造厂，完成其大部分字体设计。",
         statement_en="Goudy designed Copperplate Gothic in 1901 and in 1923 opened the Village Letter Foundry in an old mill on the Hudson River, New York, where he completed most of his types.",
         supported_by=["copperplate-gothic", "village-letter-foundry"]),

    dict(slug="holme-school-dwiggins-knopf", type="factual_claim", span="L496–L498",
         statement="高迪在芝加哥弗兰克·霍姆插图学校教授设计，德威金斯在此随他学习；1923年出版家阿尔弗雷德·克诺夫（1892—1984）邀请德威金斯为其公司设计书籍。",
         statement_en="Goudy taught at Chicago's Frank Holme School of Illustration, where Dwiggins studied under him; in 1923 publisher Alfred Knopf (1892–1984) commissioned Dwiggins to design books for his firm.",
         supported_by=["frank-holme-school-of-illustration", "alfred-knopf"]),

    dict(slug="dwiggins-layout-in-advertising", type="factual_claim", span="L526–L526",
         statement="德威金斯1928年撰写并设计《广告的编排》，该书长期作为平面广告设计领域的重要参考书。",
         statement_en="Dwiggins wrote and designed Layout in Advertising in 1928; it long remained an important reference in graphic advertising design.",
         supported_by=["layout-in-advertising"]),

    dict(slug="dwiggins-random-house-time-machine", type="factual_claim", span="L532–L532",
         statement="1931年纽约兰登出版公司出版威尔斯《时间机器》，德威金斯为该版设计的扉页成为其最杰出的代表作之一。",
         statement_en="In 1931 Random House in New York published Wells's The Time Machine; the title page Dwiggins designed for it became one of his finest works.",
         supported_by=["random-house", "the-time-machine"]),

    dict(slug="rogers-purdue-university", type="factual_claim", span="L536–L536",
         statement="布鲁斯·罗杰斯出生于印第安纳州拉法耶特，毕业于该市的普渡大学，随后立即从事书籍与字体设计工作。",
         statement_en="Bruce Rogers was born in Lafayette, Indiana, graduated from Purdue University there, and immediately took up book and type design.",
         supported_by=["purdue-university"]),
]
