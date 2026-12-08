"""Check Phase 1/2 student source, optionally checking the published copies."""
import argparse
import ast
import re
from pathlib import Path
from urllib.request import urlopen

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("--remote", action="store_true")
args = parser.parse_args()
for number in (0, 11, 12, 13, 14, 15):
    page, = (root / "部落格版").glob(f"{number:02}-*.md")
    body = page.read_text(encoding="utf-8")
    assert not re.search(r"/home/pi/|trixie-20\d{6}|第\s*\d+\s*課|尚未實測|未完成|install_opencv\.py", body), page
    assert "<!-- INSTRUCTOR_NOTE -->" in body, page
    if number == 0:
        continue
    script, = (root / "chapters").glob(f"ch{number:02}-*/*.py")
    code = script.read_text(encoding="utf-8")
    ast.parse(code)
    assert re.findall(r"^```python\n(.*?)^```", body, re.M | re.S) == [code], page
    path = script.relative_to(root).as_posix()
    for prefix in ("https://github.com/Samuel-ncu/BA5077-RP5-compatibility/blob/main/",
                   "https://raw.githubusercontent.com/Samuel-ncu/BA5077-RP5-compatibility/main/"):
        url = prefix + path
        assert url in body, page
        if args.remote:
            with urlopen(url, timeout=30) as response:
                assert response.status == 200, url
                if "raw.githubusercontent.com" in url:
                    assert response.read().decode().replace("\r\n", "\n") == code, url
    print(page.name, "OK")
