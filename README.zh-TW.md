# music-critique

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md)

這個樂評技能適用於能聽到音訊的 Codex 工作階段。它會聽完整首曲子，把相隔很遠的兩段放在一起重聽，告訴你哪幾個瞬間值得回味。

## 用 22 秒聽聽菲利普・葛拉斯的 *Floe*

試著跟著每段開頭緩慢的旋律哼唱。一串急促的音符從上方一路攀升。**快音進來以後，你還能把慢旋律哼到哪裡？**

**[▶ 0:24–0:35](https://www.youtube.com/watch?v=P_GF5XS9ImQ&t=24s)**　·　**[▶ 4:11–4:22](https://www.youtube.com/watch?v=P_GF5XS9ImQ&t=251s)**　 每段 11 秒

*Philip Glass Ensemble · Glassworks · Sony Classical / YouTube · 不同錄音的時間點可能略有出入。*

<details>
<summary>聽聽 AI 怎麼說 · 節譯自法文樂評</summary>

> 第一次，那些短短的上行音型一響起，我就跟丟了慢旋律。第二次，我卻能一直哼下去。上方的音型反覆攀升時，我甚至能聽見底下的音換了。這回要等到 4:30 左右，低音才把一切捲走。
>
> 這是我最喜歡的地方。多出來的這幾秒，讓我能自己選擇用多快的速度去聽。

到了曲末，樂評又提起那個緩慢的音。從 **[5:49](https://www.youtube.com/watch?v=P_GF5XS9ImQ&t=349s)** 聽起。5:56，疾馳聲戛然而止，你在等什麼聲音出現？

[閱讀法文樂評全文和試聽紀錄](examples/floe.fr.md)

</details>

## 換一首熟悉的曲子試試

```text
$music-critique "recordings/take.wav" 聽完整首曲子，用繁體中文寫一篇樂評。聽到後面，有哪一刻讓你對開頭有了不同的聽法？請標出這兩段的時間。
```

[下載 Codex 技能 ZIP · v0.1.0 Experimental](https://github.com/dnrjke/music-critique/releases/download/v0.1.0/music-critique-skill.zip) · [安裝與試聽（英文）](docs/setup.md)

安裝後，把路徑換成專案裡的音訊檔。請使用可以與 AI 服務分享的錄音。模型需要實際聽到聲音才能寫樂評。

[聽感不同？分享兩個時間點和你的感受](https://github.com/dnrjke/music-critique/discussions/1)

---

[更多樂評](examples/README.md) · [最初的對話](skills/music-critique/references/origin.en.md) · [試聽紀錄](docs/trials.md) · [完整原始碼 ZIP](https://github.com/dnrjke/music-critique/archive/refs/heads/main.zip) · [MIT / CC BY 4.0](skills/music-critique/LICENSE.txt)
