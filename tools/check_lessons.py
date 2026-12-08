"""檢查原教材的連結與語法，以及部落格版的家目錄路徑。"""
import ast
import json
from pathlib import Path
import re
import textwrap
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]


def links(markdown):
    text = re.sub(r'```.*?```', '', markdown, flags=re.S)
    for match in re.finditer(r'\]\(', text):
        start = match.end()
        depth = 1
        end = start
        while end < len(text) and depth:
            if text[end] == '(':
                depth += 1
            elif text[end] == ')':
                depth -= 1
            end += 1
        if depth == 0:
            yield text[start:end - 1].strip('<>')


FENCE = re.compile(r'^\s*(?:>\s*)*(?P<marker>\x60{3,}|~{3,})(?P<info>.*)$')
EXAMPLE = re.compile(r'帳號(?:為|是)')
HOME_SUBPATH = re.compile(r'/home/[A-Za-z0-9_.-]+/')
INDENTED_CODE = re.compile(r'^(?: {4}|	)\S')
LIST_ITEM = re.compile(r'^\s*(?:[-+*]|\d+[.)])\s+')
SENTENCE_END = re.compile(r'[。！？]|(?<=[.!?])\s+')


def check_prose_paths(paragraph, report):
    if not paragraph:
        return
    if LIST_ITEM.match(paragraph[0][1]):
        scopes = ['\n'.join(line for _, line in paragraph)]
    else:
        scopes = SENTENCE_END.split('\n'.join(line for _, line in paragraph))
    remaining = []
    for scope in scopes:
        remaining.extend([not EXAMPLE.search(scope)] * len(HOME_SUBPATH.findall(scope)))
    pos = 0
    for number, line in paragraph:
        count = len(HOME_SUBPATH.findall(line))
        if any(remaining[pos:pos + count]):
            report(number, line, 'home_path_without_account_example')
        pos += count


def check_home_paths(path):
    """Return one diagnostic per offending line in a blog article."""
    issues = []
    fence = None
    paragraph = []
    preceding_paragraph = []
    pi_output_example = False

    def report(number, line, rule):
        issues.append({'file': path.relative_to(ROOT).as_posix(), 'line': number,
                       'rule': rule, 'content': line})

    previous_blank = True
    for number, line in enumerate(path.read_text(encoding='utf-8-sig').splitlines(), 1):
        blank_before, previous_blank = previous_blank, not line.strip()
        match = FENCE.match(line)
        if fence:
            if (match and match['marker'][0] == fence[0]
                    and len(match['marker']) >= len(fence) and not match['info'].strip()):
                fence = None
            elif '/home/' in line and (
                    not pi_output_example or re.search(r'/home/(?!pi(?:/|(?=$|[\s\x22\x27\x60])))', line)):
                report(number, line, 'home_path_in_code')
        elif match:
            check_prose_paths(paragraph, report)
            fence = match['marker']
            info = match['info'].strip().split()
            pi_output_example = (not info or info[0] in {'text', 'plaintext', 'output'}) and (
                '以 pi 帳號為例' in ' '.join(text for _, text in (paragraph or preceding_paragraph)))
            paragraph = []
            preceding_paragraph = []
        elif not paragraph and INDENTED_CODE.match(line) and blank_before:
            if '/home/' in line:
                report(number, line, 'home_path_in_code')
        elif not line.strip():
            if paragraph:
                check_prose_paths(paragraph, report)
                preceding_paragraph = paragraph
                paragraph = []
        else:
            if LIST_ITEM.match(line) or (paragraph and line.startswith('#')):
                check_prose_paths(paragraph, report)
                paragraph = []
            paragraph.append((number, line))
    check_prose_paths(paragraph, report)
    return issues


def check():
    lessons = sorted(p for p in (ROOT / '教材').glob('*.md')
                     if p.name.startswith(('第 ', '補充 ', '使用 Flask')))
    issues = []
    blocks = 0
    for path in lessons:
        source = path.read_text(encoding='utf-8-sig')
        for target in links(source):
            if target.startswith(('https:', 'http:', 'mailto:', '#')):
                continue
            filename = unquote(target.split('#')[0])
            if not (path.parent / filename).exists():
                issues.append({'file': path.name, 'missing_file': target})
        for number, code in enumerate(re.findall(r'```python\n(.*?)```', source, re.S), 1):
            blocks += 1
            try:
                ast.parse(textwrap.dedent(code))
            except SyntaxError as exc:
                issues.append({'file': path.name, 'python_block': number,
                               'error': exc.msg, 'line': exc.lineno})
    scripts = sorted((ROOT / '教材/範例程式').glob('*.py'))
    for path in scripts:
        try:
            ast.parse(path.read_text(encoding='utf-8-sig'))
        except SyntaxError as exc:
            issues.append({'script': path.name, 'error': exc.msg, 'line': exc.lineno})
    # 只檢查面向學生的 NN-*.md 文章；比對紀錄、同步紀錄等內部文件不在範圍內。
    # 學生常把程式貼進未存檔的 Thonny 分頁執行，那時沒有 __file__，所以章節程式一律用 Path.home() 定位。
    for path in sorted((ROOT / 'chapters').glob('*/*.py')):
        if '__file__' in path.read_text(encoding='utf-8-sig'):
            issues.append({'file': path.relative_to(ROOT).as_posix(), 'rule': 'dunder_file_in_chapter_code'})
    blog = sorted((ROOT / '部落格版').glob('[0-9][0-9]-*.md'))
    for path in blog:
        issues.extend(check_home_paths(path))
    result = {'blog_files': len(blog), 'error_count': len(issues), 'lessons': len(lessons), 'python_blocks': blocks,
              'python_scripts': len(scripts), 'issues': issues,
              'scope': 'local file links, syntax and blog home paths; no hardware validation'}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return len(lessons) == 56 and not issues


if __name__ == '__main__':
    raise SystemExit(0 if check() else 1)
