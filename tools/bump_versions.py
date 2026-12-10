"""index.html의 이미지 주소 뒤 ?v=값을 각 파일 내용 해시로 갱신합니다.
이미지를 바꾼 뒤 실행하면 방문자 브라우저 캐시가 즉시 새 이미지로 바뀝니다."""
import hashlib, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
index = root / "index.html"
html = index.read_text(encoding="utf-8")
def rep(m):
    path = m.group(1)
    f = root / path
    if not f.exists():
        return m.group(0)
    v = hashlib.sha1(f.read_bytes()).hexdigest()[:8]
    return f'src="{path}?v={v}"'
new = re.sub(r'src="(images/[^"?]+)(?:\?v=[0-9a-f]*)?"', rep, html)
if new != html:
    index.write_text(new, encoding="utf-8")
    print("updated")
else:
    print("no change")
