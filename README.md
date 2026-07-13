# docenty-sales-landing — GitHub Pages 배포 전용 리포 (260713)

도메인별 영업 랜딩의 **읽기 전용 배포 사본**. 원격: `docenty-ehk/docenty-sales-landing` (Private).

## 역할 분리 (중요)

- **이 리포 = 랜딩만.** 문의폼은 여기 복제하지 않는다 — 폼은 Cloudflare Worker(`https://docenty-inquiry.docenty.workers.dev/`)가 서빙·수신 전담 (domain-landing-kit §0 역할 중복 금지).
- **이 리포는 볼트(Docenty) git과 별개의 독립 리포.** 볼트 히스토리를 원격에 연결하면 내부 문서·고객 실명 폴더가 통째로 올라가므로 금지 — 배포에 필요한 파일만 이 리포에 담는다.

## 작업 흐름

1. 랜딩 수정은 항상 원본(`..\public\<domain>-ai\`)에서.
2. 배포 직전 `sync_to_docs.py` 실행 → `docs\` 재생성 (직접 수정 금지).
3. 커밋 → push(본부장 승인) → GitHub Pages가 `docs\`를 서빙.

## 구조

```
docs\
  .nojekyll          ← 필수: 없으면 Jekyll이 _assets(언더스코어 폴더)를 배포에서 제외
  robots.txt         ← 전체 Disallow (색인 방지 1차)
  _assets\           ← 공용 로고·css
  construction\      ← 건설 랜딩 (index.html: noindex 메타 + CTA→Worker 폼)
  interior\          ← 자리만 (미배포)
  hospital\          ← 자리만 (미배포)
```

## GitHub Pages 설정 (본부장 직접 — 외부 설정)

Settings → Pages → Source: `Deploy from a branch` → Branch `main` / 폴더 `/docs` → Save.
배포 URL 예상: `https://docenty-ehk.github.io/docenty-sales-landing/construction/`

## Pages URL 확정 후 남은 일 (Code 담당)

1. Worker `ALLOWED_ORIGINS`에 `https://docenty-ehk.github.io` 추가 + 재배포 (없으면 폼 fetch가 CORS 거절 → mailto 폴백)
2. 콜드메일 가이드 [랜딩URL] 교체 (문의URL은 Worker 주소 유지)
