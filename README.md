# md2nowcoder 🧙‍♂️📝

将 Markdown 文档转换为**牛客网**录题系统可直接粘贴的 HTML 格式，保留 LaTeX 公式、代码块、列表等元素，输出紧凑无多余换行。

## 🎯 开发动机

天下苦牛客录题久矣，空有 Markdown 题目却无法一键导入， `Ctl+cv`，`*` 满天飞 ；插入 html 代码，不适配。（适当扩写，体现牛客录题困难，记得删掉括号，记得押韵）  
如果你正在为牛客录题所烦恼，那么就让这个项目来解你的燃眉之急！（应该可以吧？）

## ✨ 特性

- **公式原样保留**：`$...$` 和 `$$...$$` 中的 LaTeX 代码不会被转义或替换，方便后续人工校对。
- **代码块智能转换**：  
  ` ```cpp ` $\to$ `<pre class="prettyprint lang-cpp">`，内部空格转为 `&nbsp;`，保留缩进和换行。
- **牛客兼容样式**：生成 `<div>` 包裹段落，`<blockquote>` 用于引用，`<ol>/<ul>` 列表，表格添加牛客标准属性。
- **紧凑输出（一行模式）**：移除所有非代码块内的换行符，用空格代替，避免牛客导入时出现多余空行，同时确保 LaTeX token 不被粘连（例如 `\frac\nb\nc` $\to$ `\frac b c` 仍可正常解析）。
- **纯 Python 实现**：基于 `mistune` 解析器，易于定制和扩展。
- **UTF-8 全程支持**：正确处理中文，避免乱码。

## 📦 安装

确保 Python 3.7+ 环境，安装依赖：

```bash
pip install mistune
```

## 🚀 使用方法

### 命令行方式

```bash
# 将 a.md 转换为 out.html
python md2nowcoder.py a.md out.html

# 或使用管道   不推荐，容易出现乱码
cat a.md | python md2nowcoder.py > out.html
```

### Python 模块调用

```python
from md2nowcoder import convert_md_to_nowcoder_html

with open('input.md', 'r', encoding='utf-8') as f:
    md = f.read()

html = convert_md_to_nowcoder_html(md)
with open('output.html', 'w', encoding='utf-8') as f:
    f.write(html)
```

## 📋 示例

**输入 Markdown** (`example.md`)：

```markdown
## 示例

| 函数名 | 元数 | 说明     |
|-------|------|----------|
| f     | 2    | 加法函数 |
| g     | 1    | 取反函数 |

> **我** *喜欢* **你**，  
> <u>***牛牛***</u>。
> - --- -
> 这，这对吗？

<u>为了</u>**你**，**我** 要 *手撕* ***求根公式***！！！

1. 1
2. 2

| 行 | $\frac{\phantom{2}(}{)\phantom{2}}$ | 不好 |
| -------- | ----------------------------------- | ------------------------------------------------------------ |
| 彳       | ${}^Q{}_A{}^{\phantom{1}Q}$         | $\int_我^你\mathrm{d}s = \left\| \text{Distance}\left(_我^你\right)\right\|$ |
| $\infty$ | 孬                                  | 亍                                                           |

- 1
- 2


$$
\begin{array}{l} 
a\mathop{{x}}\nolimits^{{2}}+bx+c=0 \\ 
\Delta =\mathop{{b}}\nolimits^{{2}}-4ac \\ 
\mathop{{x}}\nolimits_{{1,2}}=\frac{{-b \pm  
\sqrt{{\mathop{{b}}\nolimits^{{2}}-4ac}}}}{{2a}} \\ 
\mathop{{x}}\nolimits_{{1}}+\mathop{{x}}\nolimits_{{2}}=-\frac{{b}}{{a}} \\ 
\mathop{{x}}\nolimits_{{1}}\mathop{{x}}\nolimits_{{2}}=\frac{{c}}{{a}} 
\end{array}
$$
```

**运行**：

```bash
python md2nowcoder.py example.md result.html
```

**输出 HTML** (`result.html`) 为一行紧凑代码，可以直接粘贴到牛客录题的插入公式部分。（如果你的题目内没有 LaTeX 但是又有有序/无序 列表的话，推荐你将该项目的输出内容直接粘贴到 HTML代码 里，因为插入公式不支持创建列表，得手动更改 ）

## ⚠️ 注意事项

- **公式内换行**：块级公式 `$$...$$` 内部的换行会被替换为空格以防 token 粘连。例如 `\frac\nb\nc` 变为 `\frac b c`，一般来说这并不会导致 LaTeX 出现问题。
- **代码块内空格**：代码块中的空格全部转换为 `&nbsp;`，以保证缩进在 HTML 中可见。
- **下划线、上标等**：Markdown 原生不支持，请直接使用 HTML 标签 `<u>`、`<sup>`、`<sub>`，它们会被原样保留。
- **牛客导入后**：若发现公式渲染异常，请检查 LaTeX 语法是否正确；代码块可能需要手动指定语言（默认 cpp）。

## 🤝 贡献

欢迎 Issue 和 PR！如果您遇到任何 bug 或有改进建议，请开 Issue 讨论，我会尽我能力范围内的 <HX721CD6A144043CC8>最大<sub>?</sub></HX721CD6A144043CC8> 努力。

## 🤖 AI 创作声明

本项目的部分代码和文档由人工智能助手<sub>（DeepSeek）</sub>辅助生成，并在人类<sub style="font-size: 0.4em;"> ~~我说你其实不像人类~~ </sub>作者的指导下进行修改和完善。我们相信技术的透明性，特此声明。

## 📄 许可证

[MIT](LICENSE) © 2026 md2nowcoder