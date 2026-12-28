# 콜밴팟 개별 알림 삭제 플랫폼 확정

2026-12-28 사용자 확인에 따라 Notion 원문과 GitHub 명세·서비스 목록·주간 검수 인덱스를 동기화했습니다.

| 계약 | 플랫폼 | 상태 |
| --- | --- | --- |
| `callvan__callvan_notification__notification_list__delete__click` | IOS, ANDROID | 명세 범위 확정 |
| `callvan__callvan_notification__notification_list__delete__swipe` | IOS | 기존 범위 유지 |

두 계약은 기존 `DA2`·`callvan_notification`·value `알림 삭제`와 각각의 click·swipe category를 유지합니다. WEB은 포함하지 않습니다. 기존 이미지를 유지하고 파일 ID·배치가 바뀌지 않았음을 대조했습니다. 로깅 필요 상태와 SDK 구현·배포·실수집 미확인 안내도 유지합니다.

주간 검수 계약을 다시 추출해 click은 ANDROID·IOS 정상 계약, swipe는 IOS 정상 계약으로 포함됨을 확인했습니다. 남은 미확정 계약은 `main__forced_update__app_update__exit` 1개입니다. 신규 BigQuery 조회·Slack 전송·병합은 하지 않았습니다.

12월 27일 전체 대조 결과는 당시 기준 이력으로 보존합니다. 이 페이지가 그 이후의 사용자 확정 사항입니다.

이후 [강제 업데이트 이탈의 IOS·ANDROID 범위도 확정](forced-update-exit-platform-confirmation.md)해 현재 잔여 미확정 계약은 0개입니다.
