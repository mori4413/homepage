# 高圧科学研究室ホームページ

岡山理科大学 理学部 基礎理学科・高圧科学研究室（森 嘉久）の公開用サイトです。  
静的 HTML のみで構成しているため、GitHub Pages にそのまま公開できます。

最近のアピールポイントとして、**超高圧SPS（UHP-SPS）** の装置開発と材料合成を前面に置いています。

## 構成

```
.
├── index.html
├── en/
│   └── index.html
├── css/
│   ├── styles.css
│   └── uhp-sps.css
├── js/main.js
├── data/research-items.json
├── scripts/build_research_pages.py
├── assets/images/   # 申請書・実験写真から選定した画像
├── uhp-sps/         # 企業・研究機関向け UHP-SPS サイト
│   ├── index.html
│   ├── technology.html
│   ├── applications.html
│   ├── social.html
│   └── contact.html
└── README.md
```

画像は `Study/draft` や実験図アーカイブから Web 用にリサイズした JPEG です。差し替えは `assets/images/` 内の同名ファイルを置き換えてください。

ルートの `index.html` は学生・配属希望者向けの研究室案内です。企業・研究機関向けの超高圧SPS案内は `uhp-sps/` にあり、トップページの「企業・研究機関の方へ」から移動できます。
UHP-SPSサイトの問い合わせは、岡山理科大学の技術相談受付フォームを `uhp-sps/contact.html` に埋め込んでいます。

## 研究トピックス・業績データの更新

最近のトピックス、研究業績、プレスリリース、研究開発マイルストーンは `data/research-items.json` を編集してください。
変更後、リポジトリのルートで次を実行すると、対応するHTMLセクションが再生成されます。

```bash
python3 scripts/build_research_pages.py
```

生成対象のHTML部分は手で編集せず、JSONを更新してから生成スクリプトを実行してください。

## ローカル確認

```bash
cd /Users/mori/hp
python3 -m http.server 8080
```

ブラウザで http://localhost:8080 を開いてください。

## GitHub で公開する手順

1. このフォルダを Git リポジトリとして初期化します。

```bash
cd /Users/mori/hp
git init
git add .
git commit -m "Add high-pressure science lab homepage"
```

2. GitHub で新しいリポジトリを作成し、リモートを追加して push します。

```bash
git branch -M main
git remote add origin https://github.com/<USER>/<REPO>.git
git push -u origin main
```

3. GitHub リポジトリの **Settings → Pages** で次を設定します。

- Source: `Deploy from a branch`
- Branch: `main` / `/ (root)`

## 編集しやすい箇所

| 内容 | ファイル |
| --- | --- |
| 文章・連絡先・リンク | `index.html` |
| UHP-SPSの技術・業績・社会実装・問い合わせページ | `uhp-sps/` |
| 色・余白・タイポグラフィ | `css/styles.css` |
| UHP-SPSページ固有のスタイル | `css/uhp-sps.css` |
| スクロール演出・メニュー | `js/main.js` |
