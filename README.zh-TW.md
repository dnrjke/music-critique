# music-critique

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md)

[完整原始碼 ZIP](https://github.com/dnrjke/music-critique/archive/refs/heads/main.zip) · [各平台安裝與試聽（英文）](docs/setup.md) · [分享樂評](https://github.com/dnrjke/music-critique/discussions/1)

[六次試聽紀錄](docs/trials.md) · [小提琴版樂評（簡體中文）](examples/violin.zh-CN.md)

**重聽一首熟悉的歌，你會從哪一秒開始？**

在能直接聽音樂的對話中，上傳你有權分享的錄音、[使用說明](skills/music-critique/SKILL.md)和[起源對話英譯本](skills/music-critique/references/origin.en.md)。請模型依照附件指示用繁體中文寫樂評。若模型只能讀取文字，就無法試聽。

## 在 Codex 中安裝

```text
$skill-installer https://github.com/dnrjke/music-critique/tree/main/skills/music-critique
```

也可以解壓縮[下載檔](https://github.com/dnrjke/music-critique/archive/refs/heads/main.zip)，將其中的 `skills/music-critique` 複製到 `$HOME/.agents/skills/music-critique`。若要在本機擷取片段，請在安裝目錄執行 `python -m pip install -r scripts/requirements.txt`，再重新啟動 Codex。預設在對話中回覆，提出要求才會儲存檔案。原始對話有韓文與英文兩個版本。

```text
$music-critique "music/song.flac" 請聽完整首歌，用繁體中文寫樂評。比較兩次副歌的唱法，標出值得重聽的時間點。
```

本機工具每次最多處理 23 秒，輸出 16 kHz 單聲道音訊，會損失空間感和高頻細節。工具本身不連網，但音訊與文字可能會傳給 AI 服務商。程式碼與技能指令採用 [MIT](LICENSE)，原始對話、樂評與文件採用 [CC BY 4.0](skills/music-critique/LICENSE.txt)。

[樂評範例](examples/README.md)
