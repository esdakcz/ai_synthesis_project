# AI Synthesis Final Project

물질명과 SMILES를 입력하면 합성 경로, 합성 조건, 수율 관련 결과를 취합하고 Solar Pro 4가 최종 보고서를 작성하도록 하는 프로젝트다.

## 실행 대상 모델

- 경로: [AiZynthFinder](https://github.com/MolecularAI/aizynthfinder), [SynthEx](https://github.com/schwallergroup/synthex/tree/submission)
- 조건: [ASKCOS context recommender](https://gitlab.com/mlpds_mit/askcosv2/context_recommender), [Parrot](https://github.com/wangxr0526/Parrot)
- 수율: [RXN Yield](https://github.com/rxn4chemistry/rxn_yields)
- 보조 표현: [DRFP](https://github.com/reymond-group/drfp)

합성 경로 모델은 최소 하나의 실제 결과를 확보하는 것을 필수 기준으로 한다. 실행할 수 없는 모델은 임의의 결과를 만들지 않고 `failures.md`에 원인과 상태를 기록한다. DRFP 자체는 수율 예측기가 아니므로 별도 회귀 모델 없이 수율로 보고하지 않는다.

모든 모델을 억지로 설치하거나 실행하지 않는다. 기존 환경에서 실행 가능한 모델을 우선 사용하고, 환경 의존성 충돌이나 API·모델 설정 부족으로 실행할 수 없는 모델은 실패 사례로 보고한다.

## 입력

```json
{
  "name": "example",
  "name_ko": "예시 물질",
  "smiles": "CCO"
}
```

## 결과 구조

```text
results/<target>/
├─ input.json
├─ raw/
├─ summary.json
├─ tables/
├─ figures/
└─ failures.md
```

## 환경

현재 검증된 실행 환경은 `..\.conda-envs\synthex311\python.exe`다. 모델별 상세 실행 방법은 `skill/synthesis-report/SKILL.md`와 실행 스크립트에 기록한다.
