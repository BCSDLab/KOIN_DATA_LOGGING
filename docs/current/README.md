# 현행 문서와 참고 자료

[← 서비스별 로깅 명세](../../README.md) · [Notion Event Log](https://app.notion.com/p/f820221954bc82cfbe7e813b975c5be1)

2026-12-27 최신 Event Log의 23개 서비스·832개 문서와 공통 문서 8개를 다시 대조했습니다. [전체 대조 결과](../../automation/logging-audit/verification/notion-github-comparison.md)에서 반영한 차이와 보류 항목을 확인할 수 있습니다. _archive/original/의 과거 보존본과 구분합니다.

| 문서 | 범위 |
| --- | --- |
| [현행 공통 가이드](logging-guide.md) | 개별 명세의 event_name 기준. 서비스·담당자별 고정 배정 없음 |
| [현행 게시판 개요](board-overview.md) | 현재 3-3 표기와 기존 3-3·4-3 통합 설명 보존 |
| [팀원모집 로깅 검수 (09.12)](team-recruitment-review-20260912.md) | 현재 연결된 과거 검수 참고문서. 오늘의 수집 결과가 아님 |
| [참고 자료·문서 정리 기록](reference-status.md) | 유효한 관련 자료·조회 불가 링크 제거·빈 페이지 처리 |
| [16페이지·18계약 value 확정 기록](../../_archive/updates/2026-11-27/notion-sync/value-definitions.md) | 확정 문자열과 개발·실수집 확인 범위 |
| [졸업학점 계산기 라우트·로깅 종료 결정](graduation-retirement.md) | Notion 원문 동기화. WEB 라우트·전용 로그 제거, 과거 16개 명세·사진 보존 |
| [모바일 WEB 햄버거 패널 로깅 — 레거시](mobile-web-hamburger-legacy.md) | Notion 원문 동기화. 구형 WEB 패널의 로그 제거, 앱은 별도 검토 |
| [코인 사장님 헤더·푸터 진입 로그 — 레거시](owner-web-entry-legacy.md) | 해당 메뉴의 과거 전송값 보존. 사장님 서비스 내부 명세 전체를 종료하지 않음 |

원문 동기화 문서 832개와 이미지는 서비스 목록에서 확인합니다. 문서 수는 고유 이벤트 수가 아닙니다. 2026-11-28 PC 홈 시간표 제목·위젯 본문 명세 2개를 최신 Notion 본문 기준으로 추가했으며, 삭제된 상세 설명은 복원하지 않았습니다. value는 각각 `시간표`·`시간표 위젯`입니다. SDK 배포·운영 반영은 별도입니다.

사용자 요청으로 조회 불가 참고 링크 4개를 현행 안내에서 제거했습니다. 제거된 원문의 내용 일치·복구를 뜻하지 않으며 과거 보존본은 당시 내용으로 유지합니다. [원문 스냅샷](source-pages.json)과 [대조 근거](manifest.json)를 함께 보존합니다.

- [로깅 네이밍룰 — 현행](naming-rule.md)

- [PC 교통 제목 main_to_bus — 레거시](main-to-bus-retirement.md)

2026-11-28: 콜밴 목록 뒤로가기 클릭에 모바일 WEB을 포함하고 swipe는 IOS만 유지했습니다. PC 고정 배너 이미지 클릭은 앱 모달과 분리하며, 앱 명세에는 앱 사진만 유지합니다. main_to_bus는 과거 보존·신규 전송 중단이며 PC 교통 제목에 대체 로그를 추가하지 않습니다.

- [동아리 PC WEB 목록](../../event-log/23-%EB%8F%99%EC%95%84%EB%A6%AC/README.md) · [Notion 개요](club-overview.md): 현행 21개 계약, 과거 동아리 명세 별도 보존.
- [현행 기능·행동 네이밍 사전](feature-dictionary.md): 동아리 신규 기능과 기존 등록 어휘.
