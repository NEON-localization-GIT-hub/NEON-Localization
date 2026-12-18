"""Validate the NEON 3D Viewer catalog and all positional translations."""
import re
from pathlib import Path

root = Path(__file__).resolve().parent
def lines(path):
    data = path.read_bytes()
    if b'\r' in data or data.startswith(b'\xef\xbb\xbf') or b'\0' in data:
        raise ValueError(path)
    return data.decode("utf-8").splitlines()

tags, ids, texts = set(), set(), set()
for row in lines(root / 'index.txt'):
    tag, num, rev, name = row.split(' ', 3)
    if not re.fullmatch(r'[a-z]{2,3}(?:-[A-Za-z]{2,4})?', tag) or tag in tags:
        raise ValueError(row)
    if not re.fullmatch(r'[0-9]{3}', num) or num in ids or not name.strip() or int(rev) < 1:
        raise ValueError(row)
    tags.add(tag)
    ids.add(num)
    f = root / 'lang' / (num + '.txt')
    header, *body = lines(f)
    code = 'UA' if tag == 'uk' else tag.upper()
    if header != f'🌐«{code}»' or len(body) != 131 or tuple(body) in texts:
        raise ValueError(f)
    texts.add(tuple(body))
    for n, line in enumerate(body, 1):
        if not re.fullmatch(r'&«.+»', line) or not line[2:-1].strip() or '�' in line:
            raise ValueError((f, n))
    if body[5] != body[80] or body[55] != body[74]:
        raise ValueError((f, 'repeated labels'))
if ids != {p.stem for p in (root / 'lang').glob('*.txt')} or not ids:
    raise ValueError('catalog and files differ')
print(f'{len(ids)} unique translations, {len(ids)*131} entries')
