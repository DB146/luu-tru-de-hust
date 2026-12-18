#!/usr/bin/env python3
"""Ghép các đề của một môn thành một file PDF có mục lục.

Cách dùng:  python3 scripts/build.py giai-tich-1
Kết quả:    build/<slug>.pdf
"""
import json, math, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = re.compile(r'^(?P<code>MI\w+?)_(?P<sem>\d{5})_(?P<n>\d+)$')


def collect(subject_dir, cfg):
    order = {c: i for i, c in enumerate(cfg['code_order'])}
    exams = []
    for f in subject_dir.rglob('MI*.tex'):
        m = NAME.match(f.stem)
        if not m:
            sys.exit(f'Tên file sai định dạng: {f}')
        exams.append((-int(m['sem']), order.get(m['code'], 99), int(m['n']), m['code'], m['sem'], f))
    exams.sort(key=lambda e: e[:3])
    return exams


def toc(exams, cfg):
    """Mục lục tự chia trang: mỗi trang 2 cột, mỗi cột tối đa `per_col` dòng.

    minipage không tự ngắt trang nên số dòng mỗi trang được chia sẵn ở đây.
    Trang đầu có thêm tiêu đề nên mỗi cột chứa ít hơn `title_rows` dòng.
    Chỉnh `toc_rows_per_col` trong subject.json nếu font/khổ giấy thay đổi.
    """
    per_col = int(cfg.get('toc_rows_per_col', 40))
    title_rows = 2
    rows = []
    bold, prev = False, None
    for i, (_, _, n, code, sem, _f) in enumerate(exams, 1):
        label = f'ĐỀ {n}' + ('' if code == cfg['default_code'] else f' ({code})')
        if sem != prev:  # đổi học kỳ thì đổi kiểu chữ: đậm / thường xen kẽ
            bold, prev = not bold, sem
        semtxt = f'\\textbf{{{sem}}}' if bold else sem
        rows.append(f'  \\tocrow{{{label}}}{{{semtxt}}}{{\\pageref{{exam:{i}}}}}')

    # chia dòng thành các trang (mỗi trang = 2 cột)
    pages, pos = [], 0
    while pos < len(rows):
        cap = 2 * (per_col - (title_rows if not pages else 0))
        chunk = rows[pos:pos + cap]
        pos += len(chunk)
        pages.append(chunk)

    out = [r'\thispagestyle{empty}', r'\begingroup', r'\setlength{\parskip}{1.2pt}']
    for k, chunk in enumerate(pages):
        if k == 0:
            out += [r'\begin{center}', f"  {{\\normalsize\\bfseries {cfg['title']}}}", r'\end{center}',
                    r'\vspace{0.2em}', '']
        else:
            out += [r'\newpage', r'\thispagestyle{empty}']
        half = math.ceil(len(chunk) / 2)  # trang cuối: chia đều hai cột
        left, right = chunk[:half], chunk[half:]
        out += [r'\noindent', r'\begin{minipage}[t]{0.48\linewidth}', r'  \tochead', *left,
                r'\end{minipage}\hfill',
                r'\begin{minipage}[t]{0.48\linewidth}',
                r'  \noindent\vphantom{Đ}\par\vspace{0.15em}', *right, r'\end{minipage}']
    out += [r'\endgroup', r'\newpage', '']
    return '\n'.join(out)


def main():
    slug = sys.argv[1] if len(sys.argv) > 1 else 'giai-tich-1'
    sdir = ROOT / 'source' / slug
    cfg = json.loads((sdir / 'subject.json').read_text(encoding='utf-8'))
    exams = collect(sdir, cfg)
    out = ROOT / 'build'
    out.mkdir(exist_ok=True)
    parts = [(sdir / 'header.tex').read_text(encoding='utf-8'), r'\begin{document}', toc(exams, cfg)]
    for *_, f in exams:
        parts.append(f'%--- {f.stem}\n' + f.read_text(encoding='utf-8') + r'\newpage' + '\n')
    parts.append(r'\end{document}')
    tex = out / f'{slug}.tex'
    tex.write_text('\n'.join(parts), encoding='utf-8')
    for _ in range(2):  # lượt 2 để số trang trong mục lục đúng
        r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', tex.name],
                           cwd=out, stdout=subprocess.DEVNULL)
        if r.returncode:
            log = (out / f'{slug}.log').read_text(encoding='utf-8', errors='replace').splitlines()
            print('--- Lỗi LaTeX (trích từ file .log) ---')
            for i, line in enumerate(log):
                if line.startswith('!'):
                    print('\n'.join(log[i:i + 8]))
                    break
            else:
                print('\n'.join(log[-25:]))
            sys.exit(1)
    print(f'OK: {len(exams)} đề -> {out / (slug + ".pdf")}')


if __name__ == '__main__':
    main()
