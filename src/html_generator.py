from pathlib import Path

from deploy import deploy
from markdown_parser.to_html import markdown_to_html_node


def extract_title(markdown: str):
    if '#' not in markdown:
        raise ValueError("Markdown formatting error no title present")
    return markdown.partition('#')[2].splitlines()[0].strip()


def generate_page(from_path: Path, template_path: Path, dest_path: Path, base: str):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path) as f:
        markdown = f.read()
    with open(template_path) as f:
        template = f.read()
    title = extract_title(markdown)
    html = markdown_to_html_node(markdown).to_html()
    template = template.replace("{{ Title }}", title)
    template = template.replace("{{ Content }}", html)
    template = template.replace('href="/', f'href="{base}')
    template = template.replace('src="/', f'src="{base}')
    with open(f"{dest_path}", "w") as f:
        f.write(template)

def generate_pages_recursive(dir_path_content: Path, template_path: Path, dest_dir_path: Path, base: str):
    template_file = Path(f"{template_path}/template.html")
    context_dirs = [dir_path_content]
    context_dirs.extend([p for p in dir_path_content.rglob('*') if p.is_dir()])
    for dir in context_dirs:
        pub_dir = dest_dir_path / dir.relative_to(dir_path_content)
        if not pub_dir.is_dir():
            pub_dir.mkdir()
        content_file = Path(f"{dir}/index.md")
        if content_file.is_file():
            dest_file = Path(f"{pub_dir}/index.html")
            generate_page(content_file, template_file, dest_file, base)