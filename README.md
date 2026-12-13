# music-critique

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md)

[Full source ZIP](https://github.com/dnrjke/music-critique/archive/refs/heads/main.zip) · [Setup by client and playback checks](docs/setup.md) · [Share your music reviews](https://github.com/dnrjke/music-critique/discussions/1)

[Six listening trials](docs/trials.md)

[Example reviews](examples/README.md) · [Original conversation](skills/music-critique/references/origin.en.md)

**Hear something new in a song you already know.**

Give an audio-capable agent a recording. Ask it to listen through, put distant moments next to each other and show you where to listen again.

> For eight seconds I can guess almost every sound. The last vowel is the first time I get it wrong.
>
> — [Laur, Viyella’s Nightmare](examples/README.md), comparing the shouts at 0:57, 2:13, 3:24 and 4:04

## Try it with an attachment

1. Open a session that can hear recorded music. Attach a recording you have permission to share.
2. For a manual trial without installing a skill, attach [SKILL.md](skills/music-critique/SKILL.md) and the [English conversation](skills/music-critique/references/origin.en.md) as text files too. Download each using GitHub's **Raw** download button. Your client needs to support both kinds of attachment.
3. Ask in your language.

> Use the attached music-critique instructions and conversation to review this recording. Which moment would you play twice? Take me through what you heard. If you can't hear it, tell me.

For a follow-up, try *“I like the four seconds just before that. What changes if you start there?”*

The attachment route is experimental. A client may accept a file but expose only text, or give the model no way to replay a passage.

## Install in Codex

Ask Codex to install this skill from GitHub using its skill installer.

```text
$skill-installer Install https://github.com/dnrjke/music-critique/tree/main/skills/music-critique
```

Or [download the repository](https://github.com/dnrjke/music-critique/archive/refs/heads/main.zip), extract it and copy only the inner `skills/music-critique` folder to `$HOME/.agents/skills/music-critique`. Keep its subfolders intact. If a copy exists, back it up before replacing it. [Codex skill discovery](https://developers.openai.com/codex/skills/)

For local excerpt playback, open a terminal in the installed skill folder and run this in the Python environment the agent will use.

```sh
python -m pip install -r scripts/requirements.txt
```

Restart Codex and try a recording it can read.

```text
$music-critique Review "recordings/my song.flac" in English. Compare the two performances of the chorus.
```

The agent replies in chat. Ask for a Markdown copy if you want one.

## Session notes

On 13 December 2026 (KST), the maintainer reported using **low reasoning effort** throughout the sessions they directed, from the founding conversation through the original standalone trial. The [listening log](docs/trials.md) distinguishes file timestamps from session times and includes reviews in five languages. The skill does not select a reasoning level.

## What makes the second listen different?

In [message 15](skills/music-critique/references/origin.en.md), the first review of Laur's *Alteregoism* picks a climax. Then the listener asks about overlapping musical lines and the way repetition changes what we expect. In message 23, four similar drum rolls become the subject of a question. Why does the last one leave us waiting?

The skill carries that whole exchange into the next listening session. The Korean original and English translation include the early mistakes, the listener's research note and the final assessment. Everything needed from the earlier project is here. The new recording gets to suggest its own question.

## Compatibility and privacy

- **Experimental.** The original workflow was used in Codex on Windows with audio returned through a tool. The local helper and bilingual references have automated tests. No minimum model version or quality advantage has been established. GPT-6.3 Astra is one candidate where [audio input is available](https://help.openai.com/en/articles/6825453-chatgpt-release-notes). Model name alone cannot guarantee tool-audio support.
- [The optional Python helper](skills/music-critique/references/listening.md) reads local audio and joins up to 23 seconds per call. It emits 16 kHz mono WAV as base64. Stereo cues and upper frequencies can be lost. Verify timestamps, perceived repeats and instrument names by ear.
- The helper makes no network calls. Audio excerpts and text may reach your AI provider. Check its data policies before sharing private recordings. No recordings are bundled.
- [Examples](examples/README.md) are AI-assisted listening impressions. Artists and recordings are identified for criticism. No affiliation or endorsement is implied.

## Check a change

From the repository root, install the helper dependencies and run `python -m unittest discover -s tests -v`. See [the listening checks](docs/evaluation.md) for testing behavior with a real recording.

## Licensing

The skill instructions, scripts, listening guide, tests and configuration use the [MIT License](LICENSE). The origin conversations, reviews, examples and project documentation use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [scope and attribution notice](skills/music-critique/LICENSE.txt).
