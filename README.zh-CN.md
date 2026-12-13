# music-critique

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md)

[完整源码 ZIP](https://github.com/dnrjke/music-critique/archive/refs/heads/main.zip) · [分平台安装与试听（英文）](docs/setup.md) · [分享乐评](https://github.com/dnrjke/music-critique/discussions/1)

[六次试听记录](docs/trials.md) · [小提琴版乐评](examples/violin.zh-CN.md)

**重听一首熟悉的歌，你会从哪一秒开始？**

在能直接听音乐的会话中，上传你有权分享的录音、[使用说明](skills/music-critique/SKILL.md)和[起源对话英译本](skills/music-critique/references/origin.en.md)。请模型按照附件中的说明用简体中文写乐评。如果模型只能读到文字，就无法试听。

## 在 Codex 中安装

```text
$skill-installer https://github.com/dnrjke/music-critique/tree/main/skills/music-critique
```

也可以解压[下载包](https://github.com/dnrjke/music-critique/archive/refs/heads/main.zip)，将其中的 `skills/music-critique` 复制到 `$HOME/.agents/skills/music-critique`。要在本地截取片段，请在安装目录运行 `python -m pip install -r scripts/requirements.txt`，然后重启 Codex。默认在对话中回复，按要求才保存文件。原始对话有韩语和英语两个版本。

```text
$music-critique "music/song.flac" 请听完整首曲子，用简体中文写乐评。对比两次副歌，标出值得重听的时间点。
```

本地工具每次最多处理 23 秒，输出 16 kHz 单声道音频，声场和高频细节会有损失。工具本身不联网，但音频和文字可能传给 AI 服务商。代码与技能指令采用 [MIT](LICENSE)，原始对话、乐评和文档采用 [CC BY 4.0](skills/music-critique/LICENSE.txt)。

[乐评示例](examples/README.md)
