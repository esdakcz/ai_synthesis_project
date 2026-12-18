# 실행 스크립트

현재 3단계에서는 모델을 변경하거나 재설치하지 않고 공통 preflight만 실행한다.

```powershell
python scripts/preflight_models.py --out results/propranolol/raw/model_preflight.json
```

이 파일은 모델의 설치·import·CLI 상태를 기록한다. 실제 모델별 경로·조건·수율 실행기는 preflight 결과를 확인한 뒤 추가한다.
