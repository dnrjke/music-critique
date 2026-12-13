# music-critique

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md)

这是一个供能听到音频的 Codex 会话使用的乐评技能。它会听完整首曲子，把相隔很远的两段放在一起重听，告诉你哪几个瞬间值得回味。

运行 `codex` 后，将下面这行粘贴到 **Codex CLI 对话框**。

```text
$skill-installer 从 https://github.com/dnrjke/music-critique/tree/main/skills/music-critique 安装技能，检查本地试听需要的 Python 包。如有缺失，请建议安装。
```

如果看不到该技能，请重启 Codex。 [手动安装和音频排查（英文）](docs/setup.md)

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

长篇乐评示例：[菲利普·格拉斯《Koyaanisqatsi》全 8 首曲目（1 小时 13 分 22 秒，韩文）](examples/koyaanisqatsi.ko.md)

## 换一首熟悉的曲子试试

```text
$music-critique "recordings/take.wav" 请用简体中文为这首曲子写一篇乐评。
```

安装后，把路径换成项目里的音频文件。请使用可以与 AI 服务分享的录音。模型需要实际听到声音才能写乐评。

[听感不同？分享两个时间点和你的感受](https://github.com/dnrjke/music-critique/discussions/1)

---

[更多乐评](examples/README.md) · [最初的对话](skills/music-critique/references/origin.en.md) · [试听记录](docs/trials.md) · [MIT / CC BY 4.0](skills/music-critique/LICENSE.txt)
