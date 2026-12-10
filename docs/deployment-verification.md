# 公開確認とZIPの検証

2026-12-09（日本時間）

## URL名の変更

2026-12-10（日本時間）。

ユーザー指定により、リポジトリ名を `genkaigohansan` に変更。

- 現在の公開先: https://onakapeco.github.io/genkaigohansan/
- 現在のリポジトリ: https://github.com/onakapeco/genkaigohansan
- ユーザーの明示的な指定に従い、GitHubユーザー名を `yuri29peko` から `onakapeco` に変更。設定画面の完了表示とAPIのlogin応答で確認。ローカルのGitリモートも更新。
- 以下の初回公開記録は、変更前の履歴として保持。

### 変更後の確認

- GitHub設定画面に「アカウント名が変更されました」と表示。GitHub CLIの `/user` APIが `onakapeco` を返すことも確認。
- プロフィールページ `https://onakapeco.github.io/genkaigohansan/` はHTTP 200、ブラウザ表示・画像読込み・共有QRの新URLへの追従を確認。
- 既存の英語ゲーム `https://onakapeco.github.io/a/` もHTTP 200、ブラウザでタイトル画面を確認。
- 2つのローカルGitリモートを新しいownerへ更新。両プロジェクトの現在の公開先案内も更新。
- 新しい配信URLとファイルの一致は `reference/deployed-files-onakapeco.json`、画面は `reference/published-onakapeco.jpg` に記録。
- ZIP名を `genkaigohansan-ftp.zip`、`genkaigohansan-source.zip` に変更。初回公開欄の旧名は履歴。
- 再公開Actions成功: https://github.com/onakapeco/genkaigohansan/actions/runs/48436133552 。英語ゲームも https://github.com/onakapeco/a/actions/runs/48426318457 で成功。

## GitHub Pagesの公開確認

- 公開URL: https://yuri29peko.github.io/genkai-gohansan/
- リポジトリ: https://github.com/yuri29peko/genkai-gohansan
- 初回公開コミット: `7b501291e250c35ea988e8294876ae3a1eabad28`
- Actions: https://github.com/yuri29peko/genkai-gohansan/actions/runs/48281401046
- build、deployともにsuccess。公開完了: 2026-12-09 19:28（JST）。
- 公開ページを実ブラウザで393×852と1280×900にて表示し、スクリーンショットを保存。
- 元ページの4リンク一致、画像欠けなし、横スクロールなし、ブラウザコンソールのエラーなし。
- 共有ダイアログとQRコードが、localhostではなく公開URLを使用することを確認。
- 公開画像: `reference/published-393.jpg`、`reference/published-1280.jpg`。
- 配信ファイルのHTTPステータスとローカルとのバイト一致を `reference/deployed-files.json` に記録。

## FTP用ZIPの検証

- `scripts/package.py` で `deliverables/genkai-gohansan-ftp.zip` と `genkai-gohansan-source.zip` を生成。
- FTP用ZIPは直下にindex.htmlがあり、フォルダごと上げ直す必要がない構成。
- 両ZIPのCRC整合性を検査。
- FTP用ZIPを一時フォルダに展開し、全ローカル参照、CSSアセット、元の4リンク、相対パス、外部ランタイム依存がないことを再検査。
- SHA-256は `deliverables/SHA256SUMS.txt` に記録。
- FTP用ZIPに画像・フォント・QRライブラリとライセンスを同梱。サーバー処理・APIキーは不要。

GitHub Pagesで実際にサブフォルダ配信を確認済み。FTPへのログインと実アップロードはユーザー側で行う予定のため、この作業では実施していない。
