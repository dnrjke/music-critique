# music-critique

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md)

Un skill pour la critique musicale dans Codex. Dans une session capable de recevoir le son, il écoute le morceau en entier, rapproche deux passages et vous dit où reprendre l’écoute.

Lancez `codex`, puis collez cette ligne dans **la conversation de Codex CLI**.

```text
$skill-installer Installe le skill depuis https://github.com/dnrjke/music-critique/tree/main/skills/music-critique et vérifie les dépendances Python pour l’écoute locale. Propose d’installer celles qui manquent.
```

Si le skill n’apparaît pas, relancez Codex. [Installation manuelle et aide audio (anglais)](docs/setup.md)

## Écoutez 22 secondes de *Floe* de Philip Glass

Fredonnez la phrase lente au début de chaque extrait. Des notes rapides montent par petits bonds. **Jusqu’où arrivez-vous à chanter la phrase lente une fois les arpèges lancés ?**

**[▶ 0:24–0:35](https://www.youtube.com/watch?v=P_GF5XS9ImQ&t=24s)**　·　**[▶ 4:11–4:22](https://www.youtube.com/watch?v=P_GF5XS9ImQ&t=251s)**　 11 secondes par extrait

*Philip Glass Ensemble · Glassworks · Sony Classical / YouTube · Les repères varient selon la version.*

<details>
<summary>Découvrir ce que l’IA a entendu · extrait de la critique</summary>

> Dans le premier passage, une fois les petites montées lancées, je perds la trace de la phrase lente. Dans le second, je peux continuer à la chanter. J’entends même la note du dessous changer pendant que les petites montées insistent au-dessus. Cette fois, il faut attendre **4:30** environ pour que le grave emporte tout.
>
> C’est le passage que je préfère. On a quelques secondes de plus pour éprouver une sensation assez rare, celle de pouvoir choisir à quelle vitesse écouter.

La critique revient à cette note lente à la toute fin. Reprenez à **[5:49](https://www.youtube.com/watch?v=P_GF5XS9ImQ&t=349s)**. Quand la course s’interrompt à 5:56, quelle note attendez-vous ?

[Lire la critique intégrale et les conditions d’écoute](examples/floe.fr.md)

</details>

Pour une écoute plus longue, découvrez la [critique en coréen des huit morceaux de *Koyaanisqatsi* de Philip Glass (1 h 13 min 22 s)](examples/koyaanisqatsi.ko.md).

## Essayez avec un morceau familier

```text
$music-critique "recordings/take.wav" Écris une critique de ce morceau en français.
```

Après installation, remplacez le chemin par celui d’un fichier du projet. Choisissez un enregistrement que vous pouvez partager avec le service d’IA. Le modèle doit pouvoir entendre le son.

[Une autre impression ? Partagez deux repères et votre lecture](https://github.com/dnrjke/music-critique/discussions/1)

---

[Autres critiques](examples/README.md) · [Dialogue initial](skills/music-critique/references/origin.en.md) · [Essais d’écoute](docs/trials.md) · [MIT / CC BY 4.0](skills/music-critique/LICENSE.txt)
