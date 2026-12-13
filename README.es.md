# music-critique

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md)

Un skill de crítica musical para sesiones de Codex que pueden escuchar audio. Escucha la pieza entera, compara dos pasajes y te indica dónde volver a escuchar.

Ejecuta `codex` y pega esta línea en **el chat de Codex CLI**.

```text
$skill-installer Instala el skill desde https://github.com/dnrjke/music-critique/tree/main/skills/music-critique y comprueba las dependencias de Python para escuchar archivos locales. Propón instalar las que falten.
```

Si el skill no aparece, reinicia Codex. [Instalación manual y ayuda con el audio (inglés)](docs/setup.md)

## Escucha 22 segundos de *Floe*, de Philip Glass

Tararea la melodía lenta al principio de cada fragmento. Por encima empieza a subir una ráfaga de notas. **¿Hasta dónde consigues seguir tarareando la melodía lenta cuando entran las notas rápidas?**

**[▶ 0:24–0:35](https://www.youtube.com/watch?v=P_GF5XS9ImQ&t=24s)**　·　**[▶ 4:11–4:22](https://www.youtube.com/watch?v=P_GF5XS9ImQ&t=251s)**　 11 segundos cada uno

*Philip Glass Ensemble · Glassworks · Sony Classical / YouTube · Los tiempos pueden variar según la grabación.*

<details>
<summary>Qué oyó la IA · fragmento traducido del francés</summary>

> La primera vez, en cuanto empiezan esas pequeñas subidas, pierdo el hilo de la frase lenta. La segunda puedo seguir cantándola. Hasta oigo cambiar la nota de abajo mientras arriba se repiten las subidas. Esta vez el grave tarda hasta el 4:30 en arrastrarlo todo.
>
> Es mi pasaje favorito. Durante unos segundos más puedo elegir a qué velocidad escuchar.

La crítica vuelve a buscar esa nota lenta al final. Escucha desde **[5:49](https://www.youtube.com/watch?v=P_GF5XS9ImQ&t=349s)**. Cuando la carrera se detiene en 5:56, ¿qué sonido esperas oír?

[Leer la crítica completa en francés y las notas de escucha](examples/floe.fr.md)

</details>

Para una escucha más larga, lee la [reseña en coreano de las ocho pistas de *Koyaanisqatsi* de Philip Glass (1:13:22)](examples/koyaanisqatsi.ko.md).

## Prueba con una pieza que conozcas

```text
$music-critique "recordings/take.wav" Escribe una crítica de esta pieza en español.
```

Tras instalarlo, cambia la ruta por la de un archivo del proyecto. Usa una grabación que puedas compartir con el servicio de IA. El modelo necesita recibir el sonido.

[¿Lo oyes de otra manera? Comparte dos momentos y tu impresión](https://github.com/dnrjke/music-critique/discussions/1)

---

[Más críticas](examples/README.md) · [Conversación inicial](skills/music-critique/references/origin.en.md) · [Pruebas de escucha](docs/trials.md) · [MIT / CC BY 4.0](skills/music-critique/LICENSE.txt)
