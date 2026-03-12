import sys
import re
import html
import uuid
from typing import List, Dict
try:
    import mistune
    from mistune.renderers.html import HTMLRenderer
    from mistune.plugins import table
except ImportError:
    raise ImportError("请安装 mistune：pip install mistune")

class NowcoderRenderer(HTMLRenderer):
    """自定义渲染器，生成符合牛客网录题格式的 HTML（一行输出，公式原样保留）"""
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.in_code_block = False
    def block_code(self, code: str, info: str = None) -> str:
        self.in_code_block = True
        escaped = []
        for line in code.splitlines(keepends=True):
            line = html.escape(line)
            line = line.replace(' ', '&nbsp;')
            escaped.append(line)
        code_html = ''.join(escaped).rstrip('\n')
        lang = (info or 'cpp').strip()
        pretty_lang = f'lang-{lang}'
        self.in_code_block = False
        return f'<pre class="prettyprint {pretty_lang}">{code_html}</pre>'
    def block_quote(self, text: str) -> str:
        return f'<blockquote>{text}</blockquote>'
    def block_html(self, html_text: str) -> str:
        return html_text
    def block_hr(self) -> str:
        return '<hr />'
    def heading(self, text: str, level: int, **attrs) -> str:
        return f'<h{level}>{text}</h{level}>'
    def newline(self) -> str:
        return ''
    def paragraph(self, text: str) -> str:
        text = text.replace('\n', '<br />')
        return f'<div>{text}</div>'
    def list(self, body: str, ordered: bool, **attrs) -> str:
        tag = 'ol' if ordered else 'ul'
        return f'<{tag}>{body}</{tag}>'
    def list_item(self, text: str, **attrs) -> str:
        return f'<li>{text}</li>'
    def table(self, text: str, **attrs) -> str:
        return f'<table cellpadding="2" cellspacing="0" border="1" bordercolor="#000000">{text}</table>'
    def table_head(self, text: str) -> str:
        return f'<thead>{text}</thead>'
    def table_body(self, text: str) -> str:
        return f'<tbody>{text}</tbody>'
    def table_row(self, text: str) -> str:
        return f'<tr>{text}</tr>'
    def table_cell(self, text: str, **attrs) -> str:
        tag = 'th' if attrs.get('head') else 'td'
        return f'<{tag}>{text}</{tag}>'
    def double_emphasis(self, text: str) -> str:
        return f'<strong>{text}</strong>'
    def emphasis(self, text: str) -> str:
        return f'<em>{text}</em>'
    def codespan(self, text: str) -> str:
        return f'<code>{text}</code>'
    def linebreak(self) -> str:
        return '<br />'
    def text(self, text: str) -> str:
        return text
    def image(self, src: str, alt: str = "", title: str = None) -> str:
        return f'<img src="{src}" alt="{alt}" />'
    def link(self, link: str, text: str = None, title: str = None) -> str:
        return f'<a href="{link}">{text or link}</a>'
    def finalize(self, data: List[str]) -> str:
        return ''.join(data)

def protect_math_blocks(text: str) -> tuple[str, Dict[str, str]]:
    placeholder_map = {}
    def repl(match):
        content = match.group(1)
        placeholder = f"@@@MATH_BLOCK_{uuid.uuid4().hex}@@@"
        placeholder_map[placeholder] = f"$$\n{content}\n$$"
        return placeholder
    pattern = r'\$\$(.*?)\$\$'
    processed = re.sub(pattern, repl, text, flags=re.DOTALL)
    return processed, placeholder_map

def restore_math_blocks(text: str, placeholder_map: Dict[str, str]) -> str:
    for placeholder, original in placeholder_map.items():
        text = text.replace(placeholder, original)
    return text

def compact_html(html: str) -> str:
    """将非 <pre> 标签内的换行符替换为空格，保留代码块内部格式"""
    pre_blocks = []
    def save_pre(m):
        pre_blocks.append(m.group(0))
        return f'###PRE_{len(pre_blocks)-1}###'
    html = re.sub(r'(<pre\b[^>]*>.*?</pre>)', save_pre, html, flags=re.DOTALL | re.IGNORECASE)
    html = html.replace('\n', ' ')
    for i, block in enumerate(pre_blocks):
        html = html.replace(f'###PRE_{i}###', block)
    return html

def convert_md_to_nowcoder_html(md_text: str) -> str:
    protected_text, math_map = protect_math_blocks(md_text)
    renderer = NowcoderRenderer(escape=False)
    # 显式启用表格插件，确保表格被正确解析
    markdown = mistune.Markdown(renderer, plugins=[table.table])
    html_output = markdown(protected_text)
    html_output = restore_math_blocks(html_output, math_map)
    html_output = compact_html(html_output)
    return html_output

def main():
    if len(sys.argv) > 1:
        filepath = sys.argv[1]
        with open(filepath, 'r', encoding='utf-8') as f:
            md_content = f.read()
    else:
        sys.stdin = open(sys.stdin.fileno(), 'r', encoding='utf-8', buffering=True)
        md_content = sys.stdin.read()
    html_result = convert_md_to_nowcoder_html(md_content)
    if len(sys.argv) > 2:
        out_path = sys.argv[2]
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(html_result)
    else:
        sys.stdout.buffer.write(html_result.encode('utf-8'))

if __name__ == "__main__":
    main()