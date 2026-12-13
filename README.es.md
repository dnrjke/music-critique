# music-critique

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md)

[Código fuente completo en ZIP](https://github.com/dnrjke/music-critique/archive/refs/heads/main.zip) · [Configuración y reproducción (inglés)](docs/setup.md) · [Comparte tu crítica](https://github.com/dnrjke/music-critique/discussions/1)

[Seis pruebas de escucha](docs/trials.md) · [Ejemplos](examples/README.md)

**Si volvieras a escuchar una canción que conoces de memoria, ¿por dónde empezarías?**

En una sesión que pueda escuchar música, adjunta una grabación que tengas permiso para compartir, las [instrucciones](skills/music-critique/SKILL.md) y la [conversación original en traducción inglesa](skills/music-critique/references/origin.en.md). Pide una crítica en español siguiendo ambos documentos. Si solo llega la transcripción, el modelo no podrá escuchar la interpretación.

## Instalación en Codex

```text
$skill-installer https://github.com/dnrjke/music-critique/tree/main/skills/music-critique
```

También puedes descomprimir el [ZIP](https://github.com/dnrjke/music-critique/archive/refs/heads/main.zip) y copiar `skills/music-critique` en `$HOME/.agents/skills/music-critique`. Para extraer fragmentos locales, ejecuta `python -m pip install -r scripts/requirements.txt` en la carpeta instalada y reinicia Codex. La respuesta aparece en el chat. Pide una copia si quieres guardarla. La conversación de referencia está en coreano e inglés.

```text
$music-critique "music/song.flac" Escucha la canción entera y escribe una crítica en español. Compara dos estribillos e indica a qué segundo volverías.
```

La herramienta local procesa hasta 23 segundos por llamada en mono a 16 kHz. Se pierden detalles espaciales y agudos. No se conecta a internet por sí sola, pero el servicio de IA puede recibir el audio y el texto. Código e instrucciones bajo [MIT](LICENSE). Conversación, críticas y documentación bajo [CC BY 4.0](skills/music-critique/LICENSE.txt).

[Ejemplos](examples/README.md)
