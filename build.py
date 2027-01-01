#!/usr/bin/env python3
# a.d.p 新サイト静的ジェネレータ
# 使い方: python3 build.py  →  site/ に全ページを生成
import json, os, re, shutil, html

BASE = os.path.dirname(os.path.abspath(__file__))
MIG = os.path.join(BASE, '01_migration')
SITE = os.path.join(BASE, 'site')

content = json.load(open(os.path.join(MIG, 'content.json')))

# 旧ページslug → (新slug, タイトル, カテゴリ)
PROJECTS = {
 'work__american-portraiture-gr4x2-2rjwf-hn878-ery2x-yy6t6': ('renovation-of-new-wild', '生前からある都市に住む', 'house'),
 'work__american-portraiture-gr4x2-2rjwf-hn878-ery2x-yy6t6-7xs76-h8aws-6das8': ('kitakamakura', '北鎌倉の増築', 'house'),
 'work__american-portraiture-gr4x2-2rjwf-hn878-ery2x-yy6t6-7xs76-h8aws-8r8ab': ('kuppography-takanawa', 'クッポグラフィー 高輪ゲートウェイスタジオ', 'shop'),
 'work__american-portraiture-gr4x2-2rjwf-hn878-ery2x-yy6t6-7xs76-h8aws-a46n9-smr6z-azsrb-bklp4-rh9l8-jzsnr-felet-h3mrx-bz5zg-fbnl4-6fgf9': ('bistro-endroll', 'bistro endroll', 'shop'),
 'work__american-portraiture-gr4x2-2rjwf-hn878-ery2x-yy6t6-7xs76-h8aws-a46n9': ('circle-photo-studio', 'circle photo studio', 'shop'),
 'work__american-portraiture-gr4x2-2rjwf-hn878-ery2x-yy6t6-7xs76-h8aws-zttrs': ('new-case-study-house', 'ニューケーススタディハウス', 'house'),
 'work__american-portraiture-gr4x2-2rjwf-hn878-ery2x-yy6t6-7xs76-h8aws': ('sugary-imaizumi', 'Sugary 今泉', 'shop'),
 'work__american-portraiture-gr4x2-2rjwf-hn878-ery2x-yy6t6-7xs76': ('table-room', 'Table Room', 'office'),
 'work__american-portraiture-gr4x2-2rjwf-hn878-ery2x': ('patisserie-minimal', 'Patisserie Minimal', 'shop'),
 'work__american-portraiture-gr4x2-2rjwf-hn878': ('backyard-in-field', '畑のBackyard', 'landscape'),
 'work__american-portraiture-gr4x2-2rjwf': ('renovation-for-green', '緑のためのリノベーション', 'house'),
 'work__american-portraiture-gr4x2': ('nkhc-landscape', 'NKHC Landscape Design 2022~', 'landscape'),
 'work__chotto-motto-5sdaj': ('tani-house', '谷の家', 'house'),
 'work__death-by-xoko-ea6gh-3daf4-gceab': ('kuppography-komazawa', 'クッポグラフィー 駒沢公園スタジオ', 'shop'),
 'work__death-by-xoko-ea6gh-3daf4': ('kuppography-okinawa', 'クッポグラフィー 沖縄スタジオ', 'shop'),
 'work__death-by-xoko-ea6gh-8bnb4': ('luzesombra-hq', 'LUZeSOMBRA HQ', 'shop'),
 'work__death-by-xoko-ea6gh': ('office-in-komazawa', '駒沢のオフィス', 'office'),
 'portfolio-1__project-two-ky966-fkmxk-hey92': ('rounded-dining-table', 'Rounded Dining Table', 'furniture'),
 'portfolio-1__project-two-ky966-fkmxk': ('108', '108', 'furniture'),
 # 以降は新規事例（content.jsonに無いものは NEW_TEXTS に本文を書く）
 'new__sugary-hankyu': ('sugary-hankyu', 'Sugary 阪急三番街', 'shop'),
 'new__bus-stop-nagaya': ('bus-stop-nagaya', 'バス停前の長屋', 'house'),
}

# content.jsonに無い新規事例の本文（段落は空行区切り。クレジットも段落として続ける）
NEW_TEXTS = {
 'sugary-hankyu': '''阪急三番街のバスターミナルに近接し、行き交う人の流れが絶えない立地に計画した小さな店舗。通過動線の中でアサイーを気軽に手に取り、日常の一部として持ち帰ることを主としたテイクアウト中心のスタンド型店舗とした。

空間の核には、全周に耳を残した欅の無垢材による一枚板のハイテーブルを据えている。自然が生み出した不均質な輪郭や力強い表情は、スーパーフードであるアサイーが持つ自然由来のエネルギーと重なり合う存在として採用した。加工されすぎない素材そのものの形や表情で、食の背景にある自然の力が伝わることを期待している。

テーブルの周囲に人が集う様子は、実を求めて枝先に集まる鳥の姿を思わせる。アサイーを求めて立ち寄る人々が一時的に集まり、またそれぞれの行き先へと散っていく。その一方で、店内で飲食を楽しまれる際には、自然と人がテーブルを囲み、短い時間ながらも場が生まれる構成とした。

「アサイーのスタンド」と「植物の魅力に引き寄せられる人」という二つの要素で空間を構成している。自然物が持つ形や力に惹かれ、人が集い、また流れていく。その繰り返しが、この場所に軽やかな滞留とリズムを生み出し、都市の動線の中にSUGARYらしい風景をつくり出し、それそのものが店舗のファサードとなる計画とした。

設計・監理：a.d.p（坂田裕貴、安部くる実）　協力：タムテ 柳館

施工：ヤシマ工業

天板：torinoki furniture

所在地：大阪府

用途：店舗（改修）

構造：鉄骨造

延床面積：26.1m²

竣工：2025年8月

写真：circle photo studio''',

 # 本文は坂田さんが決めた正式版（2026-12-29）。一字も変えない
 'bus-stop-nagaya': '''住宅地の小さなバス通りに建つ、オーナー家族の住まいと賃貸3世帯の長屋。木造3階建てで、最上階にオーナー住戸をつくる計画だった。

気をつけたのは、オーナー住戸の見え方。そのままでは、ほかの住戸に上から大きく覆いかぶさる印象になりそうだった。そこで屋根を3つの勾配屋根に分け、オーナー住戸がその中に隠れるような計画にした。バス通りや敷地の余白に向かって、高さの違う3つの屋根が、それぞれの賃貸住戸の顔をつくっている。際立つのは3つの賃貸住戸のキャラクターで、オーナー住戸は控えめにおさまっている。

敷地の中には、職住近接の生業が表に出てくるような余白を設けた。通りの向かいには区の公共施設の搬入駐車スペースがあり、これも街の中の余白になっている。2つの余白が向かい合うことで、バス通りの両側に少し広がりのある場所ができる。通りがかる人にも、街の中でここだけ雰囲気が違う、と印象に残る場所にしたかった。

まわりは店の少ない住宅地。街に少しでも賑やかさが生まれてほしい。計画の出発点には、施主のそんな思いがあった。

設計・監理：a.d.p 坂田裕貴 ＋ WAO 若杉賢一 ＋ &K architects 金田未来

施工：施主による自主施工

所在地：東京都

用途：長屋（新築）

構造：木造3階建て

延床面積：284.24m²

竣工：2025年12月

写真：satography''',

 # 既存事例だが本文が無かったため NEW_TEXTS で上書き（2026-12-16）
 'kitakamakura': '''北鎌倉の住宅地。隣地を取得し、施主が自分で使うスタジオと仕事部屋を兼ねた平屋の別棟を増築した。

最初に考えたのは、庭との関係だった。南に庭を広くとる案、スタジオを南へ突き出して母屋の庭とつなげる案、庭を囲んで奥行きをつくる案。いくつかの案の中から庭の居心地、庭の景観と気持ちよさ、撮影体験を基準に検討をした。

建ったのは、別棟で庭を囲み、外からの目線を切りながら、母屋の庭ともゆるやかにつらなる形。撮影にも使える落ち着いた庭が、家族の暮らしの庭とつながり、増築したスタジオと隣にある自宅それぞれに気持ちのいい眺めをつくっている。

設計・施工：a.d.p

所在地：神奈川県

設計：2024年4月

工事：2025年2月

竣工：2025年7月

写真：ADACHI STUDIO''',

 # 本文は裕貴が決めた文（2027-01-01）。一字も変えない
 'luzesombra-hq': '''フットボールカルチャーブランド、LUZeSOMBRA（ルース・イ・ソンブラ）の本社。1階にショップとカフェとコート、2階にオフィスが入る。とにかく大事にしたのは、クリエイティブディレクターが描く世界観を、空間にすることだった。

最初に見せてもらったリファレンスと、クリエイティブディレクターがつくるビジュアルやムードボード。それをもとに空間の使い方と構成を考え、イメージに描かれていない部分は、納め方まで含めてデザインを提案していった。要所要所で埴生の宿のアイディアをもらい、用途変更や確認申請は、友人の佐藤信行建築設計事務所に協力してもらいながら、一緒に設計を進めた。

お店の奥にあるのは、フットサルのできる「プールコート」。ブラジルのファベーラでは、昔プールだった場所が、いまは子どもたちがサッカーをするコートになっていたりする。そういう場所をお店の中につくりたい、というクリエイティブディレクターの話から生まれた。

お店とコートの間は、天井を下げて、上をロフトにした。木のルーバーに植物を吊るして、中南米やブラジルの空気をイメージしている。一緒に吊るしたLISTUDEの多面体スピーカーも、フットボーラーたちの空間によく似合う。

カフェの床は、コパカバーナビーチ沿いの歩道をサンプリングしたもの。割ったタイルを張っていく、すごく手間のかかるモザイクだ。工事は自分たちと業者さんでガツガツ進めたけれど、このタイルと塗装は、LUZeSOMBRAのチームのみんなが手がけた。ポジティブで楽しい、体育会系のノリの会社で、大きな面積の塗装もタイルも、大人数でワイワイと仕上げてくれた。そんな床の上で、奥のコートで遊ぶ子どもたちを眺めながら、ぜひのんびりコーヒーを飲んでほしい。

壁のイラストは、レゲエアートの世界で長く描いてきたKads MIIDAさん。クリエイティブディレクターと打ち合わせをして、現場まで描きに来てくれた。描き始めると一気にお店の雰囲気が出来上がって、ワクワクしたのを覚えている。

設計：埴生の宿 + a.d.p + 佐藤信行建築設計事務所

施工：埴生の宿 + a.d.p + 紡ぎ舎

所在地：神奈川県

写真：Yoichi Sato''',

 # 本文は裕貴が決めた文（2027-01-01）。一字も変えない。「# 」で始まる段落は小見出しになる
 'circle-photo-studio': '''ビルの2階にあるフォトスタジオの改装。何より大切にしたのは、片側の窓から入るきれいな光を最大限に生かすことだった。

施主は家具やプロダクトが好きで、自分で選んだ家具や撮影の什器を置いていくのを楽しみにしていた。だから、空間はなるべくガランとさせておきたかった。天井を撤去して躯体を見せ、床はタイルカーペットを剥がしたままの表情を残している。壁も極力増やさず、きれいに整理していった。

一方で、撮影に使うフラットな壁、収納、メイクのできる場所は必要だった。撮影スペースには、柱の出っ張りを隠すように壁を立て、その裏を収納にした。窓と反対側の奥には、収納とメイクスペースをまとめている。

メイクスペースはカーテンで仕切る。施主がこだわって選んだ家具や什器と並んだときに、そこだけが格好悪く見えないように、カーテンの吊り方もなるべくすっきりさせた。ステンレスのアングルとワイヤーを使った、ミニマムなカーテンレールを設計している。

# 写真展の展示設計

2024年の春には、スタジオの代表が撮った写真の個展で、展示の設計と施工も手がけた。カジュアルで、ストリートのスナップのような写真。強い光がパキッと入ってくるのとも、ぼんやり柔らかいのとも違う、光がキラキラとしている印象があった。その雰囲気を展示でも表現できないか、というところから設計を進めた。

つくったのは、透明な掛け軸のようなもの。厚さ4ミリの中空ポリカーボネートの上下を透明なパイプで挟み、透明な糸で天井から吊っている。窓から入る光は中空ポリカーボネートでキラキラと拡散し、写真の背景には、裏側で展示を見ている人のシルエットがぼんやりと映る。それが写真の世界を増幅して、見に来た人が没入できる場になればと考えた。

設計：a.d.p

施工：a.d.p + サウノル製作所

所在地：大阪府

写真：circle photo studio''',

 # 本文は裕貴が決めた文（2026-12-31）。一字も変えない
 'renovation-for-green': '''東京都板橋区にある築40年を超えた団地の１住戸の改装

40年以上経つ団地の中庭は緑が茂り、心地よい木漏れ日が溢れる。そんな中庭を存分に味わうため、個室の壁位置を調整し、反射面を有する家具を適切な位置に配置する。それにより、家の中で緑を視認することが可能な場所を少しずつ増やした。

また、壁仕上げをラワン着色のブラウンと骨材混じりのピンクで仕上げたうえで、地上階の暗さを逆手に取り、あえて良い暗さとすることで、窓のさきの植物をいっそう鮮やかに眺めることができる。

設備や家具の要所にオーバル型のデザインを取り入れることで、内装のデザインにも柔らかなアクセントを設けながらも、洗練された趣のある空間を演出している。

設計：a.d.p

施工：楽工隊

Pelt Sign （ダイニングテーブル制作）

所在地：東京都

設計：2021年5月

工事：2021年7月

竣工：2021年9月''',

 # 本文は裕貴が決めた正式版（2026-12-30）。一字も変えない。「# 」で始まる段落は小見出しになる
 'backyard-in-field': '''建売住宅群と隣接する、東京都23区内の住宅地にある生産緑地に建つ小屋。施主は都市部の農家として暮らしや飲食店との循環システムをつくり、畑で取れたオーガニック野菜を直売し、近隣へ提供している。さらに廃棄を収集し、自ら堆肥化して畑へ戻すという活動をしており、メディア掲載やSNSなど積極的に発信を行っている。そこで、畑・街・思想やメディアといった多面的な振る舞いをもつ小屋を計画した。

# プログラムへの振る舞い

まずは作付け面に影を作らないことである。作付け面積を最大に確保するため、隣家の影の中に隠れるように計画している。「隣家の軒から作付け面の端を結ぶ線」を独自の斜線制限と設定し、小屋の配置や断面形状を計画した。

さらに活動の場と、静止の場がある。活動の場は道路側の半分。北に傾いた片流れ屋根に半透明のテントをかけることで、雨をしのぎながら自然光が入り、安定した明るさを確保し、直売や野菜の仕分け作業の場となる。

静止の場は、もともとずっと影になる奥の場所。前述の斜線にかからないように屋根を折り、その下に農機具を収納しながら、夏場休むための場にもなる。

開かれた屋根はオフグリッド化も視野に入れた振る舞いでもあり、直売やイベントを行う際に街の人々へ開いている意思表示ともなっている。長手方向平行に並ぶ壁面は、農具など物を受け止めるための壁面と、通風や採光をとるルーバー面が、機能別に振る舞いをガラリと変えている。

# 境界としての振る舞い

隣地側の壁面はグレーのサイディングで仕上げた。準防火地域への対応や安価であることも理由であるが、街並みに対して主張を控える振る舞いとなっている。

また畑側の木ルーバー面は、畑のアイデンティティーとしても意味を持つ。小径材の反復が、同じ野菜が整然と並ぶ畑の風景に馴染みながら、木製でありながら品のよい佇まいを小屋に纏わせることで、畑の背景として凛と建つ。

その反面、ルーバー面は扉を開いたとたん、耐力壁を巻き込んで屏風のように軽やかな存在となる。寄棟の厚みを持った屋根は視覚的に独立し、雨を凌ぐために屋根のみが存在しているかのような軽やかな存在となり、小屋が畑の裏方から表舞台へ参加したような印象をもつ。

# 現代の分人主義的都市部の小屋

隣地への控えた主張や畑側のアイデンティティーとしての主張、軽やかな振る舞い。がらんと開け放した農機具置き場、そこに差す陽の光や隣家の影、法規、直売の店舗然とした振る舞い。さまざまな局面と相対し、それぞれに分人化することで、所有者の思想を体現した小屋となる。また、その姿は相対するそれぞれの世界へ参加する、アバターのようでもある。

設計：a.d.p

施工：a.d.p

所在地：東京都

設計：2022年1月

工事：2022年6月

竣工：2022年11月

写真：Takuya Seki''',
}

CAT_LABELS = {'house': '住宅', 'shop': '店舗', 'office': 'オフィス', 'landscape': 'ランドスケープ・小屋', 'furniture': '家具'}

# 竣工年月（Work一覧の新しい順ソート用）。全件2026-07-14に坂田さん確認で確定。
# bistro-endroll(2013-06)はHandiHouse project時代の実績のため最下部（家具の直前）。
# 家具2件は日付に関わらず末尾固定（0000-）。新規事例はここに1行足せば自動で新しい順に並ぶ。
COMPLETION = {
 'bus-stop-nagaya': '2025-12',
 'new-case-study-house': '2025-11',
 'sugary-hankyu': '2025-08',
 'kitakamakura': '2025-07',
 'kuppography-takanawa': '2025-06',
 'sugary-imaizumi': '2025-06',
 'luzesombra-hq': '2022-08',
 'table-room': '2023-11',
 'renovation-of-new-wild': '2023-09',
 'patisserie-minimal': '2023-09',
 'backyard-in-field': '2022-11',
 'nkhc-landscape': '2022-07',
 'tani-house': '2022-04',
 'circle-photo-studio': '2021-11',
 'office-in-komazawa': '2021-09',
 'renovation-for-green': '2021-09',
 'kuppography-okinawa': '2021-08',
 'kuppography-komazawa': '2020-06',
 'bistro-endroll': '2013-06',
 # 家具は最後に固定
 'rounded-dining-table': '0000-02',
 '108': '0000-01',
}

# Work一覧・Selected Works・OGPのサムネイル指定（省略時は各事例の最初の画像）
THUMBNAILS = {
 'kuppography-okinawa': '06_KGO2021_9.jpg',
 'renovation-of-new-wild': '04_adp_nezu_takuyaseki_4362_web_sRGB.jpg',
 'kuppography-komazawa': '03_02_interior_ume.jpg',
 'tani-house': 'tani-house-01.jpg',
 'sugary-hankyu': '10_20250819051.jpg',  # 縦長の正面・通行人（2026-12-30 裕貴）
}

# サムネイル（4:3の枠）で切る位置。書いていない事例は真ん中
THUMB_POS = {
 'sugary-hankyu': 'center 75%',  # 看板の文字と両端の通行人が入る位置
}

def thumb_style(slug):
    return f' style="object-position:{THUMB_POS[slug]}"' if slug in THUMB_POS else ''

# 前の写真（01_migration）のうち、名前がこの頭で始まる物だけを使う事例。
# ほかは番号だけの名前の写しが assets_src/work/<slug>/ にある（公開しない文字を含む名前を site/ に出さないため）
OLD_PHOTO_PREFIXES = {
 'tani-house': ('16_', '17_', '18_', '19_'),
}

# トップのSelected Works（3件・表示順）。ここを書き換えるだけで差し替えられる
FEATURED = ['renovation-of-new-wild', 'kitakamakura', 'kuppography-komazawa']

# 日本語タイトルの作品に併記する英語タイトル
SUBTITLES = {
 'renovation-of-new-wild': 'Renovation of new wild',
 'tani-house': 'Tani House',
 'sugary-imaizumi': 'Sugary Imaizumi',
 'kuppography-takanawa': 'Kuppography Takanawa Gateway',
 'kuppography-komazawa': 'Kuppography Komazawa',
 'kuppography-okinawa': 'Kuppography Okinawa',
 'backyard-in-field': 'Backyard in Field',
 'renovation-for-green': 'Renovation for Green',
 'office-in-komazawa': 'Office in Komazawa',
 'new-case-study-house': 'New Case Study House',
}

# 本文先頭に残っている旧タイトル行を落とすための接頭辞（h1と重複するため）
OLD_TITLE_LINES = {
 'renovation-of-new-wild': ('Renovation of new wild',),
 'tani-house': ('Tani House in Setagaya', '世田谷 谷の家'),
 'sugary-imaizumi': ('Sugary 今泉店',),
 'kuppography-takanawa': ('Kuppography Takanawa Gateway',),
 'kuppography-komazawa': ('Kuppography Komazawa', 'クッポグラフィー'),
 'kuppography-okinawa': ('Kuppography Okinawa', 'クッポグラフィー'),
 'renovation-for-green': ('Incity cottage',),
 'office-in-komazawa': ('Office in Komazawa',),
 'patisserie-minimal': ('Patisserie Minimal Soshigaya-Okura',),
 'luzesombra-hq': ('LUZeSOMBRA HeadQuarters',),
 'new-case-study-house': ('New Case Study House',),
}

# 承認済み事例本文。既存のクレジットの前に表示する。
PROJECT_INTROS = {
 'kuppography-okinawa': '''<p>沖縄にあるフォトスタジオとコーヒースタンドのリニューアル。観光の中で撮影を楽しんでもらうことと、地元の人たちとのつながりを育てていくこと。その両方を大切にしながら計画した。</p>
<p>既存の仕上げに手を加えることで、沖縄の日差しや湿度を心地よく感じられる空間を目指した。コンクリートブロック造の特徴を生かした厚い壁が、空間を緩やかに区切りながらつないでいる。そのつながりが、訪れた人を楽しませ、写真を撮る場面にも活きてくる。</p>
<p>出迎えるタビビトノキ、コーヒー、海へと視線が抜けるエントランス。観光で訪れた人には沖縄の建築や植物、景色を楽しんでもらい、地元の人にはコーヒーを片手に、日常から少し離れてひと休みしてもらう。そんな場所になればと考えた。</p>
''',
 'kuppography-takanawa': '''<p>美術館に作品を見に行くようでいて、そこにいる自分たちが作品になっていく。そんな没入感のある体験をつくれないか、というところから設計を進めた。</p>
<p>これまでクッポグラフィーのスタジオを設計する中で、大切にしたいと感じていたのは、写真を撮る前後も含めた時間だった。来店して、支度をして、撮影をして、最後にその写真を上映してもらう。スタッフとのやりとりも含めて、その一続きの時間が心地よく、自分たちに向き合えるものであってほしい。</p>
<p>今回の場所は商業施設の中にある。周囲には、素材の表情や色をしっかりと感じられる店舗が並ぶだろうと考えた。共用部にもそうした豊かさがある。そこで、このスタジオは白を基調にすることにした。周囲との対比によって、入ったときに少し感覚が切り替わるように。だけど、ただ均質な白い箱にするのではなく、壁や天井には色味や質感を持たせている。</p>
<p>支度部屋に入ってからは、商業施設の中にいることを忘れるくらい、スタッフと自分たちだけの時間に入り込めるようにしたい。支度を終えてスタジオへ向かうと、ガラス面に沿った通路から、高輪の街の上を抜けて海の方へと広がる景色が見える。少しずつ撮影への気持ちが整ってきたところで、その眺めが高揚感につながればと思った。通路はモルタルの仕上げ方を工夫し、移動するだけの場所にも、撮影へ向かうアプローチとしての表情をつくっている。</p>
<p>スタジオは、撮る距離や角度が変わっても、背景に不要な線がなるべく現れないよう曲面の壁になっている。一方向から入る光を、壁がさまざまな角度で受け止める。その陰影のグラデーションが、写真の背景になっていくことを考えた。</p>
<p>平面計画を始めたときには、水面に波紋が広がり、いくつもの輪が重なるようなイメージもあった。面積や建物の制約から、そのまま複雑な形をつくることはできなかったけれど、円を描くように空間をたどりながら、支度部屋やスタジオ、シアターといった場所に出会っていく。その感覚は、プランの中に残そうとしている。</p>
<p>撮影後の写真を見るシアターは、閉じながらも、外に少し開いた場所にした。座っている人からは共用部が見えず、目の前の映像に集中できる。一方、共用部を歩く人には上映している映像が見えて、「何をしている場所だろう」と気に留めてもらえる。見られたくないときにはスクリーンを下ろし、視線を遮ることもできる。自分たちの写真に没入する時間と、外の人がこのスタジオに興味を持つきっかけを、同じ場所につくろうとした。</p>
<h2>風景を抽象化し、光を具現化するカーテン</h2>
<p>このスタジオのカーテンをつくってくれたのは、ファブリックスケープさん。布を通して外の風景が抽象化され、差し込む光そのものが形を持ったように感じられる。見慣れたはずの景色や光が、少し違って見えてくる。そんなふうに、そこにいる人の気持ちを動かしてくれる風景が、スタジオの中に生まれた。</p>
<h2>人の存在を引き立てる家具とオブジェ</h2>
<p>待合のスツールや受付カウンター、スタジオの中に置くオブジェは、SO KOIZUMI DESIGNさんに依頼した。</p>
<p>スタジオのためにつくられたベンチ「Presence」は、彫刻のような存在感がありながら、人が座ることで、その人の存在が引き立つ。ステンレスの硬質な表情と、人の肌やしぐさとの対比も、この場所で生まれる写真の背景になる。</p>
<p><a href="https://www.axismag.jp/posts/2025/10/679157.html" target="_blank" rel="noopener">ベンチ「Presence」についての記事を読む — AXIS Web</a></p>
''',
}

# ---- 事例ページの新しい形（2026-12-19 裕貴がOKした案。まず北鎌倉だけ）----
# どれも「書いてある事例だけ」新しい形になる。書いていない事例は今までどおり。

# 見出しの下の1行の概要（項目名, 中身）
PROJECT_FACTS = {
 'kitakamakura': [('用途', '住宅（スタジオ・仕事部屋の別棟）'), ('担当', '設計・施工'),
                  ('所在地', '神奈川県'), ('竣工', '2025年7月')],
 'backyard-in-field': [('用途', '畑の小屋（農具置き場・直売所）'), ('担当', '設計・施工'),
                       ('所在地', '東京都'), ('竣工', '2022年11月')],
 # ここから下は 2026-12-30。そのページの本文とクレジットに書いてあることだけ（無い項目は出さない）
 'renovation-of-new-wild': [('用途', '住宅（マンションのリノベーション）'), ('担当', '設計・施工'), ('所在地', '東京都'), ('竣工', '2023年9月')],
 'tani-house': [('用途', '住宅'), ('担当', '設計'), ('所在地', '東京都'), ('竣工', '2022年4月')],
 'bus-stop-nagaya': [('用途', '長屋（新築）'), ('担当', '設計・監理'), ('所在地', '東京都'), ('竣工', '2025年12月')],
 'sugary-hankyu': [('用途', '店舗（改修）'), ('担当', '設計・監理'), ('所在地', '大阪府'), ('竣工', '2025年8月')],
 'renovation-for-green': [('用途', '住宅（団地の１住戸の改装）'), ('担当', '設計'), ('所在地', '東京都'), ('竣工', '2021年9月')],
 'new-case-study-house': [('担当', '設計'), ('所在地', '神奈川県'), ('竣工', '2025年11月')],
 'kuppography-takanawa': [('用途', 'フォトスタジオ'), ('担当', '設計'), ('所在地', '東京都'), ('竣工', '2025年6月')],
 'sugary-imaizumi': [('用途', '店舗'), ('担当', '設計'), ('所在地', '福岡県'), ('竣工', '2025年6月')],
 'table-room': [('担当', '設計・施工'), ('所在地', '東京都'), ('竣工', '2023年11月')],
 'patisserie-minimal': [('用途', 'パティスリー'), ('担当', '設計・施工'), ('所在地', '東京都'), ('竣工', '2023年9月')],
 'luzesombra-hq': [('担当', '設計・施工'), ('所在地', '神奈川県')],
 'nkhc-landscape': [('担当', '設計'), ('所在地', '山梨県'), ('竣工', '2022年7月')],
 'circle-photo-studio': [('担当', '設計・施工'), ('所在地', '大阪府')],
 'office-in-komazawa': [('用途', 'オフィス（リノベーション）'), ('担当', '設計・施工'), ('所在地', '東京都'), ('竣工', '2021年9月')],
 'kuppography-okinawa': [('用途', 'フォトスタジオ・コーヒースタンド（リニューアル）'), ('担当', '設計'), ('所在地', '沖縄県'), ('竣工', '2021年8月')],
 'kuppography-komazawa': [('用途', 'フォトスタジオ'), ('担当', '設計'), ('所在地', '東京都'), ('竣工', '2020年6月')],
 'bistro-endroll': [('担当', '設計・施工'), ('所在地', '東京都')],
}

# 写真を本文の段落の間に入れる並べ方。写真はファイル名の頭の番号（'05' → 05__xxx.jpg）。
#   ('hero', '05')        見出しの上の大きな写真
#   ('text', [0, 1])      本文の段落（0始まり）。ここで使わなかった段落はクレジットとして末尾に出る
#   ('one', '13')         1枚
#   ('pair', '06', '04')  2枚並び（スマホでは縦に並ぶ）
#   ('pair-fit', '06', '04')  2枚並び。写真の縦横の比に合わせて列の幅を変え、切らずに高さをそろえる
# ここに書かない写真は出ない。
PHOTO_LAYOUT = {
 'kitakamakura': [
  ('hero', '05'),
  ('text', [0, 1]),
  ('pair', '06', '04'),
  ('text', [2]),
  ('one', '13'),
  ('pair', '12', '01'),
  ('one', '14'),
  ('pair', '15', '16'),
 ],
 # 01_〜22_ は前の写真（ページには出ない。01_ は一覧とトップのサムネイルなので消さない）
 'backyard-in-field': [
  ('hero', 'backyard-01'),
  ('text', [0]),
  ('one', 'backyard-02'),
  ('pair-fit', 'backyard-03', 'backyard-04'),
  ('text', [1, 2]),
  ('pair-fit', 'backyard-05', 'backyard-06'),
  ('one', 'backyard-07'),
  ('text', [3]),
  ('pair-fit', 'backyard-08', 'backyard-09'),
  ('text', [4]),
  ('pair-fit', 'backyard-10', 'backyard-11'),
  ('text', [5]),
  ('one', 'backyard-12'),
  ('text', [6, 7]),
  ('pair-fit', 'backyard-13', 'backyard-14'),
  ('text', [8]),
  ('one', 'backyard-15'),
  ('text', [9]),
  ('one', 'backyard-16'),
  ('pair-fit', 'backyard-17', 'backyard-18'),
  ('text', [10, 11]),
  ('one', 'backyard-19'),
  ('pair-fit', 'backyard-20', 'backyard-21'),
 ],
 # ---- 2026-12-30 ここから下の19件（同日、裕貴が公開OK）----
 # '事例の名前-番号' は、白い余白が焼き込まれた 番号_ の写真を、余白なしにした物（番号は同じ）。
 # 番号_ の前の写真はページには出ない。一覧とトップのサムネイルに使うものがあるので消さない
 'renovation-of-new-wild': [
  ('hero', 'renovation-of-new-wild-01'),
  ('text', [0]),
  ('one', 'renovation-of-new-wild-03'),
  ('pair-fit', 'renovation-of-new-wild-05', 'renovation-of-new-wild-18'),
  ('one', 'renovation-of-new-wild-07'),
  ('text', [1, 2]),
  ('pair-fit', 'renovation-of-new-wild-24', 'renovation-of-new-wild-17'),
  ('one', 'renovation-of-new-wild-11'),
  ('pair-fit', 'renovation-of-new-wild-19', 'renovation-of-new-wild-12'),
  ('text', [3, 4]),
  ('one', 'renovation-of-new-wild-02'),
  ('pair-fit', 'renovation-of-new-wild-14', 'renovation-of-new-wild-10'),
  ('pair-fit', 'renovation-of-new-wild-08', 'renovation-of-new-wild-21'),
  ('one', 'renovation-of-new-wild-06'),
  ('pair-fit', 'renovation-of-new-wild-09', 'renovation-of-new-wild-13'),
  ('pair-fit', 'renovation-of-new-wild-22', 'renovation-of-new-wild-20'),
  ('one', 'renovation-of-new-wild-23'),
  ('pair-fit', 'renovation-of-new-wild-16', 'renovation-of-new-wild-15'),
  ('one', 'renovation-of-new-wild-04'),
 ],
 # 01 は縦長なので、一番上は横長の 04
 'tani-house': [
  ('hero', 'tani-house-04'),
  ('text', [0]),
  ('pair-fit', 'tani-house-02', 'tani-house-08'),
  ('text', [1, 2]),
  ('pair-fit', '16', '17'),
  ('pair-fit', '19', 'tani-house-03'),
  ('text', [3, 4]),
  ('one', 'tani-house-10'),
  ('pair-fit', 'tani-house-06', 'tani-house-05'),
  ('one', 'tani-house-11'),
  ('one', '18'),
  ('text', [5, 6]),
  ('pair-fit', 'tani-house-07', 'tani-house-09'),
  ('text', [7, 8]),
  ('pair-fit', 'tani-house-01', 'tani-house-14'),
  ('text', [9, 10]),
  ('pair-fit', 'tani-house-15', 'tani-house-12'),
  ('text', [11, 12, 13, 14, 15, 16, 17]),
 ],
 # 01_ は縦長なので、一番上は横長の 23
 'bus-stop-nagaya': [
  ('hero', '23'),
  ('text', [0]),
  ('pair-fit', '03', '05'),
  ('text', [1]),
  ('pair-fit', '02', '22'),
  ('one', '06'),
  ('text', [2]),
  ('pair-fit', '04', '01'),
  ('pair-fit', '17', '13'),
  ('text', [3]),
  ('pair-fit', '07', '08'),
  ('one', '10'),
  ('pair-fit', '18', '09'),
  ('pair-fit', '15', '11'),
  ('one', '14'),
  ('pair-fit', '21', '12'),
  ('pair-fit', '16', '19'),
  ('pair-fit', '24', '20'),
 ],
 'sugary-hankyu': [
  ('hero', '02'),
  ('text', [0]),
  ('one', '01'),
  ('text', [1]),
  ('pair-fit', '07', '08'),
  ('text', [2]),
  ('pair-fit', '04', '03'),
  ('text', [3]),
  ('pair-fit', '10', '09'),
  ('pair-fit', '05', '06'),
 ],
 'renovation-for-green': [
  ('hero', '01'),
  ('text', [0, 1]),
  ('one', 'renovation-for-green-02'),
  ('pair-fit', 'renovation-for-green-03', 'renovation-for-green-04'),
  ('text', [2]),
  ('pair-fit', 'renovation-for-green-14', 'renovation-for-green-10'),
  ('pair-fit', 'renovation-for-green-05', 'renovation-for-green-06'),
  ('one', 'renovation-for-green-07'),
  ('text', [3]),
  ('pair-fit', 'renovation-for-green-09', 'renovation-for-green-08'),
  ('one', 'renovation-for-green-13'),
  ('pair-fit', 'renovation-for-green-12', 'renovation-for-green-11'),
 ],
 'new-case-study-house': [
  ('hero', '01'),
  ('one', '02'),
  ('pair-fit', '08', '03'),
  ('one', '05'),
  ('pair-fit', '09', '10'),
  ('one', '06'),
  ('pair-fit', '12', '11'),
  ('pair-fit', '07', '04'),
 ],
 # 01_ は縦長なので、一番上は横長の 02
 'kuppography-takanawa': [
  ('hero', '02'),
  ('text', [0, 1, 2]),
  ('one', '07'),
  ('text', [3]),
  ('pair-fit', '11', '03'),
  ('text', [4]),
  ('one', '04'),
  ('text', [5, 6]),
  ('pair-fit', '09', '06'),
  ('text', [7, 8]),
  ('pair-fit', '01', '05'),
  ('text', [9, 10, 11, 12]),
  ('pair-fit', '08', '10'),
 ],
 # 01_ は縦長なので、一番上は横長の 02
 'sugary-imaizumi': [
  ('hero', '02'),
  ('text', [0]),
  ('pair-fit', '01', '12'),
  ('text', [1]),
  ('one', '06'),
  ('text', [2]),
  ('pair-fit', '11', '18'),
  ('one', '07'),
  ('pair-fit', '13', '08'),
  ('text', [3]),
  ('one', '05'),
  ('pair-fit', '09', '10'),
  ('one', '04'),
  ('text', [4]),
  ('pair-fit', '15', '16'),
  ('one', '03'),
  ('pair-fit', '14', '17'),
 ],
 'table-room': [
  ('hero', '01'),
  ('text', [0]),
  ('pair-fit', '02', '03'),
  ('one', '15'),
  ('pair-fit', '04', '20'),
  ('one', '12'),
  ('pair-fit', '10', '19'),
  ('pair-fit', '17', '18'),
  ('one', '09'),
  ('pair-fit', '07', '06'),
  ('one', '13'),
  ('pair-fit', '21', '22'),
  ('one', '08'),
  ('pair-fit', '11', '16'),
  ('pair-fit', '05', '14'),
 ],
 # 01_ は 03 と同じ写真（切り取り違い）なので、一番上は 03
 'patisserie-minimal': [
  ('hero', 'patisserie-minimal-03'),
  ('text', [0, 1]),
  ('one', 'patisserie-minimal-04'),
  ('text', [2, 3]),
  ('one', 'patisserie-minimal-07'),
  ('text', [4]),
  ('one', 'patisserie-minimal-09'),
  ('pair-fit', 'patisserie-minimal-08', 'patisserie-minimal-11'),
  ('text', [5, 6]),
  ('one', 'patisserie-minimal-06'),
  ('pair-fit', 'patisserie-minimal-13', 'patisserie-minimal-14'),
  ('one', 'patisserie-minimal-16'),
  ('text', [7]),
  ('one', 'patisserie-minimal-10'),
  ('pair-fit', 'patisserie-minimal-05', 'patisserie-minimal-12'),
  ('pair-fit', 'patisserie-minimal-02', 'patisserie-minimal-15'),
 ],
 'luzesombra-hq': [
  ('hero', '01'),
  ('text', [0]),
  ('one', '02'),
  ('text', [1]),
  ('one', '03'),
  ('text', [2]),
  ('one', '08'),
  ('pair-fit', '07', '09'),
  ('pair-fit', '18', '19'),
  ('one', '13'),
  ('text', [3]),
  ('pair-fit', '04', '15'),
  ('text', [4]),
  ('one', '06'),
  ('pair-fit', '10', '14'),
  ('text', [5]),
  ('pair-fit', '12', '05'),
  ('one', '11'),
  ('pair-fit', '16', '17'),
 ],
 # 01_ は縦長なので、一番上は森の中の小道の 02（07 はほかの設計者の建物が大きく写るので途中に置く。2026-12-30）。
 # 08_ は 01_ と同じ写真なので出さない
 'nkhc-landscape': [
  ('hero', 'nkhc-landscape-02'),
  ('text', [0, 1]),
  ('pair-fit', '01', 'nkhc-landscape-03'),
  ('text', [2, 3, 4, 5]),
  ('pair-fit', 'nkhc-landscape-04', 'nkhc-landscape-05'),
  ('one', 'nkhc-landscape-06'),
  ('text', [6, 7]),
  ('one', 'nkhc-landscape-07'),
  ('text', [8]),
 ],
 # 11_ は 01_ と同じ写真なので出さない
 'circle-photo-studio': [
  ('hero', '01'),
  ('text', [0]),
  ('one', '02'),
  ('text', [1]),
  ('pair-fit', '08', '06'),
  ('pair-fit', '07', '04'),
  ('text', [2]),
  ('one', '03'),
  ('text', [3]),
  ('pair-fit', '10', '09'),
  ('one', '05'),
  ('text', [4, 5]),
  ('one', '14'),
  ('pair-fit', '12', '13'),
  ('text', [6]),
  ('pair-fit', '17', '18'),
  ('pair-fit', '15', '16'),
 ],
 # 01 は縦長なので、一番上は横長の 03
 'office-in-komazawa': [
  ('hero', 'office-in-komazawa-03'),
  ('text', [0]),
  ('pair-fit', 'office-in-komazawa-06', 'office-in-komazawa-02'),
  ('text', [1, 2]),
  ('one', 'office-in-komazawa-04'),
  ('pair-fit', 'office-in-komazawa-01', 'office-in-komazawa-05'),
  ('pair-fit', 'office-in-komazawa-08', 'office-in-komazawa-07'),
  ('one', 'office-in-komazawa-09'),
 ],
 # 13_ は 01 と同じ写真なので出さない
 'kuppography-okinawa': [
  ('hero', 'kuppography-okinawa-01'),
  ('text', [0]),
  ('one', 'kuppography-okinawa-02'),
  ('text', [1]),
  ('one', 'kuppography-okinawa-06'),
  ('pair-fit', 'kuppography-okinawa-08', 'kuppography-okinawa-19'),
  ('pair-fit', 'kuppography-okinawa-07', 'kuppography-okinawa-05'),
  ('text', [2]),
  ('pair-fit', 'kuppography-okinawa-04', 'kuppography-okinawa-03'),
  ('one', 'kuppography-okinawa-15'),
  ('pair-fit', 'kuppography-okinawa-14', 'kuppography-okinawa-09'),
  ('one', 'kuppography-okinawa-10'),
  ('pair-fit', 'kuppography-okinawa-12', 'kuppography-okinawa-18'),
  ('one', 'kuppography-okinawa-20'),
  ('pair-fit', 'kuppography-okinawa-17', 'kuppography-okinawa-16'),
  ('one', 'kuppography-okinawa-11'),
 ],
 # 07_ は 01 と同じ写真なので出さない
 'kuppography-komazawa': [
  ('hero', 'kuppography-komazawa-01'),
  ('text', [0]),
  ('one', '02'),
  ('text', [1]),
  ('one', 'kuppography-komazawa-06'),
  ('text', [2]),
  ('pair-fit', 'kuppography-komazawa-08', 'kuppography-komazawa-05'),
  ('text', [3]),
  ('one', 'kuppography-komazawa-04'),
  ('text', [4]),
  ('one', 'kuppography-komazawa-03'),
  ('text', [5]),
  ('one', 'kuppography-komazawa-09'),
  ('pair-fit', 'kuppography-komazawa-12', 'kuppography-komazawa-10'),
  ('text', [6]),
  ('pair-fit', 'kuppography-komazawa-13', 'kuppography-komazawa-11'),
 ],
 # 01_ は縦長なので、一番上は横長の 02
 'bistro-endroll': [
  ('hero', '02'),
  ('pair-fit', '01', '03'),
  ('one', '06'),
  ('pair-fit', '04', '05'),
  ('one', '08'),
  ('pair-fit', '10', '09'),
  ('one', '07'),
 ],
 # 01_ は縦長なので、一番上は横長の 03。05_ は 01_ と同じ写真なので出さない
 'rounded-dining-table': [
  ('hero', 'rounded-dining-table-03'),
  ('text', [0, 1]),
  ('pair-fit', '01', 'rounded-dining-table-04'),
  ('one', 'rounded-dining-table-02'),
 ],
 # 02_ は 01 と同じ写真なので出さない
 '108': [
  ('hero', '108-01'),
  ('text', [0]),
  ('one', '108-03'),
  ('pair-fit', '108-04', '108-05'),
 ],
}

# 「使った素材」の欄。写真はこの建物の竣工写真から切り抜いたものだけ（メーカーやネットの画像は使わない）。
#   photo: 元の写真の番号（押すとその写真へ飛ぶ）
#   crop:  切り抜く範囲（元写真の幅・高さに対する割合 左, 上, 右, 下）
#   file:  （あるときだけ）切り抜き済みの絵。assets_src/materials/<slug>/ に置いた物をそのまま使う（crop は書かない）
#   credit:（あるときだけ）その絵だけ撮った人が違うときの名前。絵の下と、ページのクレジットの「写真」の次に出る
#   素材名は元の資料（最終の見積書・仕上表）に書いてある言葉どおり。推測で足さない。見つからない素材は載せない
#   （どの資料の何ページ・何行から取ったかは、リポジトリの外の報告に残す。公開リポジトリなので見積の中身は書かない）
# 出す・出さないは事例ごとに MATERIALS_SHOW で決める（書いていない事例は出さない）。
# 出さない事例は、欄も切り抜き画像も書き出さない（公開リポジトリに載せないため）。
# プレビューで全部出すとき: ADP_SHOW_MATERIALS=1 python3 build.py
MATERIALS_PREVIEW_ALL = os.environ.get('ADP_SHOW_MATERIALS') == '1'
MATERIALS_SHOW = {
 'kitakamakura': True,            # 2026-12-21 裕貴「出す」
 'renovation-of-new-wild': True,  # 2027-01-01 裕貴「公開OK」
 'sugary-hankyu': True,           # 2027-01-01 裕貴「公開OK」
 'patisserie-minimal': True,      # 2027-01-01 裕貴「公開OK」
 'tani-house': True,              # 2027-01-01 裕貴「公開OK」
 'bus-stop-nagaya': True,         # 2027-01-01 裕貴「公開OK」
 'new-case-study-house': True,    # 2027-01-01 裕貴「公開OK」
 'kuppography-takanawa': True,    # 2027-01-01 裕貴「公開OK」
 'kuppography-komazawa': True,    # 2027-01-01 裕貴「公開OK」
 'kuppography-okinawa': True,     # 2027-01-01 裕貴「公開OK」
 'sugary-imaizumi': True,         # 2027-01-01 裕貴「公開OK」
 'renovation-for-green': True,    # 2027-01-01 裕貴「公開OK」
 'backyard-in-field': True,       # 2027-01-01 裕貴「公開OK」
 'luzesombra-hq': True,           # 2027-01-01 裕貴「公開OK」
 'nkhc-landscape': True,          # 2027-01-01 裕貴「公開OK」
}
def show_materials(slug):
    return slug in MATERIALS and (MATERIALS_PREVIEW_ALL or MATERIALS_SHOW.get(slug, False))
MATERIALS_LEAD = '写真は、この建物の竣工写真から切り抜いたもの。光の当たり方で色の見え方は変わります。'
# 竣工写真でない写真が混ざる事例だけ、欄の頭の文を差し替える
MATERIALS_LEADS = {
 'luzesombra-hq': '写真は、この建物で撮った写真から切り抜いたもの。光の当たり方で色の見え方は変わります。',
 'kuppography-takanawa': '写真は、この建物で撮った写真から切り抜いたもの。光の当たり方で色の見え方は変わります。',
}
MATERIALS = {
 'kitakamakura': [
  {'part': '床（住まい）', 'name': '屋久島地杉フロア 節あり', 'finish': 'オイル塗装', 'photo': '14', 'crop': (0.7188, 0.7310, 0.9813, 0.9934)},
  {'part': '天井', 'name': '杉Jパネル t36', 'finish': '垂木を見せた木の天井', 'photo': '13', 'crop': (0.5500, 0.0188, 0.8500, 0.3189)},
  {'part': '床（スタジオ）', 'name': '土間コンクリート', 'finish': '金ゴテ仕上げ', 'photo': '13', 'crop': (0.3500, 0.6942, 0.6500, 0.9944)},
  {'part': '外壁', 'name': '杉板の鎧張り', 'finish': 'オイル塗装', 'photo': '04', 'crop': (0.3875, 0.5623, 0.6125, 0.7873)},
  {'part': 'キッチンの壁', 'name': 'タイル', 'finish': '', 'photo': '16', 'crop': (0.8375, 0.4124, 0.9938, 0.5689)},
 ],
 # 以下は2027-01-01に公開。素材名は元の資料・この事例の本文・裕貴の言葉どおり
 'renovation-of-new-wild': [
  {'part': '床（広間）', 'name': 'バーチパーケットフローリング 300×300（望造）', 'finish': 'クリア艶消し', 'photo': 'renovation-of-new-wild-11', 'crop': (0.6000, 0.7300, 0.9200, 0.9967)},
  {'part': '壁', 'name': 'ロシアンバーチ 耐水合板', 'finish': '', 'photo': 'renovation-of-new-wild-20', 'crop': (0.1000, 0.0600, 0.7000, 0.3800)},
  {'part': '天井（広間）', 'name': 'ロシアンバーチ 耐水合板 t6.5', 'finish': '', 'photo': 'renovation-of-new-wild-19', 'crop': (0.4500, 0.0900, 0.9500, 0.3567)},
  {'part': '床（個室）', 'name': 'タイルカーペット Spoken Tile Script', 'finish': '', 'photo': 'renovation-of-new-wild-07', 'crop': (0.2200, 0.7500, 0.5000, 0.9833)},
  {'part': '床（台所）', 'name': 'コルクタイル（サンゲツ）t4', 'finish': '', 'photo': 'renovation-of-new-wild-03', 'crop': (0.6450, 0.8650, 0.8030, 0.9967)},
 ],
 'sugary-hankyu': [
  {'part': '壁', 'name': 'ヘイムスペイント', 'finish': '', 'photo': '05', 'crop': (0.1000, 0.2500, 0.9000, 0.6054)},
  {'part': 'テーブルの天板', 'name': '欅 一枚板', 'finish': '', 'photo': '07', 'crop': (0.3600, 0.3600, 0.7000, 0.7000)},
  {'part': '床', 'name': '長尺シート ML-5801（田島ルーフィング）', 'finish': '', 'photo': '03', 'crop': (0.0200, 0.8100, 0.4200, 0.9877)},
  {'part': 'キッチンの吊り棚', 'name': 'ダイノックシート', 'finish': '', 'photo': '04', 'crop': (0.4500, 0.2350, 0.8300, 0.4038)},
 ],
 'patisserie-minimal': [
  {'part': 'ファサード', 'name': 'パンチングメタル', 'finish': '', 'photo': 'patisserie-minimal-11', 'crop': (0.3600, 0.5650, 0.7800, 0.9849)},
  {'part': '壁（店内）', 'name': 'RC壁', 'finish': 'クリア塗装', 'photo': 'patisserie-minimal-09', 'crop': (0.0100, 0.3600, 0.2300, 0.5799)},
  {'part': '床', 'name': '防塵クリア塗装', 'finish': '', 'photo': 'patisserie-minimal-07', 'crop': (0.1450, 0.7900, 0.3100, 0.9549)},
  {'part': '外のベンチ', 'name': 'モザイクタイル', 'finish': '', 'photo': 'patisserie-minimal-05', 'crop': (0.4600, 0.4100, 0.6500, 0.5999)},
 ],
 'tani-house': [
  {'part': '外壁', 'name': '無塗装サイディング t14', 'finish': 'ヘイムスペイント', 'photo': 'tani-house-03', 'crop': (0.0100, 0.7950, 0.2200, 0.9511)},
  {'part': '床（リビング）', 'name': 'メープル多層', 'finish': '', 'photo': 'tani-house-06', 'crop': (0.0200, 0.7400, 0.5700, 0.9845)},
  {'part': '床（廊下）', 'name': '桧フローリング t15 節あり', 'finish': '', 'photo': 'tani-house-12', 'crop': (0.1500, 0.7900, 0.5900, 0.9856)},
  {'part': '床（和室）', 'name': '畳', 'finish': '', 'photo': 'tani-house-11', 'crop': (0.4000, 0.7600, 0.6000, 0.9970)},
 ],
 'bus-stop-nagaya': [
  {'part': '外壁（ベージュの面）', 'name': 'キクスイ グラストウォール', 'finish': '菊水化学工業', 'photo': '04', 'crop': (0.7070, 0.2550, 0.9450, 0.3608)},
  {'part': '外壁・屋根', 'name': 'ガルバリウム鋼板 縦ハゼ葺き', 'finish': '', 'photo': '22', 'crop': (0.0000, 0.2200, 0.2600, 0.3356)},
  {'part': '床（賃貸の住戸）', 'name': '名樹木トーン ニレ t12（EIDAI）', 'finish': '', 'photo': '11', 'crop': (0.3000, 0.6800, 0.6000, 0.9799)},
 ],
 'new-case-study-house': [
  {'part': '外壁', 'name': 'ガルバリウム鋼板 小波', 'finish': '', 'photo': '01', 'crop': (0.5500, 0.2000, 0.9500, 0.5999)},
  {'part': '外壁', 'name': 'ポリカーボネート 小波', 'finish': '', 'photo': '03', 'crop': (0.4450, 0.1850, 0.6050, 0.3450)},
  {'part': '床', 'name': 'コルク', 'finish': '', 'photo': '12', 'crop': (0.0500, 0.7700, 0.5000, 0.9701)},
  {'part': 'キャットウォークの床', 'name': '木材 30×40', 'finish': '', 'photo': '11', 'crop': (0.3800, 0.0200, 0.8300, 0.2201)},
  {'part': '壁（室内）', 'name': '石膏ボード', 'finish': 'パテ仕上げ', 'photo': '06', 'crop': (0.7200, 0.4000, 0.9800, 0.6599)},
 ],
 'kuppography-takanawa': [
  {'part': '床（エントランス）', 'name': 'ピンコロスライス 52PC-GK（国代耐火工業所）', 'finish': '', 'photo': '10', 'crop': (0.4700, 0.8400, 0.8100, 0.9912)},
  {'part': '床（通り沿い）', 'name': '磁器質タイル ファインストーングレー BGC13G6（アドヴァン）', 'finish': '', 'photo': '02', 'crop': (0.7000, 0.7350, 0.8600, 0.8950)},
  {'part': '床（スタジオ）', 'name': 'モルタル 金ゴテ仕上げ', 'finish': 'クリア塗装', 'photo': '05', 'crop': (0.5000, 0.7600, 0.7400, 0.9999)},
  {'part': '床（窓際の通路）', 'name': 'モルタル金ゴテ押さえ', 'finish': '研磨', 'photo': '11', 'file': 'floor-passage.jpg', 'credit': 'a.d.p', 'credit_label': '通路の床'},
  {'part': '壁（撮影スペース）', 'name': 'ヘイムスペイント', 'finish': '', 'photo': '04', 'crop': (0.5000, 0.4200, 0.9200, 0.8399)},
  {'part': 'サイン', 'name': 'ステンレス切り文字', 'finish': '', 'photo': '02', 'crop': (0.1700, 0.3600, 0.3900, 0.5799)},
 ],
 'kuppography-komazawa': [
  {'part': '床（カフェ）', 'name': 'モザイクタイル', 'finish': '', 'photo': 'kuppography-komazawa-04', 'crop': (0.5800, 0.7000, 0.8400, 0.9602)},
  {'part': '外壁（小さいスタジオ）', 'name': 'モルタル', 'finish': '', 'photo': 'kuppography-komazawa-04', 'crop': (0.7100, 0.4100, 0.8800, 0.5801)},
  {'part': '床（オフィス）', 'name': 'フローリング', 'finish': '', 'photo': 'kuppography-komazawa-09', 'crop': (0.2200, 0.7700, 0.4400, 0.9899)},
  {'part': '壁（小さいスタジオ）', 'name': 'ヘイムスペイント', 'finish': '', 'photo': 'kuppography-komazawa-06', 'crop': (0.0500, 0.3800, 0.3300, 0.6599)},
 ],
 'kuppography-okinawa': [
  {'part': '壁', 'name': 'オリジナル特殊塗装', 'finish': '', 'photo': 'kuppography-okinawa-18', 'crop': (0.3300, 0.3300, 0.6000, 0.5999)},
  {'part': '壁・床（白い部屋）', 'name': 'オリジナル特殊塗装', 'finish': '', 'photo': 'kuppography-okinawa-01', 'file': 'white-room.jpg'},
  {'part': '床', 'name': 'ラスティアンバーオーク（ニッシンイクス）', 'finish': '', 'photo': 'kuppography-okinawa-17', 'crop': (0.3800, 0.8380, 0.7400, 0.9980)},
  {'part': '扉', 'name': 'タモ突板フラッシュ', 'finish': 'ルビオモノコート仕上げ', 'photo': 'kuppography-okinawa-17', 'crop': (0.6400, 0.3600, 0.9300, 0.4889)},
  {'part': '丸いソファ', 'name': 'ファブリック張り', 'finish': '', 'photo': 'kuppography-okinawa-09', 'crop': (0.4200, 0.7750, 0.8600, 0.9702)},
 ],
 'sugary-imaizumi': [
  {'part': 'テーブルの天板', 'name': 'ビールストン 研ぎ出し', 'finish': '', 'photo': '18', 'crop': (0.4000, 0.4950, 0.8200, 0.6816)},
  {'part': '壁・天井', 'name': 'ヘイムスペイント', 'finish': '', 'photo': '14', 'crop': (0.3000, 0.0800, 0.6500, 0.2355)},
  {'part': 'カウンター', 'name': 'マホガニー突き板', 'finish': '', 'photo': '05', 'crop': (0.1800, 0.7350, 0.4400, 0.9939)},
  {'part': '壁の角材', 'name': '杉 □15', 'finish': '', 'photo': '07', 'crop': (0.3500, 0.1300, 0.6300, 0.4167)},
  {'part': '床', 'name': '既設床', 'finish': '防塵塗装', 'photo': '10', 'crop': (0.5000, 0.8200, 0.9000, 0.9977)},
 ],
 'renovation-for-green': [
  {'part': '床（リビング）', 'name': 'フローリング ウバン t15', 'finish': 'クリア塗装', 'photo': 'renovation-for-green-12', 'crop': (0.0200, 0.7350, 0.2700, 0.9849)},
  {'part': '造作家具', 'name': 'ラワンベニヤ', 'finish': 'クリア塗装', 'photo': 'renovation-for-green-06', 'crop': (0.6300, 0.3750, 0.8900, 0.4906)},
  {'part': '壁', 'name': 'ヘイムスペイント Sand 特注色', 'finish': '', 'photo': 'renovation-for-green-09', 'crop': (0.1100, 0.0750, 0.3700, 0.1906)},
 ],
 'backyard-in-field': [
  {'part': '壁と扉', 'name': '木ルーバー', 'finish': '', 'photo': 'backyard-15', 'crop': (0.3600, 0.2100, 0.6000, 0.4233)},
  {'part': '屋根', 'name': '小波板金', 'finish': '', 'photo': 'backyard-18', 'crop': (0.6600, 0.1650, 0.9800, 0.3250)},
  {'part': '屋根（道路側）', 'name': '半透明のテント', 'finish': '', 'photo': 'backyard-09', 'crop': (0.0000, 0.0300, 0.4000, 0.2433)},
  {'part': '方杖', 'name': '米松 30×105', 'finish': '', 'photo': 'backyard-08', 'crop': (0.2000, 0.4400, 0.6500, 0.6800)},
  {'part': '内壁', 'name': 'ラーチ合板 t9', 'finish': '', 'photo': 'backyard-11', 'crop': (0.7900, 0.3500, 0.9700, 0.5100)},
 ],
 'luzesombra-hq': [
  {'part': '床（カフェ）', 'name': '割りタイルのモザイク張り', 'finish': '', 'photo': '10', 'crop': (0.4500, 0.1200, 0.9500, 0.6200)},
  {'part': 'カフェカウンターの天板', 'name': 'テラゾー', 'finish': '', 'photo': '06', 'file': 'counter-terrazzo.jpg', 'credit': 'a.d.p'},
  {'part': '天井', 'name': '垂木のルーバー', 'finish': '', 'photo': '04', 'crop': (0.3000, 0.0400, 0.6200, 0.3599)},
  {'part': '床（一段上がった所）', 'name': 'オークフローリング', 'finish': '', 'photo': '04', 'crop': (0.4200, 0.6850, 0.5800, 0.8450)},
  {'part': '床（店舗）', 'name': 'クリア塗装', 'finish': '', 'photo': '03', 'crop': (0.4200, 0.7200, 0.6200, 0.9199)},
 ],
 'nkhc-landscape': [
  {'part': '看板', 'name': 'モルタルテラゾー', 'finish': 'ガラスの断片とアクリル', 'photo': 'nkhc-landscape-04', 'crop': (0.1200, 0.7110, 0.4400, 0.8533)},
  {'part': '照明のシェード', 'name': 'モルタルテラゾー', 'finish': 'ガラスの断片', 'photo': 'nkhc-landscape-06', 'crop': (0.4700, 0.5800, 0.7200, 0.8296)},
  {'part': '歩道', 'name': 'WRC 2×6材', 'finish': 'クリア塗装', 'photo': 'nkhc-landscape-07', 'crop': (0.3500, 0.8100, 0.5300, 0.9899)},
  {'part': '広場と階段', 'name': '砂利敷き', 'finish': '', 'photo': 'nkhc-landscape-07', 'crop': (0.0300, 0.7800, 0.2300, 0.9799)},
 ],
}

# 末尾の「関連する事例」（見出し, [slug, ...]）。書いていない事例は出さない
RELATED = {
 'kitakamakura': ('ほかの住まいの仕事', ['renovation-of-new-wild', 'tani-house']),
 'backyard-in-field': ('ほかの設計施工の仕事', ['kitakamakura', 'renovation-of-new-wild']),
}

# 事例ページへの追記ブロック（施主の声・掲載記事など。本文と写真の間に入る）
PROJECT_EXTRAS = {
 'renovation-of-new-wild': '''<aside class="press">
<h2>この住まいが記事になりました</h2>
<p>ご入居後、施主ご自身がリノベーションの進め方とその後の暮らしをSUUMOジャーナルで語ってくださいました。</p>
<p><a href="https://suumo.jp/journal/2024/01/16/200044/" target="_blank" rel="noopener">「要求定義」から自宅リノベを始めてみた。建築家とアイデアふくらみ想像以上の仕上がりに！（SUUMOジャーナル）→</a></p>
</aside>''',
}

NAV = '''<header class="site-header">
  <a class="logo" href="{root}index.html">a.d.p</a>
  <nav>
    <a href="{root}about.html">About</a>
    <a href="{root}work/index.html">Work</a>
    <a href="{root}flow.html">Flow</a>
    <a href="{root}recruit.html">Recruit</a>
    <a class="cta-btn" href="{root}contact.html" aria-label="ご相談・お問い合わせ"><svg class="mail-icon" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="2.5" y="4.5" width="19" height="15" rx="1.5"/><path d="M3 6.5l9 7 9-7"/></svg><span class="cta-text">ご相談・お問い合わせ</span></a>
  </nav>
</header>'''

FOOTER = '''<section class="cta-section">
  <h2>建築・内装の設計のご相談を承っています</h2>
  <p>「まだ計画が固まっていない」「土地探しの段階」でも構いません。<br>設計・監理は全国各地に対応、首都圏では小規模な施工もお受けしています。<br>まずはお気軽にご相談ください。</p>
  <a class="cta-btn large" href="{root}contact.html">ご相談・お問い合わせ →</a>
</section>
<footer class="site-footer">
  <p>一級建築士事務所 a.d.p ｜ 株式会社a.d.p</p>
  <p>TOKYO OFFICE：東京都目黒区青葉台3-18-10 401</p>
  <p>一級建築士事務所 神奈川県知事登録 第18366号 ／ 建設業許可 神奈川県知事許可（般-6）第92224号</p>
  <p><a href="https://www.instagram.com/anhelo_de_plantas/" target="_blank" rel="noopener">Instagram</a>　<a href="{root}privacy.html">プライバシーポリシー</a></p>
  <p class="copy">© a.d.p</p>
</footer>'''

BASE_URL = 'https://www.adp-ad.jp'
OG_DEFAULT = ['/']  # buildの序盤でヒーロー画像パスに差し替える

# Google Analytics 4 測定ID（空文字なら計測タグを出力しない）
GA_MEASUREMENT_ID = 'G-GV2X6LVGXT'

def ga_snippet():
    if not GA_MEASUREMENT_ID:
        return ''
    return f'''<script async src="https://www.googletagmanager.com/gtag/js?id={GA_MEASUREMENT_ID}"></script>
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){{dataLayer.push(arguments);}}
gtag('js', new Date());
gtag('config', '{GA_MEASUREMENT_ID}');
</script>'''

JSONLD = '''<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "ProfessionalService",
 "name": "一級建築士事務所 a.d.p",
 "alternateName": "株式会社a.d.p",
 "url": "https://www.adp-ad.jp/",
 "founder": {"@type": "Person", "name": "坂田裕貴", "jobTitle": "一級建築士"},
 "address": {"@type": "PostalAddress", "addressRegion": "東京都", "addressLocality": "目黒区", "streetAddress": "青葉台3-18-10 401"},
 "sameAs": ["https://www.instagram.com/anhelo_de_plantas/"],
 "description": "建築・内装の設計・監理を全国で行う一級建築士事務所。首都圏では小規模施工も。"
}
</script>'''

def page(title, body, root='', desc='一級建築士事務所 a.d.p ─ 建築・内装の設計・監理を全国で、首都圏では小規模施工も。横浜・東京を拠点に活動。', path='', og_image=None):
    canonical = f'{BASE_URL}/{path}'
    og = og_image or OG_DEFAULT[0]
    return f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{BASE_URL}{og}">
<meta property="og:site_name" content="a.d.p">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{root}assets/style.css">
{JSONLD}
{ga_snippet()}
</head>
<body>
{NAV.format(root=root)}
<main>
{body}
</main>
{FOOTER.format(root=root)}
</body>
</html>'''

PORTRAIT_SRC = os.path.join(BASE, 'assets_src', 'profile', 'portrait.jpg')

def build_portrait():
    """代表ポートレート（assets_src/profile/portrait.jpg）からWeb用2種を生成。
    横長版=About用 / 正方形版=トップ署名用。写真が無ければ両方Noneを返す。"""
    if not os.path.exists(PORTRAIT_SRC):
        return None, None
    from PIL import Image, ImageOps
    dstdir = os.path.join(SITE, 'assets', 'img', 'profile')
    os.makedirs(dstdir, exist_ok=True)
    im = ImageOps.exif_transpose(Image.open(PORTRAIT_SRC)).convert('RGB')
    w, h = im.size
    cx = int(w * 0.52)  # 顔がわずかに右寄りのため中心を調整
    # About用: 縦は元のまま（クロップしない）、横だけ人物中心に切って表示幅をテキスト1行に合わせる。
    # 表示アスペクト比 = ポジション文の幅468 : 現在の表示高さ296（＝縦は今の見た目のまま）
    aw = min(w, round(h * 468 / 296))
    aleft = max(0, min(w - aw, cx - aw // 2))
    wide = im.crop((aleft, 0, aleft + aw, h))
    wide.thumbnail((1600, 1600), Image.LANCZOS)
    wide.save(os.path.join(dstdir, 'portrait.jpg'), 'JPEG', quality=82, optimize=True, progressive=True)
    side = min(w, h)
    left = max(0, min(w - side, cx - side // 2))
    sq = im.crop((left, 0, left + side, side)).resize((480, 480), Image.LANCZOS)
    sq.save(os.path.join(dstdir, 'portrait_sq.jpg'), 'JPEG', quality=85, optimize=True)
    return 'assets/img/profile/portrait.jpg', 'assets/img/profile/portrait_sq.jpg'

def copy_images(old_key, new_key):
    # 今までの写真（01_migration）と assets_src/work/<slug>/（00_inboxから最適化して配置）を合わせて読む。
    # 新規事例は後者だけ。同じ名前の写真が両方にあれば assets_src を使う
    olddir = os.path.join(MIG, 'images_web', old_key)
    if not os.path.isdir(olddir):
        olddir = os.path.join(MIG, 'images', old_key)
    srcs = {}
    for d in (olddir, os.path.join(BASE, 'assets_src', 'work', new_key)):
        if os.path.isdir(d):
            srcs.update({f: os.path.join(d, f) for f in os.listdir(d)
                         if d != olddir or f.startswith(OLD_PHOTO_PREFIXES.get(new_key, ''))})
    dstdir = os.path.join(SITE, 'assets', 'img', new_key)
    files = sorted(srcs)
    if files:
        os.makedirs(dstdir, exist_ok=True)
    for f in files:
        if not os.path.exists(os.path.join(dstdir, f)):
            shutil.copy2(srcs[f], os.path.join(dstdir, f))
    return files

SKIP_PARAS = {'anhelo de plantas', 'Made with Squarespace',
              # 旧サイトの英語プレースホルダー（施主向けに意味がないので非表示）
              'Text content coming soon.',
              'Text coming soon. Construction photos until final photos are ready.'}
REPLACE_TEXT = {
    '目黒区青葉台3-18-10 CASA青葉台 401': '東京都目黒区青葉台3-18-10 401',
    'TOKYO OFFICE  :': 'TOKYO OFFICE :',
    '建築家／一級建築士　国土交通大臣登録 第372820号': '建築家／一級建築士',
}

def paragraphs(texts, skip_exact=(), skip_prefixes=()):
    out = []
    for t in texts:
        for para in t.split('\n\n'):
            para = para.strip()
            for old, new in REPLACE_TEXT.items():
                para = para.replace(old, new)
            # 所在地は都道府県までの表記に統一（事務所住所はハードコードなので影響なし）
            para = re.sub(r'^(所在地[：:]\s*)([^都道府県]*?[都道府県]).*$', r'\1\2', para, flags=re.M)
            para = re.sub(r'^(Location:\s*).*?,\s*(\S+)\s*$', r'\1\2', para, flags=re.M)
            if (para and para not in SKIP_PARAS and para not in skip_exact
                    and not any(para.startswith(p) for p in skip_prefixes)):
                if para.startswith('# '):  # 小見出し
                    out.append('<h2>' + html.escape(para[2:]) + '</h2>')
                else:
                    out.append('<p>' + html.escape(para).replace('\n', '<br>') + '</p>')
    return '\n'.join(out)

# ---- 生成開始 ----
if os.path.isdir(SITE):
    shutil.rmtree(SITE)
os.makedirs(os.path.join(SITE, 'assets', 'img'), exist_ok=True)
os.makedirs(os.path.join(SITE, 'work'), exist_ok=True)

shutil.copy2(os.path.join(BASE, 'style.css'), os.path.join(SITE, 'assets', 'style.css'))
shutil.copy2(os.path.join(BASE, 'favicon.svg'), os.path.join(SITE, 'assets', 'favicon.svg'))

# OGP既定画像＝トップのヒーロー画像
_home_files = copy_images('home', 'home')
if _home_files:
    OG_DEFAULT[0] = f'/assets/img/home/{_home_files[0]}'

# 代表ポートレート（無ければ両方None＝写真なしで生成される）
portrait_wide, portrait_sq = build_portrait()

# --- プロジェクトページ ---
def image_srcdir(old_key, new_key, name=None):
    """copy_images と同じ順で、元の写真のフォルダを返す。name を渡すと、その写真があるフォルダを返す"""
    for d in (os.path.join(BASE, 'assets_src', 'work', new_key),
              os.path.join(MIG, 'images_web', old_key),
              os.path.join(MIG, 'images', old_key)):
        if os.path.isdir(d) and (name is None or os.path.exists(os.path.join(d, name))):
            return d
    return None

def photo_file(files, num):
    """写真の番号（'05'）から、ファイル名（05__ADA6827.jpg）を引く"""
    for f in files:
        if f.startswith(num + '__') or f.startswith(num + '_') or f.split('.')[0] == num:
            return f
    raise KeyError(f'写真 {num} が見つからない: {files}')

def photo_id(num):
    return f'photo-{num}'

def build_materials(slug, old_key, files):
    """MATERIALS[slug] から素材の欄をつくる。切り抜きはギャラリーと別のフォルダへ書き出す"""
    if not show_materials(slug):
        return ''
    from PIL import Image, ImageOps
    dstdir = os.path.join(SITE, 'assets', 'img', 'materials', slug)
    os.makedirs(dstdir, exist_ok=True)
    items = []
    for i, m in enumerate(MATERIALS[slug], 1):
        name = f'{i:02d}.jpg'
        if m.get('file'):  # 切り抜き済みの絵は、そのまま写す
            shutil.copy2(os.path.join(BASE, 'assets_src', 'materials', slug, m['file']), os.path.join(dstdir, name))
        else:
            src = photo_file(files, m['photo'])
            im = ImageOps.exif_transpose(Image.open(os.path.join(image_srcdir(old_key, slug, src), src))).convert('RGB')
            w, h = im.size
            l, t, r, b = m['crop']
            crop = im.crop((round(l * w), round(t * h), round(r * w), round(b * h)))
            crop.save(os.path.join(dstdir, name), 'JPEG', quality=85, optimize=True)
        alt = f"{m['part']} {m['name']}"
        items.append(
            f'<a href="#{photo_id(m["photo"].removeprefix(slug + "-"))}"><img src="../assets/img/materials/{slug}/{name}" alt="{html.escape(alt)}" loading="lazy">'
            f'<span class="part">{html.escape(m["part"])}</span><span class="name">{html.escape(m["name"])}</span>'
            + (f'<span class="finish">{html.escape(m["finish"])}</span>' if m.get('finish') else '')
            + (f'<span class="finish">写真：{html.escape(m["credit"])}</span>' if m.get('credit') else '')
            + '</a>')
    return f'''<section class="materials">
<h2>使った素材</h2>
<p class="materials-lead">{html.escape(MATERIALS_LEADS.get(slug, MATERIALS_LEAD))}</p>
<div class="swatches">{''.join(items)}</div>
</section>'''

def material_credits(slug, credits):
    """撮った人が違う素材の絵があれば、クレジットの「写真：」の次に1行ずつ足す（素材の欄を出すときだけ）"""
    lines = ''.join(f'<p>写真（{html.escape(m.get("credit_label", m["name"]))}の切り抜き）：{html.escape(m["credit"])}</p>'
                    for m in MATERIALS.get(slug, []) if m.get('credit')) if show_materials(slug) else ''
    if not lines:
        return credits
    ends = [x.end() for x in re.finditer(r'<p>写真[：:].*?</p>', credits)]
    at = ends[-1] if ends else len(credits)
    return credits[:at] + lines + credits[at:]

# 関連する事例のサムネイル用に、先に全事例の写真をそろえる
_files_by_slug = {slug: copy_images(old_key, slug) for old_key, (slug, _t, _c) in PROJECTS.items()}
_info_by_slug = {slug: (t, c) for _o, (slug, t, c) in PROJECTS.items()}

def build_related(slug):
    if slug not in RELATED:
        return ''
    heading, slugs = RELATED[slug]
    cards = []
    for s in slugs:
        t, c = _info_by_slug[s]
        fs = _files_by_slug[s]
        thumb = THUMBNAILS.get(s) or (fs[0] if fs else '')
        cards.append(f'<a class="card" href="{s}.html"><img src="../assets/img/{s}/{thumb}" alt="{html.escape(t)}" loading="lazy"{thumb_style(s)}>'
                     f'<span>{html.escape(t)}</span><span class="cat-label">{CAT_LABELS[c]}</span></a>')
    return f'''<section class="related">
<h2>{html.escape(heading)}</h2>
<div class="related-grid">{''.join(cards)}</div>
</section>'''

def build_facts(slug):
    if slug not in PROJECT_FACTS:
        return ''
    spans = ''.join(f'<span><em>{html.escape(k)}</em>{html.escape(v)}</span>' for k, v in PROJECT_FACTS[slug])
    return f'<p class="facts">{spans}</p>'

work_cards = []
_work_thumbs = {}  # slug → (タイトル, 一覧のサムネイル)。トップの一番上の写真にも使う
for old_key, (slug, title, cat) in PROJECTS.items():
    files = _files_by_slug[slug]
    texts = [NEW_TEXTS[slug]] if slug in NEW_TEXTS else content.get(old_key, {}).get('texts', [])
    paras_html = paragraphs(texts, skip_exact={title}, skip_prefixes=OLD_TITLE_LINES.get(slug, ()))
    subtitle = f'<p class="subtitle">{html.escape(SUBTITLES[slug])}</p>' if slug in SUBTITLES else ''
    if slug in PHOTO_LAYOUT:
        # 新しい形：写真を本文の段落の間に入れる
        # PROJECT_INTROS がある事例は、その段落（<p>・<h2> 1行ずつ）を頭に足して、写真を間に入れられるようにする
        paras = [x for x in PROJECT_INTROS.get(slug, '').split('\n') if x] + (paras_html.split('\n') if paras_html else [])
        used, hero, flow = set(), '', []
        def fid(num):  # 'tani-house-03' も 'photo-03'（素材の欄からの飛び先と同じ名前）にする
            return photo_id(num[len(slug) + 1:] if num.startswith(slug + '-') else num)
        def fig(num):
            f = photo_file(files, num)
            return f'<figure id="{fid(num)}"><img src="../assets/img/{slug}/{f}" alt="{html.escape(title)}" loading="lazy"></figure>'
        for item in PHOTO_LAYOUT[slug]:
            kind = item[0]
            if kind == 'hero':
                f = photo_file(files, item[1])
                hero = f'<figure id="{fid(item[1])}" class="project-hero"><img src="../assets/img/{slug}/{f}" alt="{html.escape(title)}"></figure>'
            elif kind == 'text':
                used.update(item[1])
                flow.append('<div class="project-text">' + ''.join(paras[i] for i in item[1]) + '</div>')
            elif kind == 'one':
                flow.append(f'<div class="photo-one">{fig(item[1])}</div>')
            elif kind == 'pair':
                flow.append(f'<div class="photo-pair">{fig(item[1])}{fig(item[2])}</div>')
            elif kind == 'pair-fit':
                from PIL import Image
                cols = []
                for num in item[1:]:
                    with Image.open(os.path.join(SITE, 'assets', 'img', slug, photo_file(files, num))) as im:
                        cols.append(f'{im.width / im.height:.4f}fr')
                flow.append(f'<div class="photo-pair" style="--c:{" ".join(cols)}">{fig(item[1])}{fig(item[2])}</div>')
        credits = material_credits(slug, ''.join(p for i, p in enumerate(paras) if i not in used))
        body = f'''<article class="project project-story">
{hero}
<h1>{html.escape(title)}</h1>
{subtitle}
{build_facts(slug)}

{chr(10).join(flow)}
{build_materials(slug, old_key, files)}
{f'<div class="project-text credits">{credits}</div>' if credits else ''}
{PROJECT_EXTRAS.get(slug, '')}
{build_related(slug)}
<p class="backlink"><a href="index.html">← Work一覧へ戻る</a></p>
</article>'''
    else:
        # 素材の欄を出す事例だけ、写真に飛び先のidを付ける（ほかの事例のHTMLは変えない）
        _ids = {photo_file(files, m['photo']): photo_id(m['photo']) for m in MATERIALS.get(slug, [])} if show_materials(slug) else {}
        gallery = '\n'.join(
            f'<figure{f" id={chr(34)}{_ids[f]}{chr(34)}" if f in _ids else ""}><img src="../assets/img/{slug}/{f}" alt="{html.escape(title)}" loading="lazy"></figure>'
            for f in files)
        body = f'''<article class="project">
<h1>{html.escape(title)}</h1>
{subtitle}
{build_facts(slug) + chr(10) if slug in PROJECT_FACTS else ''}<div class="project-text">{PROJECT_INTROS.get(slug, "")}{material_credits(slug, paras_html)}</div>
{PROJECT_EXTRAS.get(slug, '')}
<div class="gallery">{gallery}</div>
{build_materials(slug, old_key, files) + chr(10) if show_materials(slug) else ''}{build_related(slug) + chr(10) if slug in RELATED else ''}<p class="backlink"><a href="index.html">← Work一覧へ戻る</a></p>
</article>'''
    thumb = THUMBNAILS.get(slug) or (files[0] if files else '')
    og = f'/assets/img/{slug}/{thumb}' if thumb else None
    with open(os.path.join(SITE, 'work', f'{slug}.html'), 'w') as f_:
        f_.write(page(f'{title} | a.d.p', body, root='../', path=f'work/{slug}.html', og_image=og))
    _work_thumbs[slug] = (title, thumb)
    work_cards.append((slug,
        f'<a class="card" data-cat="{cat}" href="{slug}.html"><img src="../assets/img/{slug}/{thumb}" alt="{html.escape(title)}" loading="lazy"{thumb_style(slug)}>'
        f'<span class="cat-label">{CAT_LABELS[cat]}</span><span class="title-label">{html.escape(title)}</span></a>'))

# --- Work一覧（全件1グリッド＋カテゴリフィルタ）---
# 並び順: WORK_ORDER に書いた事例を先頭に、その後は竣工の新しい順。
# 竣工順だけだと本文が未完成の新しい事例が最上位に来てしまうため、
# 「狙う仕事に近く、本文と写真が揃っている事例」を意図的に前に出す（2026-09-04変更）。
WORK_ORDER = [
 'renovation-of-new-wild',  # 住宅リノベ・設計施工・本文＋SUUMO記事。狙いの中心
 'tani-house',              # 戸建て新築・本文充実
 'bus-stop-nagaya',         # 最新（2025-12）・長屋新築・写真24枚
 'kitakamakura',            # 設計施工・神奈川
 'sugary-hankyu',           # 最新の店舗・本文あり
 'renovation-for-green',    # 団地リノベ・設計施工
]
_rank = {slug: i for i, slug in enumerate(WORK_ORDER)}
work_cards.sort(key=lambda x: (
    _rank.get(x[0], len(WORK_ORDER)),           # 指定順が先
    '' if x[0] in _rank else COMPLETION.get(x[0], '0000')  # 残りは竣工の新しい順
), reverse=False)
# 指定外は竣工の降順にしたいので、指定外だけ別途並べ替える
_fixed = [c for c in work_cards if c[0] in _rank]
_rest  = sorted([c for c in work_cards if c[0] not in _rank],
                key=lambda x: COMPLETION.get(x[0], '0000'), reverse=True)
work_order_slugs = [slug for slug, _ in (_fixed + _rest)]
work_cards = [html_ for _, html_ in (_fixed + _rest)]
FILTERS = [('all', 'すべて')] + list(CAT_LABELS.items())
filter_btns = ''.join(
    f'<button class="filter-btn{" active" if key == "all" else ""}" data-filter="{key}">{label}</button>'
    for key, label in FILTERS)
work_body = f'''<h1>Work</h1>
<div class="filters">{filter_btns}</div>
<div class="grid" id="work-grid">{''.join(work_cards)}</div>
<script>
document.querySelectorAll('.filter-btn').forEach(btn => btn.addEventListener('click', () => {{
  document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  const f = btn.dataset.filter;
  const grid = document.getElementById('work-grid');
  grid.classList.toggle('show-titles', f !== 'all');
  grid.querySelectorAll('.card').forEach(c => {{
    c.style.display = (f === 'all' || c.dataset.cat === f) ? '' : 'none';
  }});
}}));
</script>'''
with open(os.path.join(SITE, 'work', 'index.html'), 'w') as f_:
    f_.write(page('Work | a.d.p', work_body, root='../', path='work/index.html'))

# --- Home ---
# 役割分担: トップ=哲学文＋署名のみ。経歴・登録番号・住所ブロックはAboutに一本化（2026-07-07決定）
home_texts = [t for t in content.get('home', {}).get('texts', [])
              if not t.startswith('坂田') and not t.startswith('一級建築士事務所')]
home_files = copy_images('home', 'home')
# トップの一番上の写真：ページを開くたびに、アガベ＋Work一覧の全事例のサムネイルから1枚だけ出す（2026-12-21 裕貴）。
# 読み込むのは出す1枚だけ（スライド・自動の切り替えはしない）。事例を足せば自動で増える。
# 先頭のアガベは JavaScript が動かないとき・検索エンジン向け（OG画像は OG_DEFAULT で別）。
# 枠はPCで横長・スマホで縦長（3:4）。主役が切れる写真は HERO_POS に位置（object-position）を書く。
# 外す事例（slug: 理由）。戻すときはこの行を消すだけ
HERO_EXCLUDE = {
 'nkhc-landscape': '建物がほかの建築家の作品',
 'sugary-hankyu':  '裕貴が外すと決めた（2026-12-22）',
}
# 枠に合わせて切る位置（object-position）。書かない事例は真ん中。
# 文字1つ＝PCとスマホ同じ。(PC, スマホ) の2つ＝分ける（PCは横長の枠で上下が切れ、スマホは縦長の枠で左右が切れる）
HERO_POS = {
 'tani-house':           ('center 65%', 'center'),  # PCで少し下（2026-12-22 裕貴）
 'bus-stop-nagaya':      ('center 65%', 'center'),  # PCで少し下（2026-12-22 裕貴）
 'kuppography-takanawa': 'center 75%',              # PCで台が入る位置
 'sugary-imaizumi':      ('center 55%', 'center'),  # PCで少し下（2026-12-22 裕貴）
 'rounded-dining-table': ('center 85%', 'center'),  # PCでテーブルが写るように下（2026-12-22 裕貴）
 'bistro-endroll':       'center 60%',              # PCで看板が入る位置
}
def _hero_pos(slug):
    v = HERO_POS.get(slug, 'center')
    return v if isinstance(v, tuple) else (v, v)
_hero_list = [{'src': 'assets/img/home/' + home_files[0], 'pos': 'center', 'href': '', 'title': ''}] if home_files else []
for _slug in work_order_slugs:
    _t, _thumb = _work_thumbs[_slug]
    if not _thumb or (_slug in HERO_EXCLUDE and not os.environ.get('ADP_HERO_ALL')):
        continue  # ADP_HERO_ALL=1 python3 build.py で外したものも入れる（tools/hero_sheet.py の確認用・公開しない）
    _pc, _sp = _hero_pos(_slug)
    _hero_list.append({'src': f'assets/img/{_slug}/{_thumb}', 'pos': _pc, 'pos_sp': _sp,
                       'href': f'work/{_slug}.html', 'title': _t,
                       **({'out': HERO_EXCLUDE[_slug]} if _slug in HERO_EXCLUDE else {})})
hero_img = ''
if home_files and _hero_list:
    _h0 = _hero_list[0]
    hero_img = f'''<figure class="hero-fig"><script>
(function(){{var L={json.dumps(_hero_list, ensure_ascii=False)};
var h=L[Math.floor(Math.random()*L.length)],f=document.currentScript.parentNode;
var i=document.createElement('img');i.className='hero-img';i.src=h.src;i.alt=h.title||'anhelo de plantas';i.style.setProperty('--pos',h.pos);i.style.setProperty('--pos-sp',h.pos_sp||h.pos);f.appendChild(i);
if(h.href){{var c=document.createElement('figcaption'),a=document.createElement('a');a.href=h.href;a.textContent=h.title;c.appendChild(a);f.appendChild(c);}}}})();
</script><noscript><img class="hero-img" src="{_h0['src']}" alt="anhelo de plantas"></noscript></figure>'''
featured_cards = []
_by_slug = {slug: (old, t, c) for old, (slug, t, c) in PROJECTS.items()}
for slug in FEATURED:
    old, t, c = _by_slug[slug]
    fs = copy_images(old, slug)
    if fs:
        thumb = THUMBNAILS.get(slug) or fs[0]
        featured_cards.append(
            f'<a class="card" href="work/{slug}.html"><img src="assets/img/{slug}/{thumb}" alt="{html.escape(t)}" loading="lazy"{thumb_style(slug)}><span>{html.escape(t)}</span></a>')
home_body = f'''<section class="hero">
<h1>anhelo de plantas</h1>
<p class="tagline">a.d.pは、建築と内装の設計・監理を行う一級建築士事務所です。</p>
{hero_img}
</section>
<section class="philosophy">
{paragraphs(home_texts)}
{f'<div class="signature"><img src="{portrait_sq}" alt="代表 坂田裕貴" loading="lazy"><span>代表・一級建築士<br>坂田 裕貴</span></div>' if portrait_sq else ''}</section>
<section class="featured">
<h2>Selected Works</h2>
<div class="grid">{''.join(featured_cards)}</div>
<p class="more"><a href="work/index.html">すべての事例を見る →</a></p>
</section>'''
with open(os.path.join(SITE, 'index.html'), 'w') as f_:
    f_.write(page('a.d.p | 一級建築士事務所（横浜・東京）', home_body))

# --- About ---
# 役割分担: About=経歴・事務所概要・掲載メディアのみ。哲学文はトップに一本化（2026-07-07決定）
# 見た目は落ち着いた形を保つ（英語の小見出し＋日本語・細い線・余白・写真はカラーのまま。2026-12-21 裕貴）。
# くだけた欄（カード・写真の並び・呼びかけ）は足さない（2026-12-19 裕貴）
# 掲載のリンクはWebで確かめられたものだけ（2026-12-19 確認）。TECTURE MAGは事例の掲載ページが見つからずリンク無し
PUBLICATIONS = [
 ('商店建築', ''),
 ('カフェの設計学（学芸出版社）', ''),
 ('XXI（トルコ）', ''),
 ('TOKOSIE', ''),
 ('TECTURE MAG', ''),
 ('architecturephoto.net', 'https://architecturephoto.net/tag/%E5%9D%82%E7%94%B0%E8%A3%95%E8%B2%B4/'),
]
_pub_items = ''.join(
    f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(n)}<span>掲載ページ →</span></a></li>' if u
    else f'<li>{html.escape(n)}</li>'
    for n, u in PUBLICATIONS)
_portrait_img = f'<img src="{portrait_wide}" alt="代表 坂田裕貴" loading="lazy">' if portrait_wide else ''
about_body = f'''<div class="about">
<h1>About</h1>
<p class="position">a.d.pは、建築と内装の設計・監理を行う一級建築士事務所です。</p>
<section class="about-sec">
<h2 class="about-label">PROFILE<span>代表</span></h2>
<div class="about-profile{' has-portrait' if _portrait_img else ''}">
{_portrait_img}
<div class="profile">
<p class="profile-name">坂田 裕貴<span>Yuki Sakata</span></p>
<p class="profile-title">建築家／一級建築士</p>
<ul class="career">
<li><span>1986</span>福岡県生まれ</li>
<li><span>2006</span>ICS College of Arts</li>
<li><span>2009</span>設計事務所勤務</li>
<li><span>2011</span>フリーランス活動開始・HandiHouse project 共同創業</li>
<li><span>2018</span>株式会社 HandiHouse project 設立</li>
<li><span>2022</span>株式会社 a.d.p 設立</li>
</ul>
</div>
</div>
</section>
<section class="about-sec">
<h2 class="about-label">MEMBERS<span>メンバー</span></h2>
<ul class="members">
<li>高橋 万里江</li>
<li>安部 くる実</li>
<li>近森 麦人</li>
</ul>
</section>
<section class="about-sec">
<h2 class="about-label">OFFICE<span>事務所概要</span></h2>
<table class="office">
<tr><th>名称</th><td>一級建築士事務所 a.d.p（アデペ）／ 株式会社a.d.p</td></tr>
<tr><th>代表</th><td>坂田 裕貴（一級建築士 大臣登録第372820号）</td></tr>
<tr><th>業務</th><td>建築・内装の設計・監理（全国）<br>首都圏では小規模な施工も</td></tr>
<tr><th>所在地</th><td>TOKYO OFFICE：東京都目黒区青葉台3-18-10 401</td></tr>
<tr><th>登録</th><td>一級建築士事務所 神奈川県知事登録 第18366号</td></tr>
<tr><th>建設業許可</th><td>神奈川県知事許可（般-6）第92224号</td></tr>
<tr><th>設立</th><td>2022年1月</td></tr>
</table>
</section>
<section class="about-sec">
<h2 class="about-label">PUBLICATIONS<span>掲載</span></h2>
<ul class="publications">{_pub_items}</ul>
</section>
</div>'''
with open(os.path.join(SITE, 'about.html'), 'w') as f_:
    f_.write(page('About | a.d.p', about_body, path='about.html'))

# --- Flow（依頼の流れ）---
flow_body = '''<h1>設計のご依頼の流れ</h1>
<p class="lead">設計事務所への依頼がはじめての方にも安心していただけるよう、ご相談から完成までの流れをご紹介します。</p>
<ol class="flow">
<li><h3>ご相談（無料）</h3><p>お問い合わせフォームよりご連絡ください。計画が固まっていない段階でも歓迎です。オンラインでのご相談も可能です。</p></li>
<li><h3>敷地・物件の調査</h3><p>敷地や既存建物の状況、法規制を確認し、計画の前提条件を整理します。</p></li>
<li><h3>基本設計のご提案</h3><p>対話を重ねながら、暮らし方・使い方に合わせた設計案をご提案します。</p></li>
<li><h3>設計契約</h3><p>内容にご納得いただけたら、設計監理契約を締結します。</p></li>
<li><h3>実施設計</h3><p>工事に必要な詳細図面を作成し、確認申請を行います。</p></li>
<li><h3>見積・施工者選定</h3><p>施工会社からの見積を精査し、適正な価格での契約をサポートします。首都圏の小規模な工事であれば、a.d.pが設計から施工まで一貫してお受けすることも可能です。</p></li>
<li><h3>工事監理</h3><p>設計図の通りに工事が行われているか、設計者の目で現場を確認します。</p></li>
<li><h3>お引き渡し</h3><p>完成後も、住まいながら・使いながらの調整やご相談に対応します。</p></li>
</ol>
<h2>よくあるご質問</h2>
<dl class="faq">
<dt>Q. 相談したら必ず契約しないといけませんか？</dt>
<dd>A. いいえ。初回のご相談は無料で、契約義務はありません。</dd>
<dt>Q. 遠方でも対応できますか？</dt>
<dd>A. 全国各地で設計・監理の実績があります。お気軽にご相談ください。</dd>
<dt>Q. 施工もお願いできますか？</dt>
<dd>A. 首都圏の小規模な工事であれば、設計から施工まで一貫してお受けできます（建設業許可 神奈川県知事許可（般-6）第92224号）。規模や地域により、信頼できる施工会社をご紹介し設計監理者として品質を確認する形も取れます。</dd>
<dt>Q. 予算が決まっていなくても相談できますか？</dt>
<dd>A. はい。予算計画の整理からご一緒します。</dd>
</dl>'''
with open(os.path.join(SITE, 'flow.html'), 'w') as f_:
    f_.write(page('設計のご依頼の流れ | a.d.p', flow_body, path='flow.html'))

# --- Recruit ---
recruit_body = '''<h1>Recruit</h1>
<div class="prose">
<p>a.d.pは、設計と施工の両方をやる会社です。自分たちで設計し、自分たちで現場に立ってつくる。それをいっしょにやっていく仲間を募集しています。</p>
<h2>私たちのこと</h2>
<p>住宅・店舗・保育施設など、新築・内装のさまざまな空間を設計し、つくっています。クライアントとのコミュニケーションを大切にし、その場所にしかない魅力を見出しながら、自然と調和し、人の感覚や感情に寄り添った空間設計を行っています。小規模な事務所だからこそ、プロジェクトの中心となって進めていくので、いろいろなことを経験できます。</p>
<p>これからは、現場に立つことに、もっと力を入れていきます。自ら現場に入り込み、つくる過程で生まれるアイデアを柔軟に取り入れ、「空間を考え、つくる」ことを大切にしています。そして、できるだけリアルな建築を学べる場所にしたいと思っています。</p>
<h2>こんな人と、いっしょにつくりたい</h2>
<ul class="reassure" style="margin-bottom:1.6em">
<li>施工管理の経験を積んできて、これからは設計もやりたい人</li>
<li>設計だけでなく、つくることも楽しくて、施工までやっていきたい人</li>
</ul>
<p>図面を描くことと、現場でつくること。その両方をやっていく仕事です。現場を見ながら設計もできることが、a.d.pで働くおもしろさだと思っています。高卒・高専卒の方も、未経験の方も歓迎します。</p>
<p>大切にしているのは、機嫌よく働くことです。余裕をもって気持ちよく仕事ができているときほど、良いアイデア、いいチームワークが生まれ、良いものづくりにつながると考えています。</p>
<p>コンセプトや目指す感覚をかたちにしていく過程には、ものづくりの愉しさが詰まっています。その愉しさを共有し、協力し合える人と、チームをつくっていきたいと思っています。</p>
<h2>募集要項</h2>
</div>
<table class="office" style="margin-bottom:16px">
<tr><th>募集職種</th><td>設計と施工を、いっしょにやっていく人（新卒・経験者）</td></tr>
<tr><th>勤務地</th><td>東京都目黒区青葉台</td></tr>
<tr><th>勤務形態</th><td>正社員（試用期間あり）。プロジェクトごとにいっしょに組む形も、ご相談ください</td></tr>
<tr><th>勤務時間</th><td>フレックスタイム制。打合せや現場に合わせて土日祝に稼働することもあれば、平日に休むこともあります。</td></tr>
<tr><th>給与・待遇</th><td>経験・能力に応じて決定、交通費支給、各種保険完備</td></tr>
</table>
<div class="prose">
<p>※労働条件の詳しい内容は、面談の時までにお伝えします。</p>
<h2>ご応募について</h2>
<p>興味をお持ちいただいた方は、まずは<a href="contact.html">Contactページ</a>よりお気軽にご連絡ください。その後、ポートフォリオと履歴書をメールでお送りいただき、面談をさせていただきます。施工の経験がある方は、ポートフォリオの代わりに、関わった現場の写真や説明でもかまいません。</p>
<p>※高校に在学中の方のご応募は、このページでは受け付けていません。</p>
</div>'''
with open(os.path.join(SITE, 'recruit.html'), 'w') as f_:
    f_.write(page('Recruit | a.d.p', recruit_body, path='recruit.html'))

# --- Contact ---
contact_body = '''<h1>Contact</h1>
<div class="prose">
<p>設計・施工のご依頼・ご相談、取材等のお問い合わせは下記フォームよりご連絡ください。</p>
<ul class="reassure">
<li>初回のご相談は無料です</li>
<li>計画が具体的でない段階のご相談も歓迎します</li>
<li>設計・監理は全国各地に対応しています</li>
<li>首都圏では小規模な施工もお受けしています</li>
<li>1週間以内にメールにてご返信いたします</li>
</ul>
</div>
<form class="contact-form" action="https://formspree.io/f/mrenggya" method="POST">
<label>お名前 <span class="req">必須</span><input type="text" name="name" required></label>
<label>メールアドレス <span class="req">必須</span><input type="email" name="_replyto" required></label>
<label>ご相談の種類（任意）
<select name="type">
<option value="">選択してください</option>
<option>住まいの新築</option>
<option>リノベーション・改修</option>
<option>店舗・オフィス</option>
<option>家具</option>
<option>まだ決まっていない・相談しながら決めたい</option>
<option>採用について</option>
<option>取材・その他</option>
</select></label>
<label>建設予定地・物件所在地（未定でも構いません）<input type="text" name="location"></label>
<label>ご希望の時期（未定でも構いません）<input type="text" name="timing"></label>
<label>ご相談内容<textarea name="message" rows="6"></textarea></label>
<p class="privacy-note">送信いただいた個人情報は<a href="privacy.html">プライバシーポリシー</a>に基づき取り扱います。</p>
<button type="submit" class="cta-btn large">送信する</button>
</form>
<script>
const form = document.querySelector('.contact-form');
form.addEventListener('submit', async (e) => {
  e.preventDefault();
  const btn = form.querySelector('button');
  btn.disabled = true; btn.textContent = '送信中…';
  try {
    const res = await fetch(form.action, {method: 'POST', body: new FormData(form), headers: {'Accept': 'application/json'}});
    if (!res.ok) throw new Error();
    form.innerHTML = '<p class="sent">お問い合わせありがとうございました。<br>1週間以内にメールにてご返信いたします。</p>';
  } catch {
    btn.disabled = false; btn.textContent = '送信する';
    alert('送信に失敗しました。お手数ですが、時間をおいて再度お試しください。');
  }
});
</script>'''
with open(os.path.join(SITE, 'contact.html'), 'w') as f_:
    f_.write(page('Contact | a.d.p', contact_body, path='contact.html'))

# --- プライバシーポリシー ---
privacy_body = '''<h1>プライバシーポリシー</h1>
<div class="prose">
<p>株式会社a.d.p（以下「当社」）は、当サイトをご利用いただく方の個人情報を、以下の方針に基づき取り扱います。</p>
<h2>取得する情報</h2>
<p>お問い合わせフォームより、お名前・メールアドレス・ご相談内容等をご提供いただきます。フォームの送信には外部サービス（Formspree）を利用しており、送信内容は同サービスを経由して当社に届きます。</p>
<h2>利用目的</h2>
<p>取得した個人情報は、お問い合わせへの回答、ご相談・ご依頼への対応、およびそれに付随する連絡のためにのみ利用します。</p>
<h2>第三者への提供</h2>
<p>法令に基づく場合を除き、ご本人の同意なく第三者に個人情報を提供することはありません。</p>
<h2>アクセス解析</h2>
<p>当サイトでは、サイト改善のためにGoogleアナリティクスを利用しています。Cookieを用いてアクセス状況を収集していますが、データは匿名で収集され、個人を特定するものではありません。収集の停止をご希望の場合は、<a href="https://tools.google.com/dlpage/gaoptout" target="_blank" rel="noopener">Googleアナリティクス オプトアウト アドオン</a>をご利用ください。</p>
<h2>開示・訂正・削除</h2>
<p>ご自身の個人情報について開示・訂正・削除をご希望の場合は、お問い合わせフォームよりご連絡ください。すみやかに対応いたします。</p>
<p class="policy-date">制定日：2026年7月</p>
</div>'''
with open(os.path.join(SITE, 'privacy.html'), 'w') as f_:
    f_.write(page('プライバシーポリシー | a.d.p', privacy_body, path='privacy.html'))

# --- sitemap.xml / robots.txt ---
pages_for_sitemap = ['', 'about.html', 'work/index.html', 'flow.html', 'recruit.html', 'contact.html', 'privacy.html']
pages_for_sitemap += [f'work/{slug}.html' for _, (slug, _, _) in PROJECTS.items()]
sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for p in pages_for_sitemap:
    sitemap += f'  <url><loc>{BASE_URL}/{p}</loc></url>\n'
sitemap += '</urlset>\n'
with open(os.path.join(SITE, 'sitemap.xml'), 'w') as f_:
    f_.write(sitemap)
with open(os.path.join(SITE, 'robots.txt'), 'w') as f_:
    f_.write(f'User-agent: *\nAllow: /\nSitemap: {BASE_URL}/sitemap.xml\n')

# --- 旧SquarespaceのURLからのリダイレクト ---
# 移行でURL構造が変わり旧URLが404になっていた（2026-08-07にSearch Consoleで検出）。
# GitHub Pagesはサーバー側リダイレクトができないため、旧URLの位置に
# canonical＋meta refresh のページを置いて転送する（Googleは転送として評価を引き継ぐ）。
# 旧URLは PROJECTS のキーから導出できる（work__foo → /work/foo）。
REDIRECTS = {}
for old_key, (slug, _t, _c) in PROJECTS.items():
    if old_key.startswith('new__'):   # 移行後に追加した事例は旧URLを持たない
        continue
    REDIRECTS['/' + old_key.replace('__', '/')] = f'/work/{slug}.html'
REDIRECTS['/portfolio-1'] = '/work/index.html'   # 旧・家具コレクションの一覧

def write_redirect(old_path, new_path):
    dst = os.path.join(SITE, old_path.lstrip('/') + '.html')
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with open(dst, 'w') as f_:
        f_.write(f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<title>ページが移動しました | a.d.p</title>
<link rel="canonical" href="{BASE_URL}{new_path}">
<meta http-equiv="refresh" content="0; url={new_path}">
</head>
<body>
<p>このページは移動しました。自動で切り替わらない場合は <a href="{new_path}">こちら</a> をご覧ください。</p>
</body>
</html>''')

for _old, _new in REDIRECTS.items():
    write_redirect(_old, _new)
print(f'redirects: {len(REDIRECTS)}件')

# GitHub Pages 独自ドメイン（CNAMEファイル）。BASE_URLのホスト部から生成
with open(os.path.join(SITE, 'CNAME'), 'w') as f_:
    f_.write(BASE_URL.split('//', 1)[1] + '\n')

print('build complete:', SITE)
