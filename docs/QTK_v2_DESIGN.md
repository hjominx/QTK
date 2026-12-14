# QTK v2 설계 문서

작성일: 2026-12-14 · 대상 브랜치: `claude/brave-johnson-5kiplv` · 상태: 제안(검토 필요)

---

## 0. 요약

**지금 상태.** v1(2026-06-04 커밋 4개)은 기말 발표용 패키지로 완결되어 있다. EVK QRNG 분석,
CHSH 데모, 백서, 실험 지시서 DOCX, 12장짜리 발표 자료가 있다. 다만 **코드로 재현할 수 없다**:
원본 `.bin` 파일이 레포에 없고, 스크립트는 macOS 절대경로를 하드코딩하고 있으며, 테스트·의존성
명세·덱 빌드 도구도 없다.

**가장 큰 문제.** 데모의 판정 규칙인 `S > 2 → PASS`는 보안 판정으로서 성립하지 않는다.
이번에 수치로 확인한 결과(§2.1):

| 상대 | 현재 규칙(`S>2`) 통과율 |
|---|---|
| 현재 "Fake" 모델(코드 그대로, seed 2,000회) | **6.7%** |
| 최적 고전(LHV) 공격자, S≈2.00 | **52%** |
| 설정 (x,y)를 둘 다 받는 복제 토큰 | **100%** (S = 4.0, 정품보다 높음) |
| 같은 challenge를 재사용하는 재전송 공격 | **100%** (현재 데모는 매번 같은 비트를 씀) |

**v2 방향(권장).** "정품은 통과, 위조는 거부"를 보여 주는 데모에서
**"어떤 가정이 깨지면 어떤 위조가 통과하는지"를 정량적으로 보여 주는 Bell-CHSH 검증기 + 공격 실험실**로
옮겨 간다. 그러면 QRNG 품질이 인증의 안전성에 직접 연결되는데, 이 연결이 v1에서 빠져 있던 고리다.

---

## 1. 진행상황 점검

### 1.1 레포 구성 (v1)

| 영역 | 파일 | 상태 |
|---|---|---|
| QRNG 분석 | `scripts/analyze_qrng.py` | 동작함. p(1), Shannon 엔트로피, 히스토그램, longest run, monobit |
| 실험 집계 | `scripts/generate_experiment_assets.py` | A/B/C 조건 집계와 그림 4장. **macOS 절대경로 하드코딩** |
| CHSH 데모 | `scripts/qtoken_chsh_demo.py` | 동작함. 목표 상관값을 정해 둔 genuine/fake 시뮬레이터 |
| 실험 지시서 | `build_lab_instruction.py` → `docs/*.docx` | 실험 전날용. 역할이 끝남 |
| 백서 | `WHITEPAPER.md` (v0.1) | 범위 제한 문구가 잘 되어 있음. 보안 모델에 구멍이 있음(§2.1-C) |
| 발표 | `presentation_src/slides/*.mjs`, `docs/*.pptx` | 12장. **빌드 스크립트·도구가 레포에 없음** |
| 결과 | `results/evk_experiment`, `results/qrng_teamC`, `results/qtoken_demo` | JSON과 PNG만 있고 원본 데이터는 없음 |

### 1.2 실험 결과 요약 (커밋된 JSON 기준)

| 데이터 | 크기 | p(1) | Shannon (bits/byte) | MCV min-entropy* (bits/byte) | monobit p |
|---|---|---|---|---|---|
| evk_A | 1 MiB | 0.499873 | 7.9998 | 7.894 | 0.46 |
| evk_C | 1 MiB | 0.500170 | 7.9998 | 7.861 | 0.33 |
| evk_B_01..10 | 100 KiB × 10 | 0.49940 ~ 0.50129 | 7.998 (평균) | 7.630 (평균) | 0.019 ~ 0.92 |
| **qrng_teamC** | 1 MiB | **0.502622** | 7.9994 | 7.836 | **4.4 × 10⁻⁵²** |

\* NIST SP 800-90B의 MCV(Most Common Value) 추정식을 커밋된 `byte_count_max`에 적용해 이번에 계산했다.
B 파일의 값이 낮은 것은 표본이 작아 신뢰구간 항이 커지기 때문이다.

**이상 징후: teamC 파일.** 8,388,608비트에서 p(1)=0.50262는 z ≈ 15.2σ이므로 명백한 편향이다.
EVK A/B/C와 출처가 다른 파일로 보이며(경로 `qrng_teamC_1MB.bin`), 실험 지시서 DOCX의 그림이
이 파일로 만들어졌다. 백서의 원칙("놀라운 결과를 조용히 고치지 말고 기록할 것")에 따라
v2에서는 이 파일을 **편향 소스 사례**로 공식 기록하고, 추출기(extractor)의 before/after 시연에 쓴다(§6.4).

B_04의 p=0.019는 문제가 아니다. 독립 파일 10개 가운데 하나 이상이 0.05 아래로 나올 확률은 약 40%다.
v2에서는 p-value 분포의 균일성 검정으로 이를 다룬다.

### 1.3 품질 부채

- **재현 불가**: 원본 `.bin`이 없고 `DATA_DIR`이 `/Users/...`로 하드코딩되어 있다.
- **중복 코드**: `load_font`, `longest_run`, `monobit_pvalue`가 스크립트 3개에 복사되어 있다.
  `longest_run`은 순수 Python 루프라서 8M비트에서 느리다.
- **폰트**: macOS 경로만 찾기 때문에 Linux와 CI에서는 비트맵 기본 폰트로 그려진다.
- **패키징 없음**: `requirements.txt`·`pyproject.toml`·테스트·CI가 없다.
- **README 불일치**: 존재하지 않는 `assets/`를 언급한다. 파일명 규칙이 `evk_A_1MB`와 `qtoken_A_1MiB`로 섞여 있다.
- **덱**: 슬라이드 8("x = b0, y = b1")과 슬라이드 9(CHSH 식, `|S| ≤ 2`)에서 텍스트가 줄바꿈되어 깨진다.
  덱 빌드 도구(Codex artifact-tool)가 레포 밖에 있다.
- `ql_preview/`는 Quick Look 미리보기 산출물이므로 삭제해도 된다.

---

## 2. 핵심 문제 분석

### 2.1 판정 로직의 구조적 결함

재현 스크립트는 기존 `chsh()`·`make_records()`를 그대로 import했고, 설정 비트는 균등 난수 10,000라운드를 썼다.

**A. 임계값에 통계적 여유가 없다.**
10,000라운드에서 S 추정치의 표준편차는 약 0.03이다. 그래서 S≈1.95인 "fake" 모델도
6.7% 확률로 `S>2`를 넘는다. 고전 한계에 정확히 붙은 최적 LHV 공격자는 동전 던지기 수준(52%)으로 통과한다.
→ 판정은 "S가 2보다 큰가"가 아니라 **"LHV 가설 하에서 이 결과가 나올 확률(p-value)이 목표 FAR 이하인가"**로 바뀌어야 한다.

**B. "Fake" 모델이 허수아비다.**
현재 fake 모델은 목표 상관값을 E=0.5로 낮춰 둔 것일 뿐, 공격자가 실제로 할 수 있는 최선의 전략이 아니다.
보안 주장은 최적 공격자를 상대로 해야 의미가 있다.

**C. 단일 토큰 구조에서는 Bell 부등식이 성립하지 않는다 (가장 중요).**
CHSH 한계 |S| ≤ 2는 **Alice 쪽 장치가 y를 모르고 Bob 쪽 장치가 x를 모른다**는 가정(no-signaling 또는 locality)에서만 성립한다.
백서의 사용자 스토리(§4.3)는 "토큰이 challenge를 받아 응답을 돌려준다"이다.
토큰 하나가 (x, y)를 모두 받는다면, 고전 복제품은 `a ⊕ b = x·y`를 출력하기만 하면 매 라운드 이긴다(S = 4).
**정품보다 더 확실하게 통과한다.**
→ 제품 개념에서 **측정 장치 둘이 서로 격리되어 있다는 가정**을 명시하고, 검증기 구조가 그 가정을 강제하도록 해야 한다.

**D. Challenge를 재사용한다 (anti-replay 부재).**
`load_settings()`는 항상 `bits[:rounds*2]`를 쓴다. 따라서 모든 세션의 challenge 수열이 같다.
한 번 엿본 공격자는 다음 세션의 설정을 미리 알고, 미리 아는 설정 앞에서 Bell 테스트는 무력해진다(S → 4).
→ QRNG 비트는 **한 번 쓰면 다시 쓰지 않는 풀(pool)**에서 꺼내야 한다.

**E. QRNG와 인증 사이의 연결이 서사로만 존재한다.**
v1에서 QRNG 분석과 CHSH 데모는 같은 파일을 쓴다는 점 말고는 이어져 있지 않다.
QRNG가 편향되었거나 예측 가능할 때 인증에 무슨 일이 생기는지를 보여 주는 실험이 없다.
v2의 공격 실험실(§5)이 이 고리를 정량화한다.

### 2.2 이 문제들이 오히려 기회인 이유

A~E는 모두 Bell 테스트의 잘 알려진 "구멍(loophole)"과 대응한다.
| 결함 | 대응하는 개념 |
|---|---|
| A | 유한 통계 문제 |
| C | locality loophole |
| D | measurement-independence (freedom-of-choice) |
| §5의 탐지효율 공격 | detection loophole |
| §5의 기억 공격 | memory loophole |

v2가 이들을 "가정 → 공격 → 대응" 매트릭스로 보여 주면, 학부 수준에서 드물게 **과학적으로 정확하면서 시각적으로도 강한** 결과물이 된다.

---

## 3. v2 목표와 범위

### 3.1 목표

1. **재현성**: `make reproduce` 한 번으로 v1의 모든 수치·그림을 원본 데이터에서 다시 만든다.
2. **올바른 검증기**: 통계적으로 정당한 판정, 곧 LHV 가설에 대한 p-value와 목표 FAR·FRR을 갖춘다.
3. **공격 실험실**: 적대자 6종 × 보안 가정 4개 매트릭스로 각 가정의 필요성을 시연한다.
4. **QRNG ↔ 인증 결합**: 신선한 비트 풀, 편향 보정, 건강성 테스트, 추출기를 둔다.
5. **시연 앱**: 위 기능을 한 화면에서 조작할 수 있는 Streamlit 대시보드와 자동 리포트를 만든다.

### 3.2 비목표 (주장하지 않는 것)

- 실제 얽힘 광원이나 큐비트 하드웨어 구현 (§8 M5는 데이터가 있을 경우의 선택 사항)
- device-independent 보안 증명, 상용 제품 수준의 보안 주장
- NIST SP 800-22/90B "인증 통과" 주장. 일부 테스트를 구현할 뿐 공식 인증은 아니다.

### 3.3 v2의 한 줄 메시지

> Bell-CHSH 인증은 **네 가지 가정**(격리, 신선한 설정, 탐지 처리, 유한 통계)이 지켜질 때만 의미가 있다.
> QTK v2는 각 가정을 깨면 위조 토큰이 실제로 통과한다는 것을 보여 주고, QRNG가 그중 "신선한 설정"을
> 책임진다는 것을 정량적으로 연결한다.

---

## 4. 보안 모델

### 4.1 등장 주체

```text
               ┌──────────── Verifier (은행/서버) ────────────┐
QRNG pool ───▶ │ settings x_i, y_i  (매 라운드 2비트, 재사용 금지) │
               └───────┬───────────────────────────┬─────────┘
                       │ x_i only                  │ y_i only
                 ┌─────▼─────┐   (격리: 통신 불가)   ┌─────▼─────┐
                 │  Box A    │  ~~~~~~~~~~~~~~~~~  │  Box B    │
                 │ (Alice)   │   shared state/λ    │  (Bob)    │
                 └─────┬─────┘                     └─────┬─────┘
                       │ a_i ∈ {0,1,⊥}                   │ b_i ∈ {0,1,⊥}
                       └───────────────▶ Verifier ◀──────┘
                                    transcript → p-value → PASS/REJECT
```

제품 해석: 장기적으로는 Box A = 사용자 토큰, Box B = 검증기 측 측정국이며 둘이 얽힘을 공유한다.
이 구조에는 양자 채널이나 양자 메모리가 필요하므로 **v2는 이 구조의 검증 로직을 시뮬레이션**한다.
백서 v0.2에서는 "토큰 하나가 (x, y)를 다 받는" 그림을 이 그림으로 바꾼다.

### 4.2 보안 가정 (검증기 설정에서 켜고 끌 수 있게 구현)

| ID | 가정 | 깨지면 | 코드에서의 표현 |
|---|---|---|---|
| **A1 격리** | Box A는 y를, Box B는 x를 모른다 | 신호 공격자가 S=4 | `isolation: bool`. 꺼지면 상대 설정이 누출됨 |
| **A2 신선한 설정** | 설정은 예측 불가능하고 재사용되지 않는다 | 예측·재전송 공격 통과 | `settings_source: pool \| prng(seed) \| replay(offset)` |
| **A3 탐지 처리** | 무응답(⊥)을 버리지 않고 고정값으로 처리한다 | 탐지효율 공격 통과 | `no_click: assign \| discard` |
| **A4 유한 통계** | 판정은 LHV 가설에 대한 p-value로 한다 | LHV가 확률적으로 통과 | `decision: naive_S>2 \| hoeffding \| binomial` |

---

## 5. 통계 설계

### 5.1 CHSH game 형식으로 판정한다

라운드마다 승리 조건은 `a ⊕ b = x·y`이다. 설정이 균등하면 승률 ω와 S는 `S = 8ω − 4` 관계에 있다.

| 모델 | ω | S |
|---|---|---|
| LHV 최대 | 0.75 | 2 |
| 양자 최대 | cos²(π/8) ≈ 0.8536 | 2√2 |
| 가시도 V | 0.5 + V·√2/4 | 2√2·V |

승리 여부는 0/1 변수이므로 집중 부등식을 바로 쓸 수 있다. 이 점에서 E값 네 개를 따로 추정하는 것보다 깔끔하다.

### 5.2 p-value (기억 공격까지 포함)

설정이 매 라운드 새로 균등하게 뽑히면(A2), 과거 이력을 기억하는 LHV라도 각 라운드의 조건부 승률은 0.75 이하다.
그래서 승리 수는 Bin(n, 0.75)에 확률적으로 지배된다(Gill 2003의 마팅게일 논증).

- 기본: `p ≤ P[Bin(n, 0.75) ≥ W]` (정확한 이항 꼬리)
- 해석용 보조: Azuma–Hoeffding `p ≤ exp(−2n(ŵ − 0.75)²)`
- 판정: `p ≤ α_FAR`이면 PASS. 기본값은 `α_FAR = 10⁻⁶`이며 설정 가능하다.

### 5.3 라운드 수 설계 (제품 파라미터)

Hoeffding 근사, 임계값은 0.75와 ω의 중간, FAR·FRR ≤ 10⁻⁶ 기준:

| 가시도 V | S | 필요 라운드 |
|---|---|---|
| 1.00 | 2.828 | ~2,600 |
| 0.95 (v1 genuine과 비슷) | 2.687 | ~3,700 |
| 0.90 | 2.546 | ~5,900 |
| 0.85 | 2.404 | ~10,800 |
| 0.80 | 2.263 | ~25,600 |
| 0.75 | 2.121 | ~120,000 |

이 표 자체가 제품 지표다. **장비 품질(V)이 곧 인증 지연시간을 결정한다.**
v2에서는 정확한 이항 계산으로 표와 곡선을 다시 만든다. 이항 계산값은 위 표보다 작게 나온다.

### 5.4 설정 편향 보정

설정 분포가 균등하지 않으면 LHV 승률 상한은 `1 − min_{x,y} P(x,y)`가 된다.
teamC 수준의 편향(p(1)=0.5026)이라면 0.7526이다.
v2는 둘 중 하나로 처리한다.
1. 추출기를 거친 설정만 쓴다(ε-균등 → 상한 0.75+ε).
2. 상한을 보수적으로 보정해 p-value를 계산한다.

이 계산이 QRNG 품질이 인증 임계값에 들어가는 첫 번째 정량적 통로다.

---

## 6. 적대자 카탈로그 (공격 실험실)

| # | 적대자 | 깨는 가정 | 기대 결과 | 단위 테스트 기준 |
|---|---|---|---|---|
| D0 | **양자 오라클** (V, η 파라미터) | — | V=0.95에서 PASS | ω ≈ 0.5+V√2/4 (±3σ) |
| D1 | **최적 LHV** (8개 최적 결정론적 전략의 혼합) | — | 항상 REJECT (A4가 켜져 있을 때) | 16개 전략 전수 탐색 최대 ω = 0.75 |
| D2 | **신호 공격자** (상대 설정을 앎) | A1 | 격리가 꺼지면 ω=1 → PASS | ω == 1.0 |
| D3 | **재전송/예측 공격자** (설정을 미리 앎) | A2 | replay나 PRNG 출처면 ω=1 → PASS | 같은 offset을 쓰면 ω == 1.0 |
| D4 | **부분 예측 공격자** (확률 q로 설정쌍 적중) | A2 | ω = 2/3 + q/3 | q=1/4일 때 0.75, q=1일 때 1.0 |
| D5 | **탐지효율 공격자** (Alice가 x=x′일 때만 응답, η_A=0.5) | A3 | discard면 사후선택 ω=1 → PASS, assign이면 REJECT | 사후선택 S == 4 |
| D6 | **기억 공격자** (이전 라운드 결과에 따라 전략 변경) | — | REJECT | 경험적 FAR ≤ 이론 상한 |

**산출물: 공격 매트릭스 히트맵.** 행은 적대자, 열은 가정 조합, 칸은 몬테카를로 통과율이다.
v2 발표에서 가장 중요한 그림이 된다.

**탐지 loophole 기준.** 최대 얽힘 상태 기준 Garg–Mermin 한계 η > 2(√2−1) ≈ 82.8%를 문서화한다.
D0에 η 파라미터를 두어 FRR이 η에 따라 어떻게 무너지는지 곡선으로 보여 준다.

---

## 7. QRNG v2

### 7.1 테스트 배터리

| 범주 | 구현 | 검증 방법 |
|---|---|---|
| 기존 지표 | p(1), Shannon, 히스토그램, longest run(벡터화) | v1 JSON과 수치 일치 |
| **NIST SP 800-22 일부** | frequency, block frequency, runs, longest-run-in-block, cumulative sums, serial, approximate entropy | 문서 예제를 KAT로 사용. 예: frequency `1011010101` → 0.527089, runs `1001101011` → 0.147232 (이번에 재계산해 확인) |
| 다중 파일 | p-value 균일성(χ²), 통과 비율 | B 파일 10개에 적용 |
| **SP 800-90B min-entropy** | MCV, collision, Markov 추정 | Shannon(7.9998) 대신 보안 지표로 min-entropy(~7.86–7.89)를 쓴다 |
| 자기상관 | lag 1..64 | 균등 난수 fixture로 귀무 분포 확인 |

### 7.2 건강성 테스트 (제품 관점)

SP 800-90B §4.4의 Repetition Count Test와 Adaptive Proportion Test를 구현한다.
풀에 비트를 넣기 전에 연속으로 감시하고, 실패하면 해당 블록을 거부하고 기록한다.
"실제 토큰이라면 런타임에 이렇게 감시한다"는 장면이 된다.

### 7.3 신선한 비트 풀 (anti-replay)

- `RandomnessPool`은 원본 파일과 소비 오프셋을 상태 파일에 기록하고, 이미 쓴 비트는 절대 다시 내주지 않는다.
- 세션 transcript에 사용한 오프셋 범위와 SHA-256을 남긴다. 감사 로그의 원형이다.
- 풀이 소진되면 기본값을 쓰지 않고 오류를 낸다. 조용히 재사용하는 일은 금지한다.

### 7.4 추출기 (편향 소스 시연)

- von Neumann 편향 제거기는 교육용 기준선이다.
- Toeplitz hashing 추출기의 출력 길이는 `m ≤ n·H_min − 2·log₂(1/ε)`로 둔다.
- 시연: teamC 파일은 monobit에서 실패한다. 추출기를 거치면 통과한다. 그리고 D4나 §5.4에서 편향이 공격자에게 주는 이득이 사라지는지 보인다.

---

## 8. 아키텍처

### 8.1 패키지 구조

```text
QTK/
├── pyproject.toml            # qtk 패키지, console script `qtk`
├── Makefile                  # setup / test / reproduce / app
├── src/qtk/
│   ├── io.py                 # bin 로드, SHA256 manifest 검증
│   ├── qrng/
│   │   ├── stats.py          # v1 지표(벡터화)
│   │   ├── nist.py           # SP 800-22 일부
│   │   ├── entropy.py        # SP 800-90B 추정기
│   │   ├── health.py         # RCT / APT
│   │   ├── extract.py        # von Neumann, Toeplitz
│   │   └── pool.py           # consume-once RandomnessPool
│   ├── chsh/
│   │   ├── game.py           # 승리 판정, S/ω 변환, E값
│   │   ├── devices.py        # D0~D6 (Box 인터페이스)
│   │   ├── verifier.py       # 세션 실행, 가정 토글, transcript
│   │   └── stats.py          # 이항/Hoeffding p-value, 라운드 설계, FAR/FRR
│   ├── report/
│   │   ├── figures.py        # matplotlib (폰트 독립)
│   │   └── markdown.py       # 세션/실험 리포트
│   └── cli.py                # qtk analyze | verify | attack-matrix | reproduce
├── app/streamlit_app.py      # 시연 대시보드
├── tests/                    # pytest (KAT, 불변식, 통계 성질)
├── data/raw/                 # 원본 .bin + SHA256SUMS + metadata.yaml
├── results/                  # 재생성 가능한 산출물
├── scripts/                  # v1 스크립트 → qtk 호출하는 얇은 래퍼로 유지
└── docs/                     # 백서 v0.2, 설계 문서, 덱
```

### 8.2 격리를 강제하는 인터페이스 (핵심 설계)

```python
class Box(Protocol):
    def respond(self, setting: int, ctx: RoundContext) -> int | None: ...   # None = no click

@dataclass
class Device:
    alice: Box
    bob: Box

class Verifier:
    def run(self, device: Device, rounds: int) -> Transcript:
        for i in range(rounds):
            x, y = self.pool.take_setting_pair()          # A2
            a = device.alice.respond(x, ctx_for_alice(i, leak=y if not self.isolation else None))  # A1
            b = device.bob.respond(y, ctx_for_bob(i, leak=x if not self.isolation else None))
            ...
```

- 고전 적대자는 `respond()` 안에서 **자기 쪽 설정과 사전에 공유한 λ만** 볼 수 있다. 구조적으로 LHV가 되도록 강제하는 것이다.
- 상대 설정은 `isolation=False`일 때만 `ctx.leak`으로 전달된다. 이렇게 하면 D2가 "가정이 깨졌을 때"에만 작동한다.
- 양자 오라클(D0)만 내부적으로 두 Box의 결과를 결합(Born 규칙 샘플링)한다. 이것은 "자연을 흉내 내는 시뮬레이션"이라고 문서와 UI에 명시한다.
- 재현성을 위해 모든 무작위성은 명시적 `numpy.random.Generator` 시드로 주입한다. 설정은 시드가 아니라 풀에서 받는다.

### 8.3 Transcript 형식 (JSON Lines)

```json
{"session":"…","config_hash":"…","settings_source":{"file":"evk_C.bin","sha256":"…","bit_range":[160000,180000]},
 "assumptions":{"isolation":true,"no_click":"assign","decision":"binomial"},
 "n":10000,"wins":8361,"omega_hat":0.8361,"S_hat":2.689,"p_value":2.1e-96,"alpha":1e-6,"decision":"PASS"}
```
라운드별 상세 기록 `(x, y, a, b)`는 옵션으로 CSV에 내보낸다. 백서 로드맵의 "CSV export of CHSH round data"에 해당한다.

### 8.4 기술 스택

Python ≥ 3.11, numpy, scipy(`gammaincc`, 이항 꼬리), matplotlib, pytest, ruff, streamlit.
CI는 GitHub Actions에서 `ruff check` + `pytest`를 돌리고, 데이터가 있으면 `qtk reproduce --check`도 실행한다.

---

## 9. 마일스톤

| M | 내용 | 크기 | 완료 기준 |
|---|---|---|---|
| **M0** | 재현성 기반: `pyproject`, 패키지 골격, 원본 데이터와 SHA256, 하드코딩 제거, v1 로직 이관(동작 보존), README 정리, CI | S | `make reproduce`가 커밋된 v1 JSON 수치를 그대로 재생성. 원본이 없으면 해당 단계를 명확히 건너뜀 |
| **M1** | CHSH 코어: game/stats/devices(D0~D6)/verifier, 가정 토글 | M | §6 표의 테스트 기준을 모두 통과. 경험적 FAR ≤ 이론 상한(몬테카를로) |
| **M2** | QRNG 배터리: NIST 일부, 90B 추정기, 건강성 테스트, 추출기 | M | KAT 통과. teamC 편향 검출 → 추출 후 통과 재현 |
| **M3** | 결합: RandomnessPool, anti-replay, 편향 보정 상한, 공격 매트릭스 | M | v1 방식(오프셋 0 재사용)에서는 D3가 PASS, 풀 방식에서는 REJECT. 히트맵 산출 |
| **M4** | 시연·문서: Streamlit 앱(QRNG / 세션 / 공격 실험실 / 파라미터 탐색), 리포트 생성기, 백서 v0.2, 덱 v2 | M~L | 앱에서 가정 토글 → 통과율 변화를 실시간으로 시연. 백서의 §4.3과 §4.4 그림 수정 |
| **M5** (선택) | 실제 Bell 데이터 입력 어댑터(검출 시각, coincidence, 설정 로그) | L | 실험 데이터가 있을 때만 |

M0 → M1 → M3 순서가 핵심 경로다. M2는 M1과 병렬로 진행할 수 있다.

---

## 10. 기존 자료 수정 목록

- **WHITEPAPER v0.2**
  - §4.3 사용자 스토리와 §4.4 아키텍처: "토큰이 (x,y)를 받는" 구조를 격리된 두 Box 구조로 바꾼다.
  - 판정 규칙: `S>2`를 p-value 기반으로 바꾼다.
  - §7 위협 모델: A1~A4 가정 표와 적대자 카탈로그를 추가한다.
  - §5.4: "Fake = classical model" 표현을 "D1 최적 LHV"로 바꾼다.
- **README**: `assets/`를 제거하고 설치·재현 방법을 추가한다. 원본 파일명(`evk_A_1MB.bin` 등)은 출처를 보존하기 위해 그대로 두고, `metadata.yaml`에 "1MB = 1 MiB = 1,048,576 bytes"라고 명시한다. 새로 만드는 산출물에만 `*_1MiB` 규칙을 쓴다.
- **실험 지시서 DOCX**: teamC 파일 이미지를 쓰고 있다는 점을 기록하고, 편향 소견을 주석으로 단다. 문서 자체는 v1 기록으로 동결한다.
- **덱**: 슬라이드 8·9의 줄바꿈 버그를 고친다. v2 덱에는 공격 매트릭스, 라운드-가시도 곡선, 풀/재전송 시연을 추가한다.
  덱 빌드 도구를 레포에 넣을지, 다른 방식으로 다시 만들지는 결정이 필요하다(§11).
- `ql_preview/`는 삭제한다.

---

## 11. 결정이 필요한 사항

1. **v2의 목적과 마감**: 포트폴리오, 후속 연구(학부연구·졸업과제), 공모전·창업 중 무엇인가? M4(시연·문서)와 M5(실험 데이터)의 비중이 여기에 따라 달라진다.
2. **원본 데이터 업로드**: `evk_A_1MB.bin`, `evk_B_01..10.bin`, `evk_C_1MB.bin`, `qrng_teamC_1MB.bin`(약 4 MiB)을 `data/raw/`에 커밋해도 되는가? M0 완료 기준이 이것에 달려 있다.
3. **얽힘 실험 장비 접근**: 교내 광학실험실 등에서 실제 CHSH 측정 데이터를 얻을 수 있는가? 가능하면 M5를 연다.
4. **teamC 파일의 출처**: 어떤 장비·조건에서 수집했는가? 편향의 원인 기록에 필요하다.
5. **덱 제작 방식**: 기존 Codex artifact-tool 파이프라인을 유지할지, 다른 방식으로 다시 만들지 정해야 한다.

---

## 부록 A. 이번 점검에서 사용한 재현 계산

- 현재 `make_records()`(seed 0~1999)와 균등 설정 10,000라운드를 쓴 결과:
  - genuine: S = 2.719 ± 0.030, 통과율 100%
  - fake: S = 1.949 ± 0.035, **통과율 6.65%**
- 8개 최적 결정론적 전략을 혼합한 LHV(300회): S = 2.003 ± 0.034, **통과율 52%**
- 설정을 모두 아는 공격자를 기존 `chsh()`에 넣은 결과: **S = 4.000**
- 16개 결정론적 전략 전수 탐색: 최대 ω = 0.75 (S = 2)
- teamC monobit z = 15.19. 편향 설정에서의 LHV 상한은 0.75261.
- NIST 예제 재계산: frequency 0.527089, runs 0.147232

이 계산들은 M1과 M2에서 정식 테스트로 옮긴다.
