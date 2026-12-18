# 상태 일관성 정리

최종 경로 상태는 `success`로 확정한다. 근거는 `raw/aizynth_route_success.json`에 저장된 완료된 AiZynthFinder 결과이며, 내부에 solved route와 2개 stock precursor가 있다.

과거 실행 중 native library crash 기록은 실패 이력으로 보존하되, 완료된 성공 결과의 상태를 덮어쓰지 않는다. SynthEx는 checkpoint digest mismatch로 실패했고, 조건·수율 모델은 패키지·checkpoint 또는 서비스가 없어 `not_available`로 유지한다.
