# 실행 실패 기록

# 실행 실패 기록

4단계에서 경로 모델 실행을 시도한다. 실행되지 않은 모델은 임의 경로를 만들지 않고 `raw/route_model_status.json`에 원인을 기록한다.

## AiZynthFinder

- 상태: 실행 실패
- 입력: 프로프라놀롤 SMILES, 과정 자료의 USPTO 정책·filter 모델·ZINC 재고
- 오류: Python 네이티브 라이브러리 충돌, exit code `-1073741819`
- 처리: 경로 결과를 생성하지 않고 중단했다.

## SynthEx

- 상태: 오프라인 데모 실행 실패
- 입력: 로컬 SynthEx demo replay 자료
- 오류: `ValueError: checkpoint digest mismatch: strategies.json`
- 처리: 프로프라놀롤 경로 결과로 사용하지 않았다.

## 조건·수율 모델

- 선택 경로: AiZynthFinder 1단계 경로
- ASKCOS: 로컬 context recommender 서비스 미실행
- Parrot: inference 패키지와 checkpoint 미확보
- RXN Yield: 패키지와 checkpoint 미확보
- DRFP: 패키지 및 검증된 수율 회귀 checkpoint 미확보
- 처리: 예시 프로젝트의 조건·수율 값을 현재 경로에 복사하지 않았다.
