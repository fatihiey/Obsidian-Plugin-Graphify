import csv
from pathlib import Path


def safe_filename(title: str) -> str:
    name = title.strip()
    for ch in '<>:"/\\|?*':
        name = name.replace(ch, '-')
    name = name.replace(' ', '_').replace(',', '')
    while '__' in name:
        name = name.replace('__', '_')
    return (name or 'untitled') + '.md'


def make_markdown_files(csv_path: Path, out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    with csv_path.open(newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            title = row.get('Book Name') or row.get('title') or row.get('book name') or row.get('Title')
            author = row.get('Author') or row.get('author') or ''
            category = row.get('Category') or row.get('category') or ''
            status = row.get('status') or ''
            if not title:
                continue
            file_path = out_dir / safe_filename(title)
            content_lines = [f'# {title}', '']
            if author:
                content_lines.append(f'- Author: {author}')
            if category:
                content_lines.append(f'- Category: {category}')
            if status:
                content_lines.append(f'- Status: {status}')
            content_lines.extend(['', '## Notes', ''])
            file_path.write_text('\n'.join(content_lines), encoding='utf-8')


if __name__ == '__main__':
    base = Path('.')
    make_markdown_files(base / '.vscode' / 'input' / 'bookdata_lbms.csv', base / 'deliverables' / 'bookdata')
    make_markdown_files(base / '.vscode' / 'input' / 'Books_data - Sheet1.csv', base / 'deliverables' / 'Books_data')
    print('Created markdown files in deliverables/bookdata and deliverables/Books_data')
