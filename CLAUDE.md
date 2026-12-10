# 서울와인 크리스마스 프로모션 (GitHub Pages)

- 사이트: https://ireneikkim.github.io/Seoulwines_Christmas-Promotion/ (main 브랜치가 그대로 배포됨)
- `index.html`은 `images/` 폴더의 이미지를 순서대로 보여 주기만 합니다. 이미지를 HTML에 base64로 넣지 마세요.
- 상세페이지 이미지를 수정했으면 사용자에게 따로 묻지 말고 다음을 바로 진행합니다:
  1. `images/` 안의 같은 파일명으로 덮어쓰기 (새 섹션이면 번호 순서대로 추가하고 `index.html`에 `<img>` 추가)
  2. `python3 tools/bump_versions.py` 실행 (캐시 무효화용 `?v=` 해시 갱신)
  3. main에 커밋 후 `git push origin main` → 1~2분 뒤 사이트에 반영
