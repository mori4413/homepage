#!/usr/bin/env python3
"""Generate the English root homepage from index.html."""

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "index.html"
TARGET = ROOT / "en" / "index.html"


replacements = {
    '岡山理科大学 理学部 基礎理学科 高圧科学研究室（森嘉久）。超高圧SPS装置の開発と機能性材料合成、放射光実験、熱電材料の研究。':
        "High-Pressure Science Laboratory at Okayama University of Science. Development of ultra-high-pressure SPS equipment, synthesis of functional materials, synchrotron experiments and thermoelectric materials research.",
    "高圧科学研究室 | 岡山理科大学 基礎理学科":
        "High-Pressure Science Laboratory | Okayama University of Science",
    "本文へスキップ": "Skip to main content",
    "高圧科学研究室 トップへ": "High-Pressure Science Laboratory, back to top",
    "高圧科学研究室": "High-Pressure Science Laboratory",
    "岡山理科大学 · 森 嘉久": "Okayama University of Science · Yoshihisa Mori",
    "メニュー": "Menu",
    "SEED教材": "SEED Learning Materials",
    "超高圧SPS": "Ultra-High-Pressure SPS",
    "高圧熱物性": "Thermal Properties under Pressure",
    "研究": "Research",
    "方針": "Approach",
    "AIとの協働": "AI Collaboration",
    "配属希望": "Join Us",
    "成果": "Works",
    "連絡先": "Contact",
    'aria-label="ヒーロー"': 'aria-label="Introduction"',
    "岡山理科大学 理学部 基礎理学科 · 森 嘉久":
        "Faculty of Science, Okayama University of Science · Yoshihisa Mori",
    "企業・研究機関の方へ ↗": "For Companies & Research Institutions ↗",
    "学生・配属希望の方へ": "For Students & Prospective Members",
    "高温と高圧を重ねて、<br />材料探索の軸をひらく。":
        "Combining high temperature and high pressure to open new axes for materials discovery.",
    "高圧を、誰でも体験できる教材へ。":
        "Making high pressure accessible through hands-on learning materials.",
    "教材開発を通じて、高圧科学のしくみを学生や小中高生に身近に伝えます。":
        "Through educational materials, we help students from elementary school to university understand the principles of high-pressure science.",
    'alt="高圧学習用セルSEED"': 'alt="SEED high-pressure learning cell"',
    "高圧学習用セル「SEED」。": 'The "SEED" high-pressure learning cell.',
    "製品情報を見る ↗": "View product information ↗",
    "理科実験の教材開発として制作した教育用の高圧体験教材です。":
        "An educational high-pressure experience developed for science experiments.",
    "小学生でも簡単な操作で<strong>1万気圧以上</strong>の高圧を体験でき、室温付近で水の結晶成長・融解や高圧氷の観察に取り組めます。":
        "Elementary school students can generate pressures above 10,000 atmospheres with simple operation and observe crystal growth and melting of water and high-pressure ice near room temperature.",
    "ガイドスリーブとガスケットをセットし、加圧部を回すだけの簡単な操作":
        "Simple operation: assemble the guide sleeve and gasket, then turn the pressure section",
    "オープンキャンパス、授業、研究室説明会での体験学習に活用":
        "Used for hands-on learning at open campuses, classes and laboratory orientations",
    "USB接続でPC画面上から結晶の変化を観察":
        "Observe crystal changes on a PC screen through a USB connection",
    "操作はとっても簡単。": "Operation is very simple.",
    "特許取得済み — 「移動式の簡易高圧環境観察装置」":
        "Patented — “Portable apparatus for observation under a simple high-pressure environment”",
    "特許第4474604号": "Patent No. 4474604",
    "特開2011-043445": "Japanese Patent Publication No. 2011-043445",
    'alt="水の相図"': 'alt="Phase diagram of water"',
    "高圧下では、室温付近でも氷の結晶相が現れます。":
        "At high pressure, crystalline phases of ice can appear even near room temperature.",
    'alt="加圧により水から氷へ変化する様子"':
        'alt="Water changing into ice under pressure"',
    "圧力で水と氷の状態を制御できます。":
        "Pressure enables control of the states of water and ice.",
    "SPSの「低温・短時間」と、HTHPの「GPa級圧力」を両立させる装置開発と材料合成が、いまの研究室の中心テーマです。":
        "Our central research theme is equipment development and materials synthesis that combine the low-temperature, short-time conditions of SPS with the GPa-class pressures of HTHP.",
    'alt="クランプ型UHP-SPSの材料探索概念図"':
        'alt="Concept diagram of materials discovery with clamp-type UHP-SPS"',
    "圧力・温度・時間を組み合わせ、":
        "Combining pressure, temperature and time to ",
    "クランプ型UHP-SPSで材料探索空間を広げます。":
        "expand the materials discovery space with clamp-type UHP-SPS.",
    'alt="クランプ型超高圧セル"': 'alt="Clamp-type ultra-high-pressure cell"',
    "クランプ型超高圧セルは既存のSPS装置に設置することが可能で、":
        "The clamp-type ultra-high-pressure cell can be installed on existing SPS equipment, ",
    "SPS装置の可能性を広げます。":
        "expanding the capabilities of SPS systems.",
    "既存のSPS装置に後付けできる<strong>クランプ式超高圧SPS（UHP-SPS）</strong>を開発しています。高圧セルをユニット化し、1日あたり複数回の高圧SPS合成を可能にすることで、これまで特殊技術だった高圧材料探索を、日常の実験手段へ近づけます。":
        "We are developing a <strong>clamp-type ultra-high-pressure SPS (UHP-SPS)</strong> module that can be added to existing SPS equipment. By standardizing high-pressure cells and enabling multiple high-pressure SPS runs per day, we aim to make high-pressure materials discovery an everyday experimental technique.",
    "応用として、推定圧力 2&nbsp;GPa 級・比較的低温・短時間の条件で、高ダイヤモンド含有 Cu":
        "As an application, we are developing challenging materials synthesis, such as copper composites with a high diamond content, under estimated pressures around 2&nbsp;GPa,",
    "複合材料などの挑戦的材料合成に取り組んでいます。":
        "with relatively low temperatures and short processing times.",
    "高圧下での熱物性測定": "Thermal Property Measurements under High Pressure",
    "高温高圧環境において、物質はどのように熱や電気を伝えるのか。":
        "How do materials conduct heat and electricity in high-temperature, high-pressure environments?",
    "独自の測定技術を開発し、機能性材料から地球・惑星内部の":
        "We develop original measurement techniques to investigate properties ranging from functional materials to ",
    "物質まで、その性質を探ります。":
        "materials inside Earth and other planets.",
    'alt="6軸マルチアンビル装置を用いた高圧物性測定実験"':
        'alt="High-pressure property measurement using a six-axis multi-anvil press"',
    "6軸マルチアンビル装置を用いた高温高圧下での物性測定実験":
        "Property measurements under high temperature and pressure using a six-axis multi-anvil press",
    "6軸マルチアンビル装置を用いて、":
        "We use a six-axis multi-anvil press to investigate ",
    "高温高圧下における物質の熱輸送特性や":
        "thermal and ",
    "電気輸送特性を調べています。":
        "electrical transport properties under high temperature and pressure.",
    "独自に開発した周期加熱システムにより、":
        "With our original periodic heating system, ",
    "同一試料・同一圧力環境下で":
        "multiple properties can be measured on the same specimen ",
    "複数の物性を測定することができます。":
        "under the same pressure conditions.",
    "周期加熱法による熱拡散率・熱伝導率の評価":
        "Thermal diffusivity and conductivity by the periodic heating method",
    "ゼーベック係数・電気伝導率の測定":
        "Seebeck coefficient and electrical conductivity measurements",
    "熱電材料の高圧下での性能評価":
        "Performance evaluation of thermoelectric materials under pressure",
    "地球・惑星内部を構成する物質の熱輸送特性":
        "Thermal transport properties of Earth and planetary interior materials",
    "計測制御・データ解析プログラムの開発":
        "Development of measurement control and data analysis programs",
    'alt="高圧熱電測定システム"': 'alt="High-pressure thermoelectric measurement system"',
    "周期加熱法を利用した高圧熱電測定システム":
        "High-pressure thermoelectric measurement system using the periodic heating method",
    'alt="高圧下における熱拡散率の測定"':
        'alt="Thermal diffusivity measurement under high pressure"',
    "自作の計測制御プログラムによる物性測定":
        "Property measurement using an in-house control and analysis program",
    "▶ 動画を見る": "▶ Watch the video",
    "研究テーマ": "Research Themes",
    "高圧力の技術を軸に、装置開発から機能性材料、物性測定、放射光実験まで幅広く探究しています。":
        "Using high-pressure technology as a foundation, we investigate a broad range of topics from equipment development to functional materials, property measurements and synchrotron experiments.",
    "超高圧SPS装置の開発と材料合成":
        "Development of ultra-high-pressure SPS equipment and materials synthesis",
    "クランプ式UHP-SPSを軸に、熱マネジメント材料や新規機能性材料の探索空間を圧力軸まで広げます。":
        "We use clamp-type UHP-SPS to extend the discovery space for thermal management and new functional materials along the pressure axis.",
    "シリサイド系熱電素子の高圧合成":
        "High-pressure synthesis of silicide thermoelectric materials",
    "Mg<sub>2</sub>Si をはじめとする環境調和型熱電材料を、高圧・高温下で合成し、性能評価とプロセス設計を進めます。":
        "We synthesize environmentally friendly thermoelectric materials such as Mg<sub>2</sub>Si under high pressure and temperature and evaluate their performance and processing.",
    "高圧下での熱電性能測定":
        "Thermoelectric property measurements under pressure",
    "6軸マルチアンビル装置に2枚のディスクヒーターと4組の熱電対を組み合わせ、周期加熱で生じる温度波の位相差から熱拡散率・熱伝導率を評価します。ゼーベック係数・電気伝導率も、同じ試料・圧力条件で測定できるシステムです。":
        "A six-axis multi-anvil press is equipped with two disk heaters and four thermocouple pairs. Phase differences in temperature waves from periodic heating yield thermal diffusivity and conductivity. The same specimen and pressure conditions can also be used to measure the Seebeck coefficient and electrical conductivity.",
    "Al添加Mg<sub>2</sub>Siを1.0 GPa、実効温度337–562 Kで測定し、温度上昇に伴う熱伝導率の低下を確認しました。結果は分子動力学シミュレーションともよく一致し、手法の妥当性を示しています。":
        "Al-doped Mg<sub>2</sub>Si was measured at 1.0 GPa over an effective temperature range of 337–562 K, confirming decreasing thermal conductivity as temperature increased. The results agree well with molecular dynamics simulations and validate the measurement method.",
    "放射光を利用した高圧構造実験":
        "High-pressure structural experiments using synchrotron radiation",
    "SPring-8 などの放射光施設を用い、微小領域の結晶構造や反応過程をその場観察します。":
        "We use facilities such as SPring-8 to observe crystal structures and reaction processes in microscopic regions in situ.",
    "種子や卵の圧力耐性研究": "Pressure tolerance studies of seeds and eggs",
    "生物試料に圧力を加え、生存・発芽・耐性の境界を探るソフトマテリアル研究です。":
        "This soft-matter research explores the limits of survival, germination and pressure tolerance in biological specimens.",
    "測定系の通信制御プログラム開発":
        "Communication and control program development for measurement systems",
    "装置・治具の設計製作から、計測制御・データ解析まで、手を動かして実験環境をつくります。":
        "We build experimental environments ourselves, from apparatus and jig design to measurement control and data analysis.",
    "考える研究を、自分の手で。": "Think about research. Build it with your own hands.",
    "ダイヤモンドアンビルセルやマルチアンビル、SPS、放射光・計算機を組み合わせ、基礎から応用まで一気通貫で取り組みます。":
        "We combine diamond-anvil cells, multi-anvil presses, SPS, synchrotron radiation and computation to address topics from fundamentals to applications.",
    "調べたい物質を高圧力下に置き、構造と物性の変化を読み取ります。観察領域が極めて小さい実験では、放射光などの強力なプローブと、自作の測定系が鍵になります。":
        "We place materials under high pressure and study changes in structure and properties. For experiments in extremely small regions, powerful probes such as synchrotron radiation and custom measurement systems are essential.",
    "近年は、既存SPSに高圧モジュールを載せる超高圧SPSを軸に、材料探索の「圧力」パラメータを誰でも使える手段へ近づけることを目指しています。":
        "Recent work focuses on UHP-SPS modules installed on existing SPS systems, with the goal of making pressure a broadly accessible parameter for materials discovery.",
    'alt="現象の観察、測定、数値化、可視化、材料設計をつなぐ理学の探究サイクル"':
        'alt="Research cycle connecting observation, measurement, quantification, visualization and materials design"',
    "現象を観察し、データから世界を読み解いて未来につなげる":
        "Observe phenomena, understand the world through data, and connect discoveries to the future",
    "熱電素子": "Thermoelectric devices",
    "半導体": "Semiconductors",
    "放射光": "Synchrotron radiation",
    "装置開発": "Equipment development",
    "AIと共に考え、自分の手で確かめる。":
        "Think with AI. Verify it with your own hands.",
    "AIとのディスカッションを通じて思考を深め、":
        "We deepen our thinking through discussion with AI ",
    "新しいアイデアを実際のものづくりや実験につなげます。":
        "and translate new ideas into fabrication and experiments.",
    "AIに答えを出してもらうのではなく、":
        "Rather than asking AI to provide the answer, ",
    "AIと一緒に答えを見つけていく。":
        "we find the answer together with AI.",
    "作業時間を減らし、思考する時間を増やす。":
        "Spend less time on routine work and more time thinking.",
    "AIとの協働作業（2026年度版） ↗":
        "Collaborative work with AI (2026) ↗",
    'alt="PCを囲んで議論する研究室の学生たち"':
        'alt="Laboratory students discussing around a computer"',
    "研究室でのディスカッション風景": "Discussion in the laboratory",
    "こんな人を待っています": "We Welcome Students Who...",
    "研究テーマは本人の希望を起点に決めます。学会発表にも積極的に挑戦できます。":
        "Research themes begin with each student's interests, and students are encouraged to present at academic conferences.",
    "超高圧SPSや装置開発で、新しい材料プロセスをつくりたい":
        "Want to create new materials processes through ultra-high-pressure SPS or equipment development",
    "放射光施設で、世界で初めてのデータを取りたい":
        "Want to collect new data at synchrotron facilities",
    "他大学・研究所との共同研究で視野を広げたい":
        "Want to broaden your perspective through collaboration with universities and research institutes",
    "AIとのディスカッションを楽しみ、自分のアイデアを実際のものづくりや実験につなげてみたい":
        "Enjoy discussing ideas with AI and turning them into real fabrication or experiments",
    "研究データを解析・分析するプログラムを開発したい":
        "Want to develop programs that analyze and process research data",
    "機器制御やネットワーク構築に興味がある":
        "Are interested in instrument control or network systems",
    "工作機器で、研究用ツールを設計・製作してみたい":
        "Want to design and build research tools using fabrication equipment",
    "理科に関する教材開発をしてみたい":
        "Want to develop educational materials for science",
    "生物や食品に圧力をかけたらどうなるか、確かめてみたい":
        "Want to examine what happens when biological samples or foods are pressurized",
    "研究の広がり": "The Scope of Our Research",
    "論文・国際会議・国内学会の詳細は、公開データベースでご覧ください。":
        "See public databases for details of journal articles and domestic and international conferences.",
    "論文・発表の一覧": "Journal articles and presentations",
    "教員データベース": "Faculty Database",
    "岡山理科大学の研究者情報": "Okayama University of Science researcher information",
    "学科ブログ": "Department Blog",
    "研究室紹介アーカイブ": "Laboratory introduction archive",
    "最近のトピック（学会発表など）":
        "Recent topics (conference presentations and more)",
    "訪問・配属・共同研究の相談は、お気軽にご連絡ください。":
        "Please contact us about visits, student placements or collaborative research.",
    "岡山理科大学 理学部 基礎理学科":
        "Faculty of Science, Okayama University of Science",
    "高圧科学研究室 / 森 嘉久": "High-Pressure Science Laboratory / Yoshihisa Mori",
    "〒700-0005<br />": "700-0005<br />",
    "岡山県岡山市北区理大町 1-1": "1-1 Ridai-cho, Kita-ku, Okayama, Japan",
    "超高圧SPSによる高ダイヤモンド含有 Cu 複合材料の焼結":
        "Sintering high-diamond-content copper composites using UHP-SPS",
    "クランプ式UHP-SPS装置の開発と性能評価":
        "Development and performance evaluation of a clamp-type UHP-SPS system",
    "挑戦的材料合成を加速する次世代SPS装置の実装":
        "Implementation of next-generation SPS equipment to accelerate challenging materials synthesis",
}


def main() -> None:
    text = SOURCE.read_text(encoding="utf-8")
    text = text.replace('<html lang="ja">', '<html lang="en">')
    text = text.replace('href="css/styles.css"', 'href="../css/styles.css"')
    text = text.replace('src="assets/', 'src="../assets/')
    text = text.replace(
        'src="../assets/images/diagram-summary-01.jpg"',
        'src="../assets/images/en_diagram-summary-01.jpg"'
    )
    text = text.replace('src="js/main.js"', 'src="../js/main.js"')
    text = text.replace('href="uhp-sps/"', 'href="../uhp-sps/en/index.html"')
    text = text.replace('href="uhp-sps/index.html', 'href="../uhp-sps/en/index.html')
    text = text.replace(
        '<a href="en/index.html" lang="en" hreflang="en">English</a>',
        '<a href="index.html" lang="en" hreflang="en" aria-current="page">English</a>\n'
        '          <a href="../index.html" lang="ja" hreflang="ja">日本語</a>'
    )
    text = text.replace(
        '<a href="uhp-sps/en/index.html" lang="en" hreflang="en">English</a>',
        '<a href="index.html" lang="en" hreflang="en" aria-current="page">English</a>\n'
        '          <a href="../index.html" lang="ja" hreflang="ja">日本語</a>'
    )
    text = text.replace(
        '<a href="../index.html" lang="ja" hreflang="ja">日本語</a>',
        '<a href="../index.html" lang="ja" hreflang="ja">日本語</a>'
    )
    text = text.replace('href="ai-collaboration/2026/"', 'href="../ai-collaboration/2026/"')
    text = text.replace('href="#top"', 'href="#top"', 1)
    text = text.replace("日本語の教育・研究内容", "Japanese")
    text = text.replace('href="uhp-sps/en/index.html" lang="en" hreflang="en">English</a>',
                        'href="../index.html" lang="ja" hreflang="ja">日本語</a>')

    # Longest replacements first keep structural phrases from being shortened by
    # overlapping, shorter mappings.
    for japanese, english in sorted(replacements.items(), key=lambda item: len(item[0]), reverse=True):
        text = text.replace(japanese, english)

    text = text.replace(
        '<a href="en/index.html" lang="en" hreflang="en">English</a>',
        '<a href="index.html" lang="en" hreflang="en" aria-current="page">English</a>'
    )
    text = text.replace(
        '<a href="../index.html" lang="ja" hreflang="ja">日本語</a>',
        '<a href="../index.html" lang="ja" hreflang="ja">日本語</a>'
    )

    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(text, encoding="utf-8")
    print(f"Generated {TARGET.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
