# 새 로깅 · event_label 접두어별 목차

[← 게시판 목차](../README.md) · [전체 목차](../../../README.md)

이번 분리 대상인 기존 게시판 관련 문서의 새 로깅을 첫 토큰(서비스 영역), 두 번째 토큰(화면 식별자) 순서로 묶었습니다. 같은 라벨은 한 행에 모으되 관련 원문을 모두 연결합니다. 개별 명세와 이미지를 복제하거나 라벨을 변경하지 않습니다.

| 첫 토큰 | 영역 | 고유 label 수 |
| --- | --- | ---: |
| board | 공지사항·분실물·키워드 알림 | 53 |
| account | 로그인 팝업 등 계정 공통 동작 | 6 |
| chat | 쪽지 공통 동작 | 3 |
| facility | 교내 시설물 정보 | 2 |

이 숫자는 저장소 전체의 label 수가 아니라 이번 게시판 관련 문서에서 확인한 현행 label 수입니다. 첫 토큰이 같아도 event_name·screen_view·event_category·value는 각 원문 계약을 따릅니다.

## board

### footer

| event_label | 명세·사진 원문 | 지원 플랫폼 |
| --- | --- | --- |
| `board__footer__lost_item_entry__footer_entry__click` | [11-31. 푸터_분실물_클릭](../11-31.-%ED%91%B8%ED%84%B0_%EB%B6%84%EC%8B%A4%EB%AC%BC_%ED%81%B4%EB%A6%AD.md) | WEB |
| `board__footer__notice_entry__footer_entry__click` | [2-2. 푸터_공지사항_클릭](../2-2.-%ED%91%B8%ED%84%B0_%EA%B3%B5%EC%A7%80%EC%82%AC%ED%95%AD_%ED%81%B4%EB%A6%AD.md) | WEB |

### found_item_edit

| event_label | 명세·사진 원문 | 지원 플랫폼 |
| --- | --- | --- |
| `board__found_item_edit__lost_item_edit__submit` | [11-30. 분실물_수정완료_클릭](../11-30.-%EB%B6%84%EC%8B%A4%EB%AC%BC_%EC%88%98%EC%A0%95%EC%99%84%EB%A3%8C_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS, WEB |

### found_item_write

| event_label | 명세·사진 원문 | 지원 플랫폼 |
| --- | --- | --- |
| `board__found_item_write__lost_item_write__item_add__click` | [11-3.분실물_습득물신고_물품추가_클릭](../11-3.%EB%B6%84%EC%8B%A4%EB%AC%BC_%EC%8A%B5%EB%93%9D%EB%AC%BC%EC%8B%A0%EA%B3%A0_%EB%AC%BC%ED%92%88%EC%B6%94%EA%B0%80_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS, WEB |
| `board__found_item_write__lost_item_write__item_category__select` | [11-2.분실물_습득물신고_품목선택_클릭](../11-2.%EB%B6%84%EC%8B%A4%EB%AC%BC_%EC%8A%B5%EB%93%9D%EB%AC%BC%EC%8B%A0%EA%B3%A0_%ED%92%88%EB%AA%A9%EC%84%A0%ED%83%9D_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS, WEB |
| `board__found_item_write__lost_item_write__submit` | [11-4.분실물_습득물신고_작성완료_클릭](../11-4.%EB%B6%84%EC%8B%A4%EB%AC%BC_%EC%8A%B5%EB%93%9D%EB%AC%BC%EC%8B%A0%EA%B3%A0_%EC%9E%91%EC%84%B1%EC%99%84%EB%A3%8C_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS, WEB |

### from_external

| event_label | 명세·사진 원문 | 지원 플랫폼 |
| --- | --- | --- |
| `board__from_external__notice_detail__keyword_notification_entry__click` | [9-1. 키워드 게시물_알림](../9-1.-%ED%82%A4%EC%9B%8C%EB%93%9C-%EA%B2%8C%EC%8B%9C%EB%AC%BC_%EC%95%8C%EB%A6%BC.md) | ANDROID, IOS |

### header

| event_label | 명세·사진 원문 | 지원 플랫폼 |
| --- | --- | --- |
| `board__header__lost_item_entry__header_entry__click` | [11-32. 헤더_분실물_클릭](../11-32.-%ED%97%A4%EB%8D%94_%EB%B6%84%EC%8B%A4%EB%AC%BC_%ED%81%B4%EB%A6%AD.md) | WEB |
| `board__header__notice_entry__header_entry__click` | [2-1. 헤더_공지사항_클릭](../2-1.-%ED%97%A4%EB%8D%94_%EA%B3%B5%EC%A7%80%EC%82%AC%ED%95%AD_%ED%81%B4%EB%A6%AD.md) | WEB |

### lost_item_detail

| event_label | 명세·사진 원문 | 지원 플랫폼 |
| --- | --- | --- |
| `board__lost_item_detail__lost_item_delete__confirm__click` | [11-6.분실물_습득물신고_삭제확인_클릭](../11-6.%EB%B6%84%EC%8B%A4%EB%AC%BC_%EC%8A%B5%EB%93%9D%EB%AC%BC%EC%8B%A0%EA%B3%A0_%EC%82%AD%EC%A0%9C%ED%99%95%EC%9D%B8_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS, WEB |
| `board__lost_item_detail__lost_item_delete__open__click` | [11-5.분실물_습득물_삭제_클릭](../11-5.%EB%B6%84%EC%8B%A4%EB%AC%BC_%EC%8A%B5%EB%93%9D%EB%AC%BC_%EC%82%AD%EC%A0%9C_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS, WEB |
| `board__lost_item_detail__lost_item_edit__entry__click` | [11-29. 분실물_수정_버튼_클릭](../11-29.-%EB%B6%84%EC%8B%A4%EB%AC%BC_%EC%88%98%EC%A0%95_%EB%B2%84%ED%8A%BC_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS, WEB |
| `board__lost_item_detail__lost_item_message__entry__click` | [11-12.분실물_쪽지보내기_클릭](../11-12.%EB%B6%84%EC%8B%A4%EB%AC%BC_%EC%AA%BD%EC%A7%80%EB%B3%B4%EB%82%B4%EA%B8%B0_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS, WEB |
| `board__lost_item_detail__lost_item_report__entry__click` | [11-13.분실물_신고하기_클릭](../11-13.%EB%B6%84%EC%8B%A4%EB%AC%BC_%EC%8B%A0%EA%B3%A0%ED%95%98%EA%B8%B0_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS, WEB |
| `board__lost_item_detail__lost_item_status__found_confirm__click` | [11-28. 분실물_찾음_버튼_클릭](../11-28.-%EB%B6%84%EC%8B%A4%EB%AC%BC_%EC%B0%BE%EC%9D%8C_%EB%B2%84%ED%8A%BC_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS, WEB |
| `board__lost_item_detail__lost_item_status__open__click` | [11-27. 분실물_상태변경_클릭](../11-27.-%EB%B6%84%EC%8B%A4%EB%AC%BC_%EC%83%81%ED%83%9C%EB%B3%80%EA%B2%BD_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS, WEB |

### lost_item_edit

| event_label | 명세·사진 원문 | 지원 플랫폼 |
| --- | --- | --- |
| `board__lost_item_edit__lost_item_edit__submit` | [11-30. 분실물_수정완료_클릭](../11-30.-%EB%B6%84%EC%8B%A4%EB%AC%BC_%EC%88%98%EC%A0%95%EC%99%84%EB%A3%8C_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS, WEB |

### lost_item_keyword_manage

| event_label | 명세·사진 원문 | 지원 플랫폼 |
| --- | --- | --- |
| `board__lost_item_keyword_manage__keyword_manage__add__submit` | [12-2. 키워드 추가_클릭](../12-2.-%ED%82%A4%EC%9B%8C%EB%93%9C-%EC%B6%94%EA%B0%80_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS |
| `board__lost_item_keyword_manage__keyword_manage__delete__click` | [12-5. 키워드 삭제_클릭](../12-5.-%ED%82%A4%EC%9B%8C%EB%93%9C-%EC%82%AD%EC%A0%9C_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS |
| `board__lost_item_keyword_manage__keyword_manage__notification__click` | [12-4. 키워드 알림받기_클릭](../12-4.-%ED%82%A4%EC%9B%8C%EB%93%9C-%EC%95%8C%EB%A6%BC%EB%B0%9B%EA%B8%B0_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS |
| `board__lost_item_keyword_manage__keyword_manage__recommended_keyword__select` | [12-3. 추천 키워드_클릭](../12-3.-%EC%B6%94%EC%B2%9C-%ED%82%A4%EC%9B%8C%EB%93%9C_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS |

### lost_item_list

| event_label | 명세·사진 원문 | 지원 플랫폼 |
| --- | --- | --- |
| `board__lost_item_list__filter__apply__click` | [11-23. 분실물_필터_적용_클릭](../11-23.-%EB%B6%84%EC%8B%A4%EB%AC%BC_%ED%95%84%ED%84%B0_%EC%A0%81%EC%9A%A9_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS, WEB |
| `board__lost_item_list__filter__open__click` | [11-22. 분실물_필터_클릭](../11-22.-%EB%B6%84%EC%8B%A4%EB%AC%BC_%ED%95%84%ED%84%B0_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS, WEB |
| `board__lost_item_list__keyword_manage__entry__click` | [12-1. 키워드 설정_클릭](../12-1.-%ED%82%A4%EC%9B%8C%EB%93%9C-%EC%84%A4%EC%A0%95_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS |
| `board__lost_item_list__lost_item_detail__entry__click` | [11-24. 분실물_게시글_클릭](../11-24.-%EB%B6%84%EC%8B%A4%EB%AC%BC_%EA%B2%8C%EC%8B%9C%EA%B8%80_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS, WEB |
| `board__lost_item_list__lost_item_write__entry__click` | [11-1.분실물_글쓰기_클릭](../11-1.%EB%B6%84%EC%8B%A4%EB%AC%BC_%EA%B8%80%EC%93%B0%EA%B8%B0_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS, WEB |
| `board__lost_item_list__lost_item_write__post_type__select` | [11-7·11-8.분실물_글종류선택(잃어버렸어요·주인을찾아요)_클릭](../11-7%C2%B711-8.%EB%B6%84%EC%8B%A4%EB%AC%BC_%EA%B8%80%EC%A2%85%EB%A5%98%EC%84%A0%ED%83%9D%28%EC%9E%83%EC%96%B4%EB%B2%84%EB%A0%B8%EC%96%B4%EC%9A%94%C2%B7%EC%A3%BC%EC%9D%B8%EC%9D%84%EC%B0%BE%EC%95%84%EC%9A%94%29_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS, WEB |

### lost_item_report

| event_label | 명세·사진 원문 | 지원 플랫폼 |
| --- | --- | --- |
| `board__lost_item_report__lost_item_report__submit` | [11-14.분실물_게시글신고하기_신고하기_클릭](../11-14.%EB%B6%84%EC%8B%A4%EB%AC%BC_%EA%B2%8C%EC%8B%9C%EA%B8%80%EC%8B%A0%EA%B3%A0%ED%95%98%EA%B8%B0_%EC%8B%A0%EA%B3%A0%ED%95%98%EA%B8%B0_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS, WEB |

### lost_item_write

| event_label | 명세·사진 원문 | 지원 플랫폼 |
| --- | --- | --- |
| `board__lost_item_write__lost_item_write__item_add__click` | [11-10.분실물_분실물신고_물품추가_클릭](../11-10.%EB%B6%84%EC%8B%A4%EB%AC%BC_%EB%B6%84%EC%8B%A4%EB%AC%BC%EC%8B%A0%EA%B3%A0_%EB%AC%BC%ED%92%88%EC%B6%94%EA%B0%80_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS, WEB |
| `board__lost_item_write__lost_item_write__item_category__select` | [11-9.분실물_분실물신고_품목선택_클릭](../11-9.%EB%B6%84%EC%8B%A4%EB%AC%BC_%EB%B6%84%EC%8B%A4%EB%AC%BC%EC%8B%A0%EA%B3%A0_%ED%92%88%EB%AA%A9%EC%84%A0%ED%83%9D_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS, WEB |
| `board__lost_item_write__lost_item_write__submit` | [11-11.분실물_분실물신고_작성완료_클릭](../11-11.%EB%B6%84%EC%8B%A4%EB%AC%BC_%EB%B6%84%EC%8B%A4%EB%AC%BC%EC%8B%A0%EA%B3%A0_%EC%9E%91%EC%84%B1%EC%99%84%EB%A3%8C_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS, WEB |

### main

| event_label | 명세·사진 원문 | 지원 플랫폼 |
| --- | --- | --- |
| `board__main__lost_item_entry__main_entry__click` | [11-20.분실물_메인진입_클릭](../11-20.%EB%B6%84%EC%8B%A4%EB%AC%BC_%EB%A9%94%EC%9D%B8%EC%A7%84%EC%9E%85_%ED%81%B4%EB%A6%AD.md) | WEB |
| `board__main__notice_detail__entry__click` | [1-3. 메인_공지사항_상세_클릭](../1-3.-%EB%A9%94%EC%9D%B8_%EA%B3%B5%EC%A7%80%EC%82%AC%ED%95%AD_%EC%83%81%EC%84%B8_%ED%81%B4%EB%A6%AD.md) | WEB |
| `board__main__notice_entry__more_entry__click` | [1-1.메인_공지사항_더보기_클](../1-1.%EB%A9%94%EC%9D%B8_%EA%B3%B5%EC%A7%80%EC%82%AC%ED%95%AD_%EB%8D%94%EB%B3%B4%EA%B8%B0_%ED%81%B4.md) | WEB |
| `board__main__notice_entry__title_entry__click` | [1-2. 메인_공지사항_클릭](../1-2.-%EB%A9%94%EC%9D%B8_%EA%B3%B5%EC%A7%80%EC%82%AC%ED%95%AD_%ED%81%B4%EB%A6%AD.md) | WEB |

### main_notice

| event_label | 명세·사진 원문 | 지원 플랫폼 |
| --- | --- | --- |
| `board__main_notice__external_link__shortcut_entry__click` | [3-2. 공지사항_바로가기_클릭](../3-2.-%EA%B3%B5%EC%A7%80%EC%82%AC%ED%95%AD_%EB%B0%94%EB%A1%9C%EA%B0%80%EA%B8%B0_%ED%81%B4%EB%A6%AD.md) | WEB |
| `board__main_notice__filter__keyword__select` | [7-2. 모두 보기_클릭](../7-2.-%EB%AA%A8%EB%91%90-%EB%B3%B4%EA%B8%B0_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS |
| `board__main_notice__filter__tab__select` | [4-1. 탭 메뉴바_클릭](../4-1.-%ED%83%AD-%EB%A9%94%EB%89%B4%EB%B0%94_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS |
| `board__main_notice__keyword_manage__entry__click` | [7-1. 키워드 관리_클릭](../7-1.-%ED%82%A4%EC%9B%8C%EB%93%9C-%EA%B4%80%EB%A6%AC_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS |
| `board__main_notice__notice_detail__entry__click` | [3-3. 공지사항_상세_클릭 (웹·앱)](../3-3%C2%B74-3.-%EA%B3%B5%EC%A7%80%EC%82%AC%ED%95%AD_%EC%83%81%EC%84%B8_%ED%81%B4%EB%A6%AD-%28%EC%9B%B9%C2%B7%EC%95%B1%29.md) | ANDROID, IOS, WEB |
| `board__main_notice__notice_detail__popular_post_entry__click` | [3-1. 공지사항_가장 많이 본 게시물_클릭](../3-1.-%EA%B3%B5%EC%A7%80%EC%82%AC%ED%95%AD_%EA%B0%80%EC%9E%A5-%EB%A7%8E%EC%9D%B4-%EB%B3%B8-%EA%B2%8C%EC%8B%9C%EB%AC%BC_%ED%81%B4%EB%A6%AD.md) | WEB |
| `board__main_notice__notice_list__scroll` | [4-2. 공지사항 페이지_스크롤(상하)](../4-2.-%EA%B3%B5%EC%A7%80%EC%82%AC%ED%95%AD-%ED%8E%98%EC%9D%B4%EC%A7%80_%EC%8A%A4%ED%81%AC%EB%A1%A4%28%EC%83%81%ED%95%98%29.md) | ANDROID, IOS, WEB |
| `board__main_notice__search__entry__click` | [6-1. 공지글 검색_클릭](../6-1.-%EA%B3%B5%EC%A7%80%EA%B8%80-%EA%B2%80%EC%83%89_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS |

### notice_detail

| event_label | 명세·사진 원문 | 지원 플랫폼 |
| --- | --- | --- |
| `board__notice_detail__external_link__original_entry__click` | [5-3. 공지 원본 바로가기_클릭](../5-3.-%EA%B3%B5%EC%A7%80-%EC%9B%90%EB%B3%B8-%EB%B0%94%EB%A1%9C%EA%B0%80%EA%B8%B0_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS |
| `board__notice_detail__navigation__notice_list_return__click` | [5-1. 목록_클릭](../5-1.-%EB%AA%A9%EB%A1%9D_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS |
| `board__notice_detail__notice_detail__popular_post_entry__click` | [5-2. 인기있는 공지_클릭](../5-2.-%EC%9D%B8%EA%B8%B0%EC%9E%88%EB%8A%94-%EA%B3%B5%EC%A7%80_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS |

### notice_keyword_manage

| event_label | 명세·사진 원문 | 지원 플랫폼 |
| --- | --- | --- |
| `board__notice_keyword_manage__keyword_manage__add__submit` | [7-3. 키워드_추가_클릭](../7-3.-%ED%82%A4%EC%9B%8C%EB%93%9C_%EC%B6%94%EA%B0%80_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS |
| `board__notice_keyword_manage__keyword_manage__notification__toggle` | [7-8. 키워드 알림받기_토글](../7-8.-%ED%82%A4%EC%9B%8C%EB%93%9C-%EC%95%8C%EB%A6%BC%EB%B0%9B%EA%B8%B0_%ED%86%A0%EA%B8%80.md) | ANDROID, IOS |
| `board__notice_keyword_manage__keyword_manage__recommended_keyword__select` | [7-5. 추천 키워드_클릭](../7-5.-%EC%B6%94%EC%B2%9C-%ED%82%A4%EC%9B%8C%EB%93%9C_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS |

### notice_search

| event_label | 명세·사진 원문 | 지원 플랫폼 |
| --- | --- | --- |
| `board__notice_search__notice_detail__entry__click` | [6-4. 공지글 검색_공지상세_클릭](../6-4.-%EA%B3%B5%EC%A7%80%EA%B8%80-%EA%B2%80%EC%83%89_%EA%B3%B5%EC%A7%80%EC%83%81%EC%84%B8_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS |
| `board__notice_search__search__popular_keyword__select` | [6-2. 많이 검색되는 키워드_클릭](../6-2.-%EB%A7%8E%EC%9D%B4-%EA%B2%80%EC%83%89%EB%90%98%EB%8A%94-%ED%82%A4%EC%9B%8C%EB%93%9C_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS |
| `board__notice_search__search__submit` | [6-3. 공지글 검색_검색하기_클릭](../6-3.-%EA%B3%B5%EC%A7%80%EA%B8%80-%EA%B2%80%EC%83%89_%EA%B2%80%EC%83%89%ED%95%98%EA%B8%B0_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS |

### notification_config

| event_label | 명세·사진 원문 | 지원 플랫폼 |
| --- | --- | --- |
| `board__notification_config__keyword_manage__entry__click` | [7-9. 알림설정_공지사항 키워드 알림_클릭](../7-9.-%EC%95%8C%EB%A6%BC%EC%84%A4%EC%A0%95_%EA%B3%B5%EC%A7%80%EC%82%AC%ED%95%AD-%ED%82%A4%EC%9B%8C%EB%93%9C-%EC%95%8C%EB%A6%BC_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS |

## account

### lost_item_detail

| event_label | 명세·사진 원문 | 지원 플랫폼 |
| --- | --- | --- |
| `account__lost_item_detail__login_popup__close__click` | [11-25. 분실물_쪽지_로그인요청_클릭](../11-25.-%EB%B6%84%EC%8B%A4%EB%AC%BC_%EC%AA%BD%EC%A7%80_%EB%A1%9C%EA%B7%B8%EC%9D%B8%EC%9A%94%EC%B2%AD_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS, WEB |
| `account__lost_item_detail__login_popup__login_entry__click` | [11-25. 분실물_쪽지_로그인요청_클릭](../11-25.-%EB%B6%84%EC%8B%A4%EB%AC%BC_%EC%AA%BD%EC%A7%80_%EB%A1%9C%EA%B7%B8%EC%9D%B8%EC%9A%94%EC%B2%AD_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS, WEB |

### lost_item_list

| event_label | 명세·사진 원문 | 지원 플랫폼 |
| --- | --- | --- |
| `account__lost_item_list__login_popup__close__click` | [11-26. 분실물_글쓰기_로그인요청_클릭](../11-26.-%EB%B6%84%EC%8B%A4%EB%AC%BC_%EA%B8%80%EC%93%B0%EA%B8%B0_%EB%A1%9C%EA%B7%B8%EC%9D%B8%EC%9A%94%EC%B2%AD_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS, WEB |
| `account__lost_item_list__login_popup__login_entry__click` | [11-26. 분실물_글쓰기_로그인요청_클릭](../11-26.-%EB%B6%84%EC%8B%A4%EB%AC%BC_%EA%B8%80%EC%93%B0%EA%B8%B0_%EB%A1%9C%EA%B7%B8%EC%9D%B8%EC%9A%94%EC%B2%AD_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS, WEB |

### notice_keyword_manage

| event_label | 명세·사진 원문 | 지원 플랫폼 |
| --- | --- | --- |
| `account__notice_keyword_manage__login_popup__close__click` | [7-7. 로그인팝업_닫기_클릭](../7-7.-%EB%A1%9C%EA%B7%B8%EC%9D%B8%ED%8C%9D%EC%97%85_%EB%8B%AB%EA%B8%B0_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS |
| `account__notice_keyword_manage__login_popup__login_entry__click` | [7-6. 로그인팝업_로그인하기_클릭](../7-6.-%EB%A1%9C%EA%B7%B8%EC%9D%B8%ED%8C%9D%EC%97%85_%EB%A1%9C%EA%B7%B8%EC%9D%B8%ED%95%98%EA%B8%B0_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS |

## chat

### chat_list

| event_label | 명세·사진 원문 | 지원 플랫폼 |
| --- | --- | --- |
| `chat__chat_list__chat_conversation__entry__click` | [11-16.쪽지리스트_대화창_클릭](../11-16.%EC%AA%BD%EC%A7%80%EB%A6%AC%EC%8A%A4%ED%8A%B8_%EB%8C%80%ED%99%94%EC%B0%BD_%ED%81%B4%EB%A6%AD.md) | ANDROID, IOS, WEB |

### footer

| event_label | 명세·사진 원문 | 지원 플랫폼 |
| --- | --- | --- |
| `chat__footer__chat_entry__footer_entry__click` | [11-19.푸터_쪽지_클릭](../11-19.%ED%91%B8%ED%84%B0_%EC%AA%BD%EC%A7%80_%ED%81%B4%EB%A6%AD.md) | WEB |

### header

| event_label | 명세·사진 원문 | 지원 플랫폼 |
| --- | --- | --- |
| `chat__header__chat_entry__header_entry__click` | [11-17.헤더_쪽지_클릭](../11-17.%ED%97%A4%EB%8D%94_%EC%AA%BD%EC%A7%80_%ED%81%B4%EB%A6%AD.md) | WEB |

## facility

### footer

| event_label | 명세·사진 원문 | 지원 플랫폼 |
| --- | --- | --- |
| `facility__footer__facility_entry__footer_entry__click` | [10-2. 푸터_교내 시설물 정보_클릭](../10-2.-%ED%91%B8%ED%84%B0_%EA%B5%90%EB%82%B4-%EC%8B%9C%EC%84%A4%EB%AC%BC-%EC%A0%95%EB%B3%B4_%ED%81%B4%EB%A6%AD.md) | WEB |

### header

| event_label | 명세·사진 원문 | 지원 플랫폼 |
| --- | --- | --- |
| `facility__header__facility_entry__header_entry__click` | [10-1. 헤더_교내 시설물 정보_클릭](../10-1.-%ED%97%A4%EB%8D%94_%EA%B5%90%EB%82%B4-%EC%8B%9C%EC%84%A4%EB%AC%BC-%EC%A0%95%EB%B3%B4_%ED%81%B4%EB%A6%AD.md) | WEB |

## 기능별 목차와 레거시

과거 label은 새 로깅 접두어 목차에 섞지 않고 기존 기능별 목차의 레거시 구간에 보존합니다.

- [공지사항](../%EA%B3%B5%EC%A7%80%EC%82%AC%ED%95%AD/README.md)
- [키워드 알림](../%ED%82%A4%EC%9B%8C%EB%93%9C%EC%95%8C%EB%A6%BC/README.md)
- [분실물](../%EB%B6%84%EC%8B%A4%EB%AC%BC/README.md)
- [쪽지](../%EC%AA%BD%EC%A7%80/README.md)
- [교내 시설물 정보](../%EA%B5%90%EB%82%B4%EC%8B%9C%EC%84%A4%EB%AC%BC%EC%A0%95%EB%B3%B4/README.md)
