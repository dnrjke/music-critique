# music-critique

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md)

한 곡을 끝까지 듣고, 멀리 떨어진 두 대목을 나란히 들려주듯 풀어 쓰는 Codex용 음악 평론 스킬입니다.

`codex`를 실행한 뒤 **Codex CLI 대화창에 아래 한 줄을 붙여넣으세요.**

```text
$skill-installer https://github.com/dnrjke/music-critique/tree/main/skills/music-critique 에서 스킬을 설치하고 로컬 청취에 필요한 Python 패키지를 확인해 줘. 빠진 게 있으면 설치를 제안해 줘.
```

스킬이 보이지 않으면 Codex를 다시 여세요. [수동 설치와 오디오 문제 해결(영문)](docs/setup.md)

## 필립 글래스의 *Floe*에서 22초만 들어보세요

두 구간 모두 느린 선율 위로 빠른 음들이 계단처럼 올라옵니다. 처음부터 느린 쪽을 작게 흥얼거려 보세요. **빠른 음들이 들어온 뒤에도 어디까지 따라 부를 수 있나요?**

**[▶ 0:24–0:35](https://www.youtube.com/watch?v=P_GF5XS9ImQ&t=24s)**　·　**[▶ 4:11–4:22](https://www.youtube.com/watch?v=P_GF5XS9ImQ&t=251s)**　 각각 11초

*Philip Glass Ensemble · Glassworks · Sony Classical / YouTube · 녹음에 따라 시각이 조금 다를 수 있습니다.*

<details>
<summary>AI는 어디까지 따라 불렀을까? · 프랑스어 평론 발췌 번역</summary>

> 처음엔 짧게 치고 올라가는 음들이 들리자마자 느린 선율을 놓친다. 두 번째는 계속 따라 부를 수 있다. 위에서 같은 가락이 몇 번이고 솟아오르는 동안 아래쪽 음이 바뀌는 것까지 들린다. 이번에는 4:30쯤 돼서야 저음이 모든 걸 휩쓸어 간다.
>
> 이 대목이 가장 좋다. 몇 초 동안은 내가 어느 속도로 들을지 고를 수 있다.

평론은 이 느린 음을 곡 끝에서 한 번 더 찾습니다. **[5:49](https://www.youtube.com/watch?v=P_GF5XS9ImQ&t=349s)**부터 들어보세요. 질주가 뚝 끊기는 5:56, 그다음에 어떤 소리를 기다리셨나요?

[프랑스어 평론 전문과 청취 기록 읽기](examples/floe.fr.md)

</details>

장편 음악도 들어봤습니다. [필립 글래스 《Koyaanisqatsi》 8곡 전곡 평론 읽기 (1시간 13분 22초)](examples/koyaanisqatsi.ko.md)

## 잘 아는 곡으로 해보기

```text
$music-critique "recordings/take.wav" 이 곡 평론해 줘.
```

위 경로를 프로젝트 안의 음원으로 바꾸세요. 음원이 AI 서비스에 전송될 수 있으니 공유 가능한 곡을 사용하세요. 모델이 실제로 소리를 들을 수 있는 세션이 필요합니다.

[다르게 들렸다면 두 시각과 함께 감상 나누기](https://github.com/dnrjke/music-critique/discussions/1)

---

[다른 평론](examples/README.md) · [스킬이 시작된 대화](skills/music-critique/references/origin.ko.md) · [시운전 기록](docs/trials.md) · [MIT / CC BY 4.0](skills/music-critique/LICENSE.txt)
