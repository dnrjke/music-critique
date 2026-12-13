# music-critique

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md)

[Sources complètes en ZIP](https://github.com/dnrjke/music-critique/archive/refs/heads/main.zip) · [Installation et écoute (anglais)](docs/setup.md) · [Partager une critique](https://github.com/dnrjke/music-critique/discussions/1)

[Six essais d’écoute](docs/trials.md) · [Lire la critique de Floe](examples/floe.fr.md)

**À quelle seconde reprendriez-vous un morceau que vous connaissez par cœur ?**

Dans une session capable d’écouter de la musique, joignez un enregistrement que vous avez le droit de partager, les [consignes](skills/music-critique/SKILL.md) et la [traduction anglaise du dialogue initial](skills/music-critique/references/origin.en.md). Demandez une critique en français à partir des deux documents. Une transcription seule ne permet pas d’écouter l’interprétation.

## Installation dans Codex

```text
$skill-installer https://github.com/dnrjke/music-critique/tree/main/skills/music-critique
```

Vous pouvez aussi extraire le [ZIP](https://github.com/dnrjke/music-critique/archive/refs/heads/main.zip) et copier `skills/music-critique` dans `$HOME/.agents/skills/music-critique`. Pour découper des extraits locaux, exécutez `python -m pip install -r scripts/requirements.txt` dans le dossier installé et relancez Codex. La réponse apparaît dans la conversation. Demandez une copie pour la sauvegarder. Le dialogue de référence est disponible en coréen et en anglais.

```text
$music-critique "music/song.flac" Écoute tout le morceau et écris une critique en français. Compare deux refrains et indique à quel moment tu reviendrais.
```

L’outil local traite jusqu’à 23 secondes par appel en mono à 16 kHz. La spatialisation et les aigus perdent en précision. L’outil lui-même ne se connecte pas à Internet, mais le service d’IA peut recevoir le son et le texte. Code et consignes sous [MIT](LICENSE). Dialogue, critiques et documentation sous [CC BY 4.0](skills/music-critique/LICENSE.txt).

[Exemples](examples/README.md)
