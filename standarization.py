from pathlib import Path

md_files = list(Path('.').rglob('*.md'))

for file in md_files:
    new_name = file.name.replace('.md', '').upper()
    new_path = file.with_name(new_name + '.md')
    file.rename(new_path)