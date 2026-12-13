# music-critique

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md)

音声を聴ける Codex で使う音楽批評スキルです。一曲を通して聴き、離れた二つの箇所を聴き比べて、もう一度聴きたくなる瞬間を紹介します。

`codex` を起動し、**Codex CLI のチャット**に次の一行を貼り付けてください。

```text
$skill-installer https://github.com/dnrjke/music-critique/tree/main/skills/music-critique からスキルをインストールし、ローカル再生に必要な Python パッケージを確認して、不足分のインストールを提案して。
```

スキルが表示されない場合は Codex を再起動してください。 [手動インストールと再生のヘルプ（英語）](docs/setup.md)

## フィリップ・グラスの *Floe* を22秒だけ

どちらの箇所でも、ゆっくりした旋律を口ずさんでみてください。その上を細かい音が駆け上がります。**速い音が入ってからも、どこまで歌い続けられますか？**

**[▶ 0:24–0:35](https://www.youtube.com/watch?v=P_GF5XS9ImQ&t=24s)**　·　**[▶ 4:11–4:22](https://www.youtube.com/watch?v=P_GF5XS9ImQ&t=251s)**　 各11秒

*Philip Glass Ensemble · Glassworks · Sony Classical / YouTube · 録音によって時刻は多少異なります。*

<details>
<summary>AI にはどう聴こえたか · フランス語の批評から抜粋して翻訳</summary>

> 一度目は、短い上昇音型が始まると、ゆっくりした旋律を見失う。二度目はそのまま歌える。上で同じ音型が繰り返される間に、下の音が変わるのまで聴こえる。今度は低音がすべてをさらっていくまで、4:30ごろまで待つことになる。
>
> ここがいちばん好きだ。ほんの数秒、自分がどの速さで聴くかを選べる。

批評は曲の最後で再びあのゆっくりした音を探します。**[5:49](https://www.youtube.com/watch?v=P_GF5XS9ImQ&t=349s)** から聴いてみてください。5:56で疾走が途切れたとき、次にどんな音を待っていましたか？

[フランス語の批評全文と試聴記録](examples/floe.fr.md)

</details>

長編の例として、[フィリップ・グラス『Koyaanisqatsi』全8曲のレビュー（1時間13分22秒・韓国語）](examples/koyaanisqatsi.ko.md)をどうぞ。

## よく知っている曲で試す

```text
$music-critique "recordings/take.wav" この曲を日本語で批評して。
```

導入後、パスをプロジェクト内の音源に置き換えてください。AI サービスと共有できる録音を使ってください。モデルに音声が届く必要があります。

[聴こえ方が違ったら、二つの時刻と感想を共有する](https://github.com/dnrjke/music-critique/discussions/1)

---

[ほかの批評](examples/README.md) · [きっかけとなった対話](skills/music-critique/references/origin.en.md) · [試聴記録](docs/trials.md) · [MIT / CC BY 4.0](skills/music-critique/LICENSE.txt)
