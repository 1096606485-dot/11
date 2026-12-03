# -*- coding: utf-8 -*-
"""第6章补充 claim：为既有 KU 补写可核查陈述，不新建知识元。"""

CHAPTER = dict(
    key="ch06",
    tag="wgd-ch06",
    doc_id="wang-shouzhi-world-graphic-design-ch06",
    source_file="02-sources/wang-shouzhi-world-graphic-design-ch06/original.md",
    citation="王受之：《世界平面设计史》，北京：中国青年出版社，出版年未载，第6章 现代平面设计的源起。",
)

CLAIMS = [
    dict(slug="novecento-italian-revival", type="historiographic_claim", span="L30–L30",
         statement="1932年前后意大利取消现代主义试验，转而推广称为“诺维茜托”的古典复古主义。",
         statement_en="Around 1932 Italy abandoned modernist experiments and promoted a classical revival called Novecento.",
         supported_by=["novecento"]),

    dict(slug="fallingwater-1937", type="factual_claim", span="L45–L45",
         statement="莱特1937年设计流水别墅，建在瀑布之上，以悬挑平台与自然环境融合，是其有机建筑思想的代表。",
         statement_en="Wright designed Fallingwater in 1937 over a waterfall, its cantilevered terraces merging with nature as an icon of organic architecture.",
         supported_by=["fallingwater"]),

    dict(slug="wright-prairie-martin-house", type="synthetic_claim", span="L61–L85",
         statement="莱特早期的“草原房屋”低矮、大平屋顶、连续窗列、以壁炉为中心，与草原地平线形成视觉和谐；马丁住宅是其草原风格住宅之一。",
         statement_en="Wright's early Prairie Houses were low with sweeping roofs, continuous windows and a central hearth in harmony with the prairie; the Darwin Martin House is one of them.",
         supported_by=["darwin-martin-house", "prairie-house"]),

    dict(slug="wright-adler-sullivan-1887", type="factual_claim", span="L83–L83",
         statement="莱特1887年进入芝加哥的阿德勒与苏利文建筑设计事务所，受到苏利文现代主义与功能主义思想的很大影响。",
         statement_en="Wright joined Adler & Sullivan in Chicago in 1887 and was strongly influenced by Sullivan's modernist and functionalist ideas.",
         supported_by=["adler-sullivan-firm", "dankmar-adler"]),

    dict(slug="wright-in-the-cause-of-architecture", type="factual_claim", span="L93–L93",
         statement="莱特1894年撰写《在建筑事业中》，提出有机建筑六原则，文章于1908年刊于《建筑记录》。",
         statement_en="Wright wrote In the Cause of Architecture in 1894, setting out six principles of organic architecture; it was published in Architectural Record in 1908.",
         supported_by=["in-the-cause-of-architecture"]),

    dict(slug="wright-liberty-magazine-1927", type="factual_claim", span="L123–L123",
         statement="莱特1927年为《自由》杂志设计封面图案，以简单几何与平面装饰体现其平面设计见解。",
         statement_en="In 1927 Wright designed a cover for Liberty magazine, using simple geometry and flat ornament to express his graphic ideas.",
         supported_by=["liberty-magazine-cover"]),

    dict(slug="house-beautiful-winslow-1896", type="factual_claim", span="L129–L129",
         statement="1896—1897年间莱特与威廉·温斯洛合作印刷出版《美丽的房子》，该书由莱特亲自设计，以简单的长方形结构与纵向排列母题形成干净利落的版面。",
         statement_en="In 1896–97 Wright collaborated with William Winslow to print The House Beautiful, designed by Wright with simple rectangular structures and vertical motifs for a clean layout.",
         supported_by=["the-house-beautiful", "william-winslow"]),

    dict(slug="macdonald-pond-summer-mosaic", type="factual_claim", span="L142–L148",
         statement="弗朗西斯·麦克唐纳为《池塘》设计封面稿，玛格丽特·麦克唐纳1950年设计镶嵌画《夏天》，二者延续格拉斯哥风格的几何与象征语汇。",
         statement_en="Frances Macdonald designed the cover for The Pond, and Margaret Macdonald made the Summer mosaic in 1950, both continuing Glasgow Style geometry and symbolism.",
         supported_by=["the-pond-cover", "summer-mosaic"]),

    dict(slug="mcnair-liverpool-academy-1901", type="factual_claim", span="L152–L156",
         statement="赫伯特·麦克奈尔（1868—1955）1901年为利物浦艺术学院第一次年度展览设计海报。",
         statement_en="J. Herbert McNair (1868–1955) designed the poster for the Liverpool Academy of Art's first annual exhibition in 1901.",
         supported_by=["liverpool-academy-of-art", "j-herbert-mcnair"]),

    dict(slug="mackintosh-hutchison-honeyman", type="factual_claim", span="L179–L183",
         statement="马金托什16岁加入约翰·哈奇森（1841—1908）的建筑事务所，毕业后进入霍尼曼与凯柏事务所，并获汤姆森旅行奖学金赴意大利考察。",
         statement_en="Mackintosh joined John Hutchison's (1841–1908) office at 16, later worked at Honeyman & Keppie and won the Thomson Travelling Scholarship to Italy.",
         supported_by=["john-hutchison", "honeyman-keppie"]),

    dict(slug="house-for-art-lover-glasgow-school", type="factual_claim", span="L191–L202",
         statement="马金托什设计“艺术爱好者之家”及其图册封面，并于1897—1899、1907—1909年分两期设计格拉斯哥艺术学院，采用简单立体几何形式并统一内外风格。",
         statement_en="Mackintosh designed the House for an Art Lover and its portfolio cover, and the Glasgow School of Art in two phases (1897–99, 1907–09) with simple geometric forms and unified interior and exterior.",
         supported_by=["house-for-an-art-lover", "glasgow-school-of-art-building"]),

    dict(slug="mackintosh-high-back-willow", type="factual_claim", span="L215–L215",
         statement="马金托什设计全黑的高背椅与杨柳茶室，后者的室内、家具与彩色玻璃镶嵌体现直线与黑白为主的统一风格。",
         statement_en="Mackintosh designed the all-black high-backed chair and the Willow Tearooms, whose interior, furniture and stained glass show a unified style of straight lines and black-and-white.",
         supported_by=["high-backed-chair", "willow-tearooms"]),

    dict(slug="glasgow-gallery-burrell", type="factual_claim", span="L219–L219",
         statement="1902年格拉斯哥艺术画廊与凯尔温格罗夫博物馆开幕；富商威廉·伯勒尔（1861—1958）广泛收藏艺术品，是当地设计试验的重要赞助人。",
         statement_en="Glasgow Art Gallery and Kelvingrove Museum opened in 1902; the wealthy collector William Burrell (1861–1958) supported local design experiments through his collections.",
         supported_by=["glasgow-art-gallery-kelvingrove", "william-burrell"]),

    dict(slug="talwin-morris-susan-book", type="factual_claim", span="L228–L235",
         statement="塔尔文·莫里斯（1865—1911）设计的《苏珊》封面仅用黑白线条，流畅而神秘，是格拉斯哥风格书籍装饰的代表。",
         statement_en="Talwin Morris (1865–1911) designed the cover of The Susan using only black-and-white lines, fluent and mysterious, a representative Glasgow Style book design.",
         supported_by=["the-susan-book", "talwin-morris"]),

    dict(slug="glasgow-boys-hornel", type="factual_claim", span="L235–L235",
         statement="“格拉斯哥男孩”是19世纪80—90年代活跃于格拉斯哥的画家团体，爱德华·霍奈（1864—1933）为其成员，创作格拉斯哥印象主义风格作品。",
         statement_en="The Glasgow Boys were a painters' group active in Glasgow in the 1880s–90s; Edward Hornel (1864–1933) was a member working in Glasgow Impressionist style.",
         supported_by=["glasgow-boys", "edward-hornel"]),

    dict(slug="edward-george-walton-glasgow", type="factual_claim", span="L235–L235",
         statement="爱德华·沃顿（1860—1922）是“格拉斯哥男孩”成员；乔治·沃尔顿（1867—1933）属格拉斯哥设计传统中的青年一代设计师。",
         statement_en="Edward Walton (1860–1922) was a Glasgow Boy; George Walton (1867–1933) belonged to the younger generation of the Glasgow design tradition.",
         supported_by=["edward-walton", "george-walton"]),

    dict(slug="guthrie-lavery-glasgow-boys", type="factual_claim", span="L235–L235",
         statement="詹姆斯·格斯里（1859—1930）与约翰·拉弗雷（1856—1941）都是“格拉斯哥男孩”画家团体的成员。",
         statement_en="James Guthrie (1859–1930) and John Lavery (1856–1941) were both members of the Glasgow Boys.",
         supported_by=["james-guthrie", "john-lavery"]),

    dict(slug="newbury-french-glasgow-style", type="factual_claim", span="L235–L239",
         statement="茜西·纽伯利（1864—1948）与安妮·弗朗西（1872—1965）是继承格拉斯哥四人组设计传统的女性设计师。",
         statement_en="Jessie Newbury (1864–1948) and Annie French (1872–1965) were women designers who carried on the Glasgow Four's design tradition.",
         supported_by=["jessie-newbury", "annie-french"]),

    dict(slug="vienna-secession-founding-1897", type="factual_claim", span="L247–L247",
         statement="1897年4月3日维也纳创造性艺术家协会开会时因传统与发展问题爆发冲突，一批青年艺术家退会，另组“分离派”。",
         statement_en="On 3 April 1897 a conflict over tradition and progress at the Viennese Creative Artists' Association led young artists to secede and form the Secession.",
         supported_by=["vienna-creative-artists-association"]),

    dict(slug="ver-sacrum-roller-boehm", type="factual_claim", span="L274–L287",
         statement="阿尔弗雷德·罗勒（1864—1935）设计《神圣的春天》1898年首期封面，阿道夫·波姆（1861—1927）以细线描绘森林与湖面倒影。",
         statement_en="Alfred Roller (1864–1935) designed the first 1898 cover of Ver Sacrum, while Adolf Boehm (1861–1927) drew forests and lake reflections in fine lines.",
         supported_by=["adolf-boehm", "alfred-roller"]),

    dict(slug="loos-ornament-crime-villa-karma", type="interpretive_claim", span="L289–L304",
         statement="路斯在《神圣的春天》撰文提出“装饰是罪恶”，认为无用装饰只增丑与增费；他1906年在瑞士设计的卡玛住宅是这一“无装饰”思想的集中体现。",
         statement_en="In Ver Sacrum Loos argued that “ornament is crime”, useless ornament only adding ugliness and cost; his 1906 Villa Karma in Switzerland embodies this unornamented approach.",
         supported_by=["ornament-is-crime", "villa-karma"]),

    dict(slug="wagner-modern-architecture-karlsplatz", type="factual_claim", span="L308–L319",
         statement="瓦格纳1895年出版《现代建筑》，主张建筑为现代生活服务、以交通体系为核心、功能第一；他1898年据此设计维也纳卡普拉茨车站。",
         statement_en="Wagner's Modern Architecture (1895) held that buildings should serve modern life, centred on transport systems with function first; he designed Vienna's Karlsplatz Station on this basis in 1898.",
         supported_by=["modern-architecture-1895", "karlsplatz-station"]),

    dict(slug="wagner-friedenspalast-steinhof", type="factual_claim", span="L319–L319",
         statement="瓦格纳1906年设计荷兰海牙的弗莱登宫与维也纳斯坦霍夫教堂，以简单几何形体与少量装饰体现功能与装饰的吻合。",
         statement_en="In 1906 Wagner designed the Friedenspalast in The Hague and the Steinhof Church in Vienna, using simple geometric masses and sparse ornament to unite function and decoration.",
         supported_by=["friedenspalast", "steinhof-church"]),

    dict(slug="warndorfer-vienna-workshops-1903", type="factual_claim", span="L332–L332",
         statement="奥地利工业家弗里茨·华恩多夫（1868—1939）1903年资助莫塞与霍夫曼成立“维也纳工作室”，为分离派提供试验场所与宣传阵地。",
         statement_en="Austrian industrialist Fritz Warndorfer (1868–1939) funded Moser and Hoffmann's Vienna Workshops in 1903, giving the Secession a laboratory and platform.",
         supported_by=["fritz-warndorfer"]),

    dict(slug="ernst-louis-darmstadt-colony", type="factual_claim", span="L397–L397",
         statement="1900年德国黑森大公爵恩斯特·路易斯（1868—1937）出资建立达姆施塔特艺术家村，聘请贝伦斯、奥布里希等七人各设计一幢建筑。",
         statement_en="In 1900 Grand Duke Ernst Louis of Hesse (1868–1937) funded the Darmstadt artists' colony, commissioning Behrens, Olbrich and five others each to design a house.",
         supported_by=["ernst-louis"]),

    dict(slug="loubier-berthold-akzidenz", type="historiographic_claim", span="L437–L439",
         statement="德国印刷史专家汉斯·卢贝认为贝伦斯《庆祝艺术与生活》大约是世界上第一本全部采用无饰线体印刷的书；贝托尔字体铸造厂1898—1906年开发了由十种无饰线体组成的“阿克兹登体”系列。",
         statement_en="Hans Loubier held that Behrens's Celebration of Life and Art was probably the first book printed entirely in sans-serif type; the Berthold Foundry developed its ten-face Akzidenz-Grotesk series in 1898–1906.",
         supported_by=["hans-loubier", "berthold-foundry"]),

    dict(slug="klingspor-behrens-manfred", type="factual_claim", span="L441–L453",
         statement="克林斯波字体铸造厂老板卡尔·克林斯波（1868—1950）支持贝伦斯设计新字体；贝伦斯1903年以“贝伦斯体”为福克斯《曼弗雷德》设计版面，以飞鹰为图案、编排松散。",
         statement_en="Karl Klingspor (1868–1950) backed Behrens's type designs; in 1903 Behrens set Georg Fuchs's Manfred in his Behrens Schrift, using an eagle motif and a loose layout.",
         supported_by=["karl-klingspor", "manfred-1903"]),

    dict(slug="dusseldorf-lauweriks-grid", type="factual_claim", span="L455–L457",
         statement="1903年贝伦斯任杜塞尔多夫艺术学院院长，推行几何形态比例分析的基础训练；1904年聘荷兰建筑师劳威里克斯（1864—1932）任教，引入方格网络与图形分割教学。",
         statement_en="In 1903 Behrens became director of the Düsseldorf Art Academy, emphasizing proportional analysis of geometric forms; in 1904 he appointed Dutch architect Lauweriks (1864–1932), who brought grid and figure-division teaching.",
         supported_by=["dusseldorf-art-academy", "mathieu-lauweriks"]),
]
