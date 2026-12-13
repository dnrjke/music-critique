# music-critique

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md)

A Codex skill for music reviews. Give it a recording and an audio-capable session. It listens through the piece, replays passages side by side and tells you where to put the needle back.

Paste this line into the **Codex CLI chat** after starting `codex`.

```text
$skill-installer Install https://github.com/dnrjke/music-critique/tree/main/skills/music-critique and check the local audio helper's Python requirements. Offer to install anything missing.
```

Restart Codex if the skill doesn’t appear. [Manual install and playback help](docs/setup.md)

## Try 22 seconds of Philip Glass’s *Floe*

Hum along with the slow line in each clip. A flurry of quick notes climbs over it. **How long can you keep singing the slow part once the fast notes start?**

**[▶ 0:24–0:35](https://www.youtube.com/watch?v=P_GF5XS9ImQ&t=24s)**　·　**[▶ 4:11–4:22](https://www.youtube.com/watch?v=P_GF5XS9ImQ&t=251s)**　 11 seconds each

*Philip Glass Ensemble · Glassworks · Sony Classical / YouTube · Timings may vary by recording.*

<details>
<summary>Read what the AI heard · translated from the French review</summary>

> In the first passage, once those little runs start, I lose track of the slow phrase. In the second, I can keep singing it. I can even hear the note underneath change as the runs keep coming above it. This time it takes until about 4:30 for the bass to sweep everything away.
>
> That’s my favorite part. For a few extra seconds I get to choose how fast to listen.

The review comes back to that slow note at the very end. Play from **[5:49](https://www.youtube.com/watch?v=P_GF5XS9ImQ&t=349s)**. When the rush stops at 5:56, what sound do you find yourself waiting for?

[Read the full French review and listening notes](examples/floe.fr.md)

</details>

For a longer listen, see the [Korean review of all eight tracks on Philip Glass’s *Koyaanisqatsi* (1:13:22)](examples/koyaanisqatsi.ko.md).

## Try a track you know

```text
$music-critique "recordings/take.wav" Write a review of this piece.
```

After setup, replace the path with a file in your project. Use music you can share with your AI provider. The session needs to receive sound to write a review.

[Heard it differently? Share two timestamps and your take](https://github.com/dnrjke/music-critique/discussions/1)

---

[More reviews](examples/README.md) · [The conversation behind the skill](skills/music-critique/references/origin.en.md) · [Listening trials](docs/trials.md) · [MIT / CC BY 4.0](skills/music-critique/LICENSE.txt)
