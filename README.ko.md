# music-critique

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md)

[전체 소스 ZIP](https://github.com/dnrjke/music-critique/archive/refs/heads/main.zip) · [환경별 설치와 청취 확인(영문)](docs/setup.md) · [평론 공유하기](https://github.com/dnrjke/music-critique/discussions/1)

[장르별 시운전 6편과 추론 설정](docs/trials.md)

[평론 예시](examples/README.md)

**잘 아는 곡에서 다시 듣고 싶은 순간을 찾아보세요.**

같은 외침이 네 번 나오는데 세 번째에만 마지막 모음이 픽 꺾입니다. 그 작은 차이가 왜 그렇게 반가웠을까요? [Viyella’s Nightmare 평론](examples/viyellas-nightmare.ko.md)에서 0:57, 2:13, 3:24, 4:04를 비교해 보세요.

## 설치 없이 시도하기

음악을 직접 들을 수 있는 세션에 공유 권한이 있는 음원과 [스킬 지침](skills/music-critique/SKILL.md), [한국어 기원 대화](skills/music-critique/references/origin.ko.md)를 함께 첨부하세요. GitHub 파일 화면의 Raw 다운로드 버튼으로 문서를 받을 수 있습니다.

> 첨부한 지침과 기원 대화에 따라 이 곡을 평론해 줘. 딱 한 번 더 듣는다면 어디부터 들을지, 그 이유를 앞뒤 소리와 함께 설명해 줘. 직접 들을 수 없다면 알려 줘.

첨부 방식은 실험적입니다. 파일을 받을 수 있어도 소리가 모델에 전달되지 않거나 구간을 다시 듣기 어려울 수 있습니다.

## Codex에 설치하기

Codex에 아래처럼 요청하세요.

```text
$skill-installer https://github.com/dnrjke/music-critique/tree/main/skills/music-critique 에서 스킬을 설치해 줘.
```

또는 [ZIP](https://github.com/dnrjke/music-critique/archive/refs/heads/main.zip)을 풀고 내부의 `skills/music-critique` 폴더를 하위 폴더째 `$HOME/.agents/skills/music-critique`에 복사하세요. 기존 개인용 스킬이 있다면 먼저 백업하세요.

로컬 파일을 구간별로 들으려면 설치한 스킬 폴더에서 `python -m pip install -r scripts/requirements.txt`를 실행하세요. Codex를 다시 열고 읽을 수 있는 파일을 지정하세요.

```text
$music-critique "음악/내 곡.wav" 평론해 줘. 마지막에 처음과 닮은 소리가 들리는데 같이 비교해 줘.
```

전체 소스에서 복사한 뒤 설치 폴더 바로 아래에 `SKILL.md`가 있는지 확인하세요.

데스크톱에서는 프로젝트를 열고, CLI에서는 프로젝트 폴더에서 `codex`를 실행한 뒤 위 요청을 입력하세요. ChatGPT Work에서 **Skills → Add → Upload from your computer**가 보이면 스킬을 검토하고 화면 안내를 따르세요. 이 ZIP의 Work 설치는 미검증입니다. 설치 없이 시도할 때는 위의 문서 두 개와 음원을 **+**로 첨부하세요.

답변은 채팅으로 받습니다. 예를 들어 45초 이상인 곡으로 이렇게 이어가세요.

> 0:10–0:15와 0:35–0:40을 붙여 듣고 두 구절의 끝을 비교해 줘. 각각 4초 앞부터 다시 들어도 같은 인상인지 알려 줘. 평론 전문을 기존 파일을 덮어쓰지 않고 새 Markdown 파일로 저장해 줘. 저장할 수 없으면 복사할 본문을 줘.

## 이 스킬이 시작된 곳

[기원 대화](skills/music-critique/references/origin.ko.md)의 15번과 23번은 같은 곡의 평론입니다. 그 사이에 사용자가 던진 질문이 다음 감상을 어떻게 바꾸었는지 읽어 보세요. 당시 연구 노트의 핵심 예시도 포함되어 있어 다른 프로젝트가 필요 없습니다.

## 한계와 개인정보

Windows용 Codex에서 도구가 소리를 모델에 전달하는 방식으로 원본을 사용했습니다. 모델 이름만으로 호환성을 판단할 수 없습니다. 로컬 도구는 회당 합계 23초까지 16 kHz 모노로 변환하므로 공간감과 고역에 한계가 있습니다. 평론 속 악기나 반복 관계는 원곡에서 확인하세요.

변환 도구 자체에는 네트워크 통신이 없지만 AI 서비스에 음원과 텍스트가 전달될 수 있습니다. 미공개 음원은 서비스의 데이터 처리 정책을 먼저 확인하세요. 저장소에 음원은 포함되지 않습니다.

## 라이선스

스킬 지침, 코드, 청취 가이드, 테스트와 설정에는 [MIT](LICENSE)를 적용합니다. 기원 대화, 평론, 예시와 프로젝트 문서에는 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)을 적용합니다. [저작자 표시와 적용 범위](skills/music-critique/LICENSE.txt)를 확인하세요.
