# music-critique

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md)

这是一个供能听到音频的 Codex 会话使用的乐评技能。它会听完整首曲子，把相隔很远的两段放在一起重听，告诉你哪几个瞬间值得回味。

## 用 22 秒听听菲利普·格拉斯的 *Floe*

试着跟着每段开头缓慢的旋律哼唱。一串急促的音符从上方一路攀升。**快音进来以后，你还能把慢旋律哼到哪里？**

**[▶ 0:24–0:35](https://www.youtube.com/watch?v=P_GF5XS9ImQ&t=24s)**　·　**[▶ 4:11–4:22](https://www.youtube.com/watch?v=P_GF5XS9ImQ&t=251s)**　 每段 11 秒

*Philip Glass Ensemble · Glassworks · Sony Classical / YouTube · 不同录音的时间点可能略有出入。*

<details>
<summary>听听 AI 怎么说 · 节译自法语乐评</summary>

> 第一次，那些短短的上行音型一响起，我就跟丢了慢旋律。第二次，我却能一直哼下去。上方的音型反复攀升时，我甚至能听见底下的音换了。这回要等到 4:30 左右，低音才把一切卷走。
>
> 这是我最喜欢的地方。多出来的这几秒，让我能自己选择用多快的速度去听。

到了曲末，乐评又提起那个缓慢的音。从 **[5:49](https://www.youtube.com/watch?v=P_GF5XS9ImQ&t=349s)** 听起。5:56，疾驰声戛然而止，你在等什么声音出现？

[阅读法语乐评全文和试听记录](examples/floe.fr.md)

</details>

## 换一首熟悉的曲子试试

```text
$music-critique "recordings/take.wav" 听完整首曲子，写一篇中文乐评。听到后面，有哪一刻让你对开头有了不同的听法？请标出这两段的时间。
```

[下载 Codex 技能 ZIP · v0.1.0 Experimental](https://github.com/dnrjke/music-critique/releases/download/v0.1.0/music-critique-skill.zip) · [安装和试听（英文）](docs/setup.md)

安装后，把路径换成项目里的音频文件。请使用可以与 AI 服务分享的录音。模型需要实际听到声音才能写乐评。

[听感不同？分享两个时间点和你的感受](https://github.com/dnrjke/music-critique/discussions/1)

---

[更多乐评](examples/README.md) · [最初的对话](skills/music-critique/references/origin.en.md) · [试听记录](docs/trials.md) · [完整源码 ZIP](https://github.com/dnrjke/music-critique/archive/refs/heads/main.zip) · [MIT / CC BY 4.0](skills/music-critique/LICENSE.txt)
