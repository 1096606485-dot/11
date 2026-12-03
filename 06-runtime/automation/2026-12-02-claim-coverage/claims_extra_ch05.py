# -*- coding: utf-8 -*-
"""第5章补充 claim：为既有 KU 补写可核查陈述，不新建知识元。"""

CHAPTER = dict(
    key="ch05",
    tag="wgd-ch05",
    doc_id="wang-shouzhi-world-graphic-design-ch05",
    source_file="02-sources/wang-shouzhi-world-graphic-design-ch05/original.md",
    citation="王受之：《世界平面设计史》，北京：中国青年出版社，出版年未载，第5章 “新艺术”运动的平面设计。",
)

CLAIMS = [
    dict(slug="musset-critique-victorian-interior", type="factual_claim", span="L28–L28",
         statement="法国作家阿尔弗雷德·德·缪塞（1810—1857）在1836年《一个世纪之子的忏悔》中批评维多利亚式室内是各种旧风格的堆砌，缺乏本时代的风格。",
         statement_en="Alfred de Musset (1810–1857) argued in La Confession d'un enfant du siècle (1836) that Victorian interiors piled up past styles and lacked a style of their own age.",
         supported_by=["alfred-de-musset"]),

    dict(slug="moronobu-mikaeri-bijin", type="factual_claim", span="L57–L61",
         statement="菱川师宣（1618—1694）被称为“浮世绘之祖”，其《回眸美人图》是美人画形成期的重要代表作。",
         statement_en="Hishikawa Moronobu (1618–1694), called the founder of ukiyo-e, produced Mikaeri Bijin, an important early bijin-ga.",
         supported_by=["hishikawa-moronobu", "mikaeri-bijin"]),

    dict(slug="saikaku-torii-early-ukiyoe", type="historiographic_claim", span="L57–L57",
         statement="井原西鹤1682年《好色一代男》中关于浮世绘的描述是现存最早出现“浮世绘”一词的文献；鸟居清信时代开始出现以红等两三色绘制的“红折绘”。",
         statement_en="Ihara Saikaku's 1682 Kōshoku Ichidai Otoko contains the earliest known use of the word ukiyo-e; in Torii Kiyonobu's era two- or three-colour benizuri-e appeared.",
         supported_by=["ihara-saikaku", "torii-kiyonobu"]),

    dict(slug="harunobu-shigemasa-nishiki-e", type="factual_claim", span="L65–L69",
         statement="铃木春信（1725—1770）等人在明和二年（1765）以多色印刷法创制“东锦绘”；安永年间北尾重政（1739—1820）的写实美人画大受欢迎。",
         statement_en="Suzuki Harunobu (1725–1770) and others created the multi-colour nishiki-e in Meiwa 2 (1765); Kitao Shigemasa's (1739–1820) realistic bijin-ga were popular in the An'ei era.",
         supported_by=["suzuki-harunobu", "kitao-shigemasa"]),

    dict(slug="shunsho-utamaro-actor-bijin", type="factual_claim", span="L69–L69",
         statement="胜川春章（1726—1793）把写实风格用于歌舞伎“役者绘”，其门生包括葛饰北斋；喜多川歌磨（1753—1806）以纤细笔触绘制大量人物头部为主的美人画。",
         statement_en="Katsukawa Shunshō (1726–1793) applied realism to kabuki actor prints and taught Hokusai; Kitagawa Utamaro (1753–1806) drew many head-focused bijin-ga with delicate strokes.",
         supported_by=["katsukawa-shunsho", "kitagawa-utamaro"]),

    dict(slug="toyokuni-eisen-print-censorship", type="factual_claim", span="L71–L73",
         statement="歌川丰国（1769—1825）在宽政二年（1790）改印制度下创作《役者舞台之姿绘》，其弟子形成最大画派“歌川派”；歌磨之后美人画转向色情画，溪斋英泉（1790—1848）为代表。",
         statement_en="Utagawa Toyokuni (1769–1825) produced the actor series under the 1790 censorship system and founded the large Utagawa school; after Utamaro, bijin-ga turned erotic, as represented by Keisai Eisen (1790–1848).",
         supported_by=["utagawa-toyokuni", "keisai-eisen"]),

    dict(slug="hiroshige-tokaido-meisho-e", type="factual_claim", span="L79–L79",
         statement="歌川广重（1797—1858）受葛饰北斋启发创作《东海道五十三次》《富士三十六景》，与北斋共同确立“名所绘”风景画风格。",
         statement_en="Utagawa Hiroshige (1797–1858), inspired by Hokusai, made Fifty-Three Stations of the Tōkaidō and Thirty-Six Views of Mount Fuji, establishing meisho-e landscape prints.",
         supported_by=["utagawa-hiroshige", "fifty-three-stations-of-the-tokaido"]),

    dict(slug="kuniyoshi-suikoden-warrior-prints", type="factual_claim", span="L81–L81",
         statement="歌川国芳（1798—1861）创作武者绘与《水浒传》系列，以夸张的武士姿态描绘人物，作品在全国风行。",
         statement_en="Utagawa Kuniyoshi (1798–1861) produced warrior prints and a Suikoden series with exaggerated samurai postures that became popular nationwide.",
         supported_by=["utagawa-kuniyoshi", "suikoden-series"]),

    dict(slug="manet-degas-ukiyoe-influence", type="interpretive_claim", span="L94–L94",
         statement="马奈与德加的作品受浮世绘影响或直接借鉴其构图，是印象派接受日本版画语汇的代表人物。",
         statement_en="Manet and Degas were influenced by, or directly borrowed from, ukiyo-e, exemplifying the Impressionist reception of Japanese print vocabulary.",
         supported_by=["edouard-manet", "edgar-degas"]),

    dict(slug="moreau-corot-ukiyoe-introduction", type="interpretive_claim", span="L94–L94",
         statement="莫罗与柯罗是布拉克蒙介绍浮世绘的对象，反映出当时法国画坛对日本版画的广泛兴趣。",
         statement_en="Moreau and Corot were among those to whom Bracquemond introduced ukiyo-e, reflecting broad French interest in Japanese prints.",
         supported_by=["gustave-moreau", "jean-baptiste-camille-corot"]),

    dict(slug="cheret-offenbach-fragonard", type="factual_claim", span="L143–L163",
         statement="谢雷特22岁时为奥芬巴赫轻歌剧《天国与地狱》（1858）设计海报；其自由流畅的笔触受洛可可画家华托与弗拉戈纳尔（1732—1806）影响。",
         statement_en="At 22 Chéret designed the poster for Offenbach's Orphée aux Enfers (1858); his fluent brushwork drew on Rococo painters Watteau and Fragonard (1732–1806).",
         supported_by=["jacques-offenbach", "jean-honore-fragonard"]),

    dict(slug="grasset-drioux-four-sons-aymon", type="factual_claim", span="L180–L180",
         statement="格拉谢特早期为德里奥克斯（1820—1898）《基督教的节日》作设计，1885年为中世纪故事集《阿芒四个儿子的历史》作装帧与插图。",
         statement_en="Grasset's early work included Drioux's (1820–1898) Les Fêtes Chrétiennes; in 1885 he designed and illustrated the medieval Les Quatre Fils Aymon.",
         supported_by=["claude-joseph-drioux", "les-quatre-fils-aymon"]),

    dict(slug="salis-belle-epoque-toulouse", type="synthetic_claim", span="L196–L210",
         statement="格拉谢特常在萨里斯经营的“黑猫”夜总会工作；图卢兹-罗特列克则沉醉于19世纪末巴黎“美好时代”的夜生活并从中取材创作海报。",
         statement_en="Grasset often worked at Salis's Le Chat Noir cabaret, while Toulouse-Lautrec drew his poster subjects from the “Belle Époque” nightlife of late 19th-century Paris.",
         supported_by=["rodolphe-salis", "la-belle-epoque"]),

    dict(slug="orazi-defeure-art-nouveau", type="factual_claim", span="L306–L306",
         statement="奥拉兹为“现代之家”艺术品商店设计海报，德·弗尔为巴黎年鉴设计封面，二人同属法国新艺术平面设计的代表人物。",
         statement_en="Orazi designed posters for La Maison Moderne and de Feure designed covers for Parisian annals; both were leading French Art Nouveau graphic designers.",
         supported_by=["emmanuel-orazi", "georges-de-feure"]),

    dict(slug="beardsley-malory-salome", type="factual_claim", span="L337–L364",
         statement="比亚兹莱1893年为马洛里《亚瑟王之死》设计插图，1894年为王尔德《莎乐美》设计版面和插图，后者因大胆表现性心理在英国被禁。",
         statement_en="Beardsley illustrated Malory's Le Morte d'Arthur in 1893 and designed the layout and illustrations for Wilde's Salomé in 1894, the latter banned in Britain for its sexual explicitness.",
         supported_by=["thomas-malory", "salome-illustrations"]),

    dict(slug="savoy-beardsley-eight-issues", type="factual_claim", span="L366–L366",
         statement="比亚兹莱1895年退出《黄书》后承担《萨沃》的编辑与设计，共出版八期，是其最杰出的代表作。",
         statement_en="After leaving The Yellow Book in 1895, Beardsley edited and designed The Savoy, which ran to eight issues and is considered his finest work.",
         supported_by=["the-savoy"]),

    dict(slug="ricketts-city-guilds-1882", type="factual_claim", span="L374–L374",
         statement="查尔斯·里基茨（1866—1931）1882年在伦敦市立行会艺术学校学习木刻印刷与木刻版画。",
         statement_en="Charles Ricketts (1866–1931) studied wood-engraving and woodblock printing at London's City and Guilds Art School in 1882.",
         supported_by=["city-and-guilds-art-school", "charles-ricketts"]),

    dict(slug="ricketts-sphinx-vale-press", type="factual_claim", span="L385–L387",
         statement="里基茨1894年为王尔德《斯芬克斯》作插图，1896年创办瓦尔出版公司，该公司实为设计事务所。",
         statement_en="Ricketts illustrated Wilde's The Sphinx in 1894 and founded the Vale Press, in effect a design studio, in 1896.",
         supported_by=["the-sphinx-1894", "vale-press"]),

    dict(slug="cupid-psyche-royal-academy", type="factual_claim", span="L389–L396",
         statement="瓦尔出版公司1897年出版《丘比特和普赛克的婚礼》，设计与插图均出自里基茨；他于1928年当选英国皇家学会成员。",
         statement_en="The Vale Press published The Marriage of Cupid and Psyche in 1897, designed and illustrated by Ricketts, who was elected to the Royal Academy in 1928.",
         supported_by=["marriage-cupid-psyche", "royal-academy"]),

    dict(slug="housman-don-quixote-beggarstaff", type="factual_claim", span="L398–L398",
         statement="劳伦斯·豪斯曼设计《快乐之家》扉页；伯格斯塔夫兄弟1896年以两层剪纸设计歌剧海报《堂吉诃德》。",
         statement_en="Laurence Housman designed the title page of The House of Joy; the Beggarstaff Brothers made the 1896 Don Quixote opera poster from two layers of cut paper.",
         supported_by=["laurence-housman", "don-quixote-poster"]),

    dict(slug="behrens-insel-bunte-vogel", type="factual_claim", span="L469–L469",
         statement="贝伦斯为《彩色鸟》与《岛》设计插图和版面，并为岛出版公司设计以浪中帆船为母题的企业标志。",
         statement_en="Behrens designed illustrations and layouts for Der Bunte Vogel and Die Insel, and a sailing-ship logo for the Insel publishing house.",
         supported_by=["der-bunte-vogel", "die-insel"]),

    dict(slug="velde-nietzsche-1908", type="factual_claim", span="L508–L508",
         statement="威尔德1908年为德国哲学家尼采（1844—1900）的讲演集设计封面和封底。",
         statement_en="In 1908 van de Velde designed the cover and back cover of a collection of lectures by Friedrich Nietzsche (1844–1900).",
         supported_by=["friedrich-nietzsche"]),

    dict(slug="bradley-inland-printer-1894", type="factual_claim", span="L556–L556",
         statement="1894年布莱德利为《内陆印刷》创作插图，被视为美国新艺术运动在平面设计与插图上的开端之一。",
         statement_en="In 1894 Bradley illustrated The Inland Printer, seen as one of the beginnings of American Art Nouveau graphic design and illustration.",
         supported_by=["the-inland-printer"]),

    dict(slug="bradley-wayside-press-1894", type="factual_claim", span="L571–L571",
         statement="布莱德利1894年在马萨诸塞州斯普林菲尔德开设维塞特出版社，1896年将其售予大学出版社。",
         statement_en="Bradley founded the Wayside Press in Springfield, Massachusetts, in 1894 and sold it to the University Press in 1896.",
         supported_by=["wayside-press"]),

    dict(slug="bradley-collier-art-editor", type="factual_claim", span="L575–L575",
         statement="1907年布莱德利担任《科里尔》杂志艺术编辑，通过该刊的设计传达自己的设计理念。",
         statement_en="In 1907 Bradley became art editor of Collier's, using the magazine's design to convey his design ideas.",
         supported_by=["the-collier"]),

    dict(slug="carqueville-lippincott-magazine", type="factual_claim", span="L587–L587",
         statement="威廉·卡奎维尔（1871—1946）创办《利平科特》杂志，其封面与插图模仿《哈珀杂志》，具有明显的新艺术特征。",
         statement_en="William Carqueville (1871–1946) founded Lippincott's Magazine, whose covers and illustrations imitated Harper's and showed clear Art Nouveau traits.",
         supported_by=["william-carqueville", "lippincott-magazine"]),

    dict(slug="parrish-thirty-years-design", type="interpretive_claim", span="L600–L600",
         statement="马克斯菲尔德·帕里什随插图大师派尔学画，在平面设计界工作三十年，设计大量书籍、插图与海报。",
         statement_en="Maxfield Parrish studied under illustrator Pyle and worked in graphic design for thirty years, producing many books, illustrations and posters.",
         supported_by=["maxfield-parrish"]),

    dict(slug="wiggin-smith-arabian-nights", type="factual_claim", span="L653–L654",
         statement="凯特·道格拉斯·维金与诺拉·A·史密斯合编《阿拉伯之夜》，由马克斯菲尔德·帕里什绘制插图。",
         statement_en="Kate Douglas Wiggin and Nora A. Smith co-edited The Arabian Nights, illustrated by Maxfield Parrish.",
         supported_by=["kate-douglas-wiggin", "nora-a-smith"]),
]
