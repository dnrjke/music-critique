# music-critique

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md)

音声を聴ける Codex で使う音楽批評スキルです。一曲を通して聴き、離れた二つの箇所を聴き比べて、もう一度聴きたくなる瞬間を紹介します。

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

## よく知っている曲で試す

```text
$music-critique "recordings/take.wav" 最後まで聴いて日本語で批評して。終盤を聴いて冒頭の印象が変わったら、両方の箇所を時間とともに教えて。
```

[Codex スキル ZIP · v0.1.0 Experimental](https://github.com/dnrjke/music-critique/releases/download/v0.1.0/music-critique-skill.zip) · [導入と再生（英語）](docs/setup.md)

導入後、パスをプロジェクト内の音源に置き換えてください。AI サービスと共有できる録音を使ってください。モデルに音声が届く必要があります。

[聴こえ方が違ったら、二つの時刻と感想を共有する](https://github.com/dnrjke/music-critique/discussions/1)

---

[ほかの批評](examples/README.md) · [きっかけとなった対話](skills/music-critique/references/origin.en.md) · [試聴記録](docs/trials.md) · [全ソース ZIP](https://github.com/dnrjke/music-critique/archive/refs/heads/main.zip) · [MIT / CC BY 4.0](skills/music-critique/LICENSE.txt)
