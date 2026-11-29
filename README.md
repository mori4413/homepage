# 高圧科学研究室ホームページ

岡山理科大学 理学部 基礎理学科・高圧科学研究室（森 嘉久）の公開用サイトです。  
静的 HTML のみで構成しているため、GitHub Pages にそのまま公開できます。

最近のアピールポイントとして、**超高圧SPS（UHP-SPS）** の装置開発と材料合成を前面に置いています。

## 構成

```
.
├── index.html
├── css/styles.css
├── js/main.js
├── assets/images/   # 申請書・実験写真から選定した画像
└── README.md
```

画像は `Study/draft` や実験図アーカイブから Web 用にリサイズした JPEG です。差し替えは `assets/images/` 内の同名ファイルを置き換えてください。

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
| 色・余白・タイポグラフィ | `css/styles.css` |
| スクロール演出・メニュー | `js/main.js` |
