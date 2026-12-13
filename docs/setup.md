# From a recording to a passage worth sharing

Use a recording you may send to your AI provider. Start with a short WAV you know well. For the examples below, choose one at least 45 seconds long or adjust the times.

## Codex desktop and CLI

Start `codex` in your project and paste this into the chat. You can also use it in the desktop app.

```text
$skill-installer Install https://github.com/dnrjke/music-critique/tree/main/skills/music-critique and check the local audio helper's Python requirements. Offer to install anything missing.
```

This installs the version on `main`. Review any suggested package installation. If the skill doesn’t appear, restart Codex. Put a recording at `recordings/take.wav` or change the example path below.

<details>
<summary>Manual installation from a ZIP or a pinned release</summary>

1. Download the [v0.1.0 Experimental skill ZIP](https://github.com/dnrjke/music-critique/releases/download/v0.1.0/music-critique-skill.zip). Extract it and copy the `music-critique` folder containing `SKILL.md`. If you downloaded the [full source ZIP](https://github.com/dnrjke/music-critique/archive/refs/heads/main.zip), look inside `music-critique-main/skills/` for that folder.
2. Back up any existing copy. Place the folder so that `$HOME/.agents/skills/music-critique/SKILL.md` exists. Alternatively use `.agents/skills/music-critique` in one project. Keep scripts and references together. See [skill discovery](https://developers.openai.com/codex/skills/).
3. For local playback, open a terminal inside the installed folder. Run `python -m pip install -r scripts/requirements.txt` in the environment used by Codex. Substitute `python3` where appropriate. Restart Codex and put your file at `recordings/take.wav` inside the project.

</details>

**Desktop** — Open the project locally. Select the skill with `$` and send the prompt below. A file path works even if the attachment picker does not offer audio, provided the session can read local files and return sound.

> $music-critique Listen through "recordings/take.wav". Which moment would you replay and why? Tell me if any section was unavailable.

**CLI** — From the project root run `codex`. Paste the next prompt into the interactive session so the shell leaves the dollar sign intact.

> $music-critique Review "recordings/take.wav" from start to finish. Give me one timestamp where your expectation changed. Stop if you cannot hear audio.

## ChatGPT Work

If available, open **Skills → Add → Upload from your computer**. Review the contents first and follow the file picker and workspace scan. Acceptance of this particular archive in Work is unverified. See [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

For a trial without installation, attach [SKILL.md](../skills/music-critique/SKILL.md) and the [English](../skills/music-critique/references/origin.en.md) or [Korean](../skills/music-critique/references/origin.ko.md) conversation. In either case use **+** to attach the WAV itself. A local path alone is insufficient in a remote chat. [Audio availability](https://help.openai.com/en/articles/8555545-uploading-files-audio-and-videos-to-chatgpt) depends on the model, plan and workspace.

> Use music-critique and its origin conversation to review the attached recording. Listen through the ending. Identify one detail I might miss. If you received only text, say so.

## Compare, save and share in any client

> Replay 0:10–0:15 and 0:35–0:40 back to back. What changes at the end of each phrase? Check again with four seconds of lead-in. Separate what you hear from what you infer.

> Save the full review as a new UTF-8 Markdown file named take-review.md. Preserve existing files. If you cannot write here, give me Markdown to copy.

Check the times against the original. Read a [sample reply](discussion.md), then [share your music review](https://github.com/dnrjke/music-critique/discussions/1) with two timestamps and one observation. Leave out private paths, recordings and credentials.

## When sound is missing

- Direct uploads require no local Python. Try a short decodable WAV and check whether the session can revisit the ending. If replay is unavailable, attach two labeled excerpts and give their original start times.
- For local files, check the working directory, read access and Python environment. From the installed folder run `python -c "import soundfile, scipy, numpy"`. See the [helper instructions](../skills/music-critique/references/listening.md). Each call fits 23 seconds total. Shorten dropped clips. Keep a log of original offsets and overlap adjacent clips.
- The helper emits encoded WAV. The client must return it to the model as audio. A transcript, successful conversion or printed base64 cannot establish listening. If sound never arrives, switch to an audio-capable session. Check stereo and high frequencies against the original.

## Evidence as of 2026-12-13 KST

| Client | Windows | macOS | Linux | Full listen / replay |
|---|---|---|---|---|
| Codex with tool audio, desktop vs CLI unrecorded | [Six trials](trials.md) | Untested | Untested | Yes / yes |
| Codex desktop specifically | Untested separately | Untested | Untested | Unknown / unknown |
| Codex CLI specifically | Untested separately | Untested | Untested | Unknown / unknown |
| ChatGPT Work uploads | Untested | Untested | Untested | Unknown / unknown |

The trial model IDs were unrecorded. A separate Windows Codex session (GPT-6 family, exact build and client version unverified) used Python 3.13.2, soundfile 0.13.1 and SciPy 1.16.1. From a freshly extracted skill ZIP, the helper delivered all six seconds of a synthetic WAV. Replaying seconds 2 and 5 together reproduced the higher and lower endings. A FLAC check covered the opening eight seconds of Mozart’s K. 550, movement III, then 0–3 and 5–8 seconds joined together. Automatic discovery and a new full-song review remain untested in that session.
