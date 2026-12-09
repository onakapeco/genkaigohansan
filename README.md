# 限界ごはんさん — プロフィールリンクページ

元ページ: https://lit.link/genkai_gohansan

公開先: https://yuri29peko.github.io/genkai-gohansan/

独立レビューは [コア再現AAA](docs/quality-review.md)。[公開・ZIP検証記録](docs/deployment-verification.md) も同梱しています。

2026年12月9日に元ページを確認し、スマートフォンとPCの画面を基準に再現した静的サイトです。既存の英語ゲームとは別のプロジェクトです。

## FTPへの配置

`genkai-gohansan-ftp.zip`を展開し、**index.html、styles.css、script.js、assets/、vendor/を同じ階層のまま**公開先フォルダにアップロードしてください。`site/`フォルダの中身が配信対象です。

- PHP、Node.js、データベース、ビルド、APIキーは不要です。
- ドメイン直下・サブフォルダのどちらでも動きます。アセットは相対パスです。
- HTTPSで公開すると、URLコピーと対応端末の共有メニューが利用できます。
- コピーAPIが使えない場合はURLを選択し、手動でコピーできます。
- QRコードは閲覧中の公開URLから生成するため、FTP先でもGitHub PagesのURLに固定されません。

## リンクの編集

`site/index.html` の各 `<a href="…">` を編集します。

| 表示 | 接続先 |
| --- | --- |
| X | https://x.com/oojpo__ |
| Instagram | 元ページで観測したプロフィールURL（元のクエリも保持） |
| YouTube | https://www.youtube.com/@genkai_gohansan |
| 転職相談 | https://maemukicareer.jp/register/2bxi/8ss9 |

追加指定の **liget** は未作成との回答を受け、今回は掲載していません。URLが用意できたら、同じ形式のリンクカードを追加できます。

## 元ページとの相違点

- 第三者が都度配信する下部広告とトラッキングは含めていません。
- 共有ボタンはこのサイト自身のURL・QRコードを表示する独立実装です。
- アカウントアイコンはlit.link本体を別タブで開きます。lit.linkの認証を複製するものではありません。
- 元ページのロゴ・サービス表記は再現と参照元の表示として保持しています。
- AAAは外観再現についての本プロジェクト独自評価で、WCAG AAAの認証ではありません。元の小さい文字と低コントラストを忠実に再現しています。

## ファイル構成

`site/` 配信するHTML・CSS・JavaScriptとローカル画像。`reference/` 元ページと実装のスクリーンショット、実測寸法、取得元。`docs/` レビュー・検証記録。`scripts/verify.py` 画像参照、リンク、配置の検査。

## ローカル確認

```sh
python3 scripts/verify.py
python3 -m http.server 4173 --directory site
```

http://localhost:4173 を開きます。

## 素材・ライセンス

プロフィール写真、Instagram・YouTubeアイコン、lit.linkロゴ・アイコンは元ページから取得。背景は元ページに使用されたAndre Benzの「Itaewon Tonight」写真です。出典URLは `reference/assets.json` と `reference/SOURCES.md` に記録しています。画像・商標などの権利は各権利者に帰属します。

QRコードライブラリ: qrcode-generator 2.0.4、Copyright (c) 2009 Kazuhiko Arase、MIT License。ライセンス表記は配信ファイル `site/vendor/qrcode.js` 冒頭に保持しています。

日本語フォント: Noto Sans JP 400 / 700。元ページのフォントと同じGoogle Fontsから、このページの表示文字とASCII文字をサブセット取得して同梱。SIL Open Font Licenseは `site/assets/NotoSansJP-OFL.txt` に保持しています。日本語を追加変更する場合、同梱サブセットにない文字はシステムのフォントで表示されます。
