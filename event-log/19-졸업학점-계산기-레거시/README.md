# 졸업학점 계산기 - 레거시

[← 전체 서비스](../../README.md)

Notion 기준 페이지와 이미지·과거/새 로깅 구간을 함께 옮긴 목록입니다.

**2026-11-28 추가 종료 결정:** WEB `/graduation` 페이지 라우트와 졸업학점 계산기 전용 로그 호출을 제거합니다. [현재 Notion 종료 결정·적용 상태](../../docs/current/graduation-retirement.md)를 따릅니다. 아래 16개 명세·사진·이전 값은 과거 자료로 보존하며 신규 구현 기준이 아닙니다. 일반 시간표와 공유 학사정보 API는 유지합니다. 코드 제거는 리뷰용 PR 단계이며 병합·배포·운영 수집 종료는 별도 확인 대상입니다.

## 레거시

이 서비스의 과거 명세와 이미지를 보존합니다. 현행 구현에는 위의 현행 명세를 사용하세요.

| 명세 | 플랫폼 | Notion |
| --- | --- | --- |
| [[레거시] 3-1. 시간표_졸업학점 계산기 (클릭)](3-1.-%EC%8B%9C%EA%B0%84%ED%91%9C_%EC%A1%B8%EC%97%85%ED%95%99%EC%A0%90-%EA%B3%84%EC%82%B0%EA%B8%B0-%28%ED%81%B4%EB%A6%AD%29.md) | WEB | [원문](https://app.notion.com/p/8b70221954bc82058abf0117750cc9a2) |
| [[레거시] 3-10. 졸업학점 계산기_이수 구분 드롭다운 (클릭)](3-10.-%EC%A1%B8%EC%97%85%ED%95%99%EC%A0%90-%EA%B3%84%EC%82%B0%EA%B8%B0_%EC%9D%B4%EC%88%98-%EA%B5%AC%EB%B6%84-%EB%93%9C%EB%A1%AD%EB%8B%A4%EC%9A%B4-%28%ED%81%B4%EB%A6%AD%29.md) | WEB | [원문](https://app.notion.com/p/6e20221954bc82e4a1b501fb6487e7fe) |
| [[레거시] 3-11. 졸업학점 계산기_강의 개설 목록 (클릭)](3-11.-%EC%A1%B8%EC%97%85%ED%95%99%EC%A0%90-%EA%B3%84%EC%82%B0%EA%B8%B0_%EA%B0%95%EC%9D%98-%EA%B0%9C%EC%84%A4-%EB%AA%A9%EB%A1%9D-%28%ED%81%B4%EB%A6%AD%29.md) | WEB | [원문](https://app.notion.com/p/7a00221954bc83c3b47e81bbefe43013) |
| [[레거시] 3-12. 졸업학점 계산기_탈출_로고](3-12.-%EC%A1%B8%EC%97%85%ED%95%99%EC%A0%90-%EA%B3%84%EC%82%B0%EA%B8%B0_%ED%83%88%EC%B6%9C_%EB%A1%9C%EA%B3%A0.md) | WEB | [원문](https://app.notion.com/p/2cc0221954bc82df89d2811ba8f5a2ce) |
| [[레거시] 3-13. 졸업학점 계산기_탈출_헤더](3-13.-%EC%A1%B8%EC%97%85%ED%95%99%EC%A0%90-%EA%B3%84%EC%82%B0%EA%B8%B0_%ED%83%88%EC%B6%9C_%ED%97%A4%EB%8D%94.md) | WEB | [원문](https://app.notion.com/p/ec40221954bc83889ac081611498fc6f) |
| [[레거시] 3-14. 졸업학점 계산기_탈출_푸터](3-14.-%EC%A1%B8%EC%97%85%ED%95%99%EC%A0%90-%EA%B3%84%EC%82%B0%EA%B8%B0_%ED%83%88%EC%B6%9C_%ED%91%B8%ED%84%B0.md) | WEB | [원문](https://app.notion.com/p/7a10221954bc83e899fc01fafc145a82) |
| [[레거시] 3-15. 졸업학점 계산기_탈출_뒤로가기](3-15.-%EC%A1%B8%EC%97%85%ED%95%99%EC%A0%90-%EA%B3%84%EC%82%B0%EA%B8%B0_%ED%83%88%EC%B6%9C_%EB%92%A4%EB%A1%9C%EA%B0%80%EA%B8%B0.md) | WEB | [원문](https://app.notion.com/p/2700221954bc83a6973d01eb3eee49d2) |
| [[레거시] 3-16. 졸업학점 계산기_OS 스와이프](3-16.-%EC%A1%B8%EC%97%85%ED%95%99%EC%A0%90-%EA%B3%84%EC%82%B0%EA%B8%B0_OS-%EC%8A%A4%EC%99%80%EC%9D%B4%ED%94%84.md) | WEB | [원문](https://app.notion.com/p/b2d0221954bc83ecbe0301b7706dd2f1) |
| [[레거시] 3-2. 졸업학점 계산기_로그인 (클릭)](3-2.-%EC%A1%B8%EC%97%85%ED%95%99%EC%A0%90-%EA%B3%84%EC%82%B0%EA%B8%B0_%EB%A1%9C%EA%B7%B8%EC%9D%B8-%28%ED%81%B4%EB%A6%AD%29.md) | WEB | [원문](https://app.notion.com/p/4ae0221954bc837080fd01ed040b89e4) |
| [[레거시] 3-3. 졸업학점 계산기_학과 드롭다운 (클릭)](3-3.-%EC%A1%B8%EC%97%85%ED%95%99%EC%A0%90-%EA%B3%84%EC%82%B0%EA%B8%B0_%ED%95%99%EA%B3%BC-%EB%93%9C%EB%A1%AD%EB%8B%A4%EC%9A%B4-%28%ED%81%B4%EB%A6%AD%29.md) | WEB | [원문](https://app.notion.com/p/e530221954bc836fba1681298bedb887) |
| [[레거시] 3-4. 졸업학점 계산기_학기 드롭다운 (클릭)](3-4.-%EC%A1%B8%EC%97%85%ED%95%99%EC%A0%90-%EA%B3%84%EC%82%B0%EA%B8%B0_%ED%95%99%EA%B8%B0-%EB%93%9C%EB%A1%AD%EB%8B%A4%EC%9A%B4-%28%ED%81%B4%EB%A6%AD%29.md) | WEB | [원문](https://app.notion.com/p/4450221954bc83358fdd0178b3cc2689) |
| [[레거시] 3-5. 졸업학점 계산기_강의 추가 (클릭)](3-5.-%EC%A1%B8%EC%97%85%ED%95%99%EC%A0%90-%EA%B3%84%EC%82%B0%EA%B8%B0_%EA%B0%95%EC%9D%98-%EC%B6%94%EA%B0%80-%28%ED%81%B4%EB%A6%AD%29.md) | WEB | [원문](https://app.notion.com/p/c6c0221954bc83b9becb811945553da4) |
| [[레거시] 3-6. 졸업학점 계산기_강의 삭제 (클릭)](3-6.-%EC%A1%B8%EC%97%85%ED%95%99%EC%A0%90-%EA%B3%84%EC%82%B0%EA%B8%B0_%EA%B0%95%EC%9D%98-%EC%82%AD%EC%A0%9C-%28%ED%81%B4%EB%A6%AD%29.md) | WEB | [원문](https://app.notion.com/p/8670221954bc83e28142015637cb924e) |
| [[레거시] 3-7. 졸업학점 계산기_엑셀파일 추가 (경로 지정)](3-7.-%EC%A1%B8%EC%97%85%ED%95%99%EC%A0%90-%EA%B3%84%EC%82%B0%EA%B8%B0_%EC%97%91%EC%85%80%ED%8C%8C%EC%9D%BC-%EC%B6%94%EA%B0%80-%28%EA%B2%BD%EB%A1%9C-%EC%A7%80%EC%A0%95%29.md) | WEB | [원문](https://app.notion.com/p/b310221954bc827b842481a0e4e0f533) |
| [[레거시] 3-8. 졸업학점 계산기_엑셀파일 추가 (드래그&드롭)](3-8.-%EC%A1%B8%EC%97%85%ED%95%99%EC%A0%90-%EA%B3%84%EC%82%B0%EA%B8%B0_%EC%97%91%EC%85%80%ED%8C%8C%EC%9D%BC-%EC%B6%94%EA%B0%80-%28%EB%93%9C%EB%9E%98%EA%B7%B8%26%EB%93%9C%EB%A1%AD%29.md) | WEB | [원문](https://app.notion.com/p/5110221954bc82f4b2778145161f0bb1) |
| [[레거시] 3-9. 졸업학점 계산기_교양 개설 목록 (클릭)](3-9.-%EC%A1%B8%EC%97%85%ED%95%99%EC%A0%90-%EA%B3%84%EC%82%B0%EA%B8%B0_%EA%B5%90%EC%96%91-%EA%B0%9C%EC%84%A4-%EB%AA%A9%EB%A1%9D-%28%ED%81%B4%EB%A6%AD%29.md) | WEB | [원문](https://app.notion.com/p/b6c0221954bc836ba26e8197fce3cc05) |
