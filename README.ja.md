# music-critique

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md)

[ソース全体の ZIP](https://github.com/dnrjke/music-critique/archive/refs/heads/main.zip) · [環境別の設定と再生確認（英語）](docs/setup.md) · [批評を共有する](https://github.com/dnrjke/music-critique/discussions/1)

[試聴記録と設定](docs/trials.md) · [結束バンド「ギターと孤独と蒼い惑星」の批評](examples/rock.ja.md)

[レビュー例](examples/README.md)

**聴き慣れた曲に、もう一度聴きたい瞬間を見つけよう。**

同じ掛け声が四回。三回目だけ、語尾の音が急に下がる。そのわずかな違いがなぜこんなに気持ちいいのか。曲の中で離れた二つの箇所を聴き比べながら、こうした問いを掘り下げるスキルです。

## インストールせずに試す

音楽を直接聴けるセッションに、共有する権利のある音源、[スキルの指示](skills/music-critique/SKILL.md)、[対話の英訳](skills/music-critique/references/origin.en.md)を添付します。文書は GitHub の Raw ダウンロードボタンから取得できます。

> 添付した指示と対話を参考に、この曲を日本語で批評して。もう一度聴くならどこから？ その前後で音がどう変わるのかも教えて。直接聴けない場合はそう伝えて。

この方法は試験的です。ファイルを添付できても、音声がモデルに届かない場合や、特定の箇所を再生し直せない場合があります。

## Codex にインストールする

Codex に次のように依頼してください。

```text
$skill-installer https://github.com/dnrjke/music-critique/tree/main/skills/music-critique からインストールして。
```

手動の場合は [ZIP](https://github.com/dnrjke/music-critique/archive/refs/heads/main.zip) を展開し、中の `skills/music-critique` をフォルダごと `$HOME/.agents/skills/music-critique` にコピーします。既存のスキルがある場合は先にバックアップしてください。

ローカル音源を切り出すには、インストールしたスキルのフォルダで `python -m pip install -r scripts/requirements.txt` を実行します。Codex を再起動し、読み取り可能なファイルを指定してください。

```text
$music-critique "音楽/お気に入り.wav" の最初と最後を聴き比べて、曲全体を批評して。
```

回答はチャットに表示されます。Markdown ファイルが必要なら保存を依頼してください。

## 背景と制約

[対話](skills/music-critique/references/origin.en.md) の15番と23番は同じ曲の批評です。その間のやり取りを読むと、聴き手の問いが二度目の批評をどう変えたかがわかります。必要な研究メモも収録しています。

Windows 版 Codex では、ツールからモデルに音声を渡して試聴しました。モデル名だけでは互換性を判断できません。音声の切り出しは1回につき合計23秒までで、出力は16 kHz のモノラルです。定位や高域には制約があります。楽器や反復についての判断は原曲で確かめてください。

変換スクリプト自体は通信しませんが、音声とテキストは AI サービスに送信される場合があります。未公開音源を扱う前にデータの取り扱いを確認してください。音源は同梱していません。

## ライセンス

スキルの指示、コード、試聴ガイド、テスト、設定は [MIT](LICENSE)、対話記録、批評、例、プロジェクト文書は [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) です。[適用範囲とクレジット](skills/music-critique/LICENSE.txt)をご確認ください。
