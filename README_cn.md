# 网页剪藏工具 (Web Clipper for Obsidian)

一个基于 Python 和 Playwright 构建的强大、模块化网页剪藏工具。它能够提取网页文章并将其无缝转换为干净的、完美适配 Obsidian 的 Markdown 文件，同时支持图片本地化和 YAML 属性块。

## 🌟 核心特性

- **完美适配 Obsidian**：自动在文件顶部生成标准的 YAML Frontmatter（包含标题、作者、发布时间、来源链接、摘要），并在正文标题下方生成优雅的元数据引用块。
- **图片自动本地化**：告别图片防盗链和死链。程序会自动异步下载文章内的所有图片，存入 `Attachment` 文件夹，并将 Markdown 中的图片链接替换为本地相对路径。
- **智能文件命名**：自动过滤 Windows 不支持的特殊字符，智能截断过长标题，并在遇到重名文件时自动添加序号后缀，绝不覆盖原有数据。
- **专属平台深度适配 (Adapters)**：内置针对几大毒瘤排版平台的专属解析器：
  - **微信公众号**：绕过 `data-src` 图片懒加载机制，精准定位真实正文，剔除外围冗余脚本。
  - **知乎**：自动模拟点击“展开阅读全文”，提取高清原图，并暴力清除恼人的登录弹窗和顶部悬浮栏。
  - **X (Twitter)**：降维打击瀑布流 DOM，提取推文文本、配图和作者，将其重组为干净的结构化内容。
- **绕过反爬机制**：集成了 `playwright-stealth` 和持久化会话（Persistent Context）机制。只需登录一次，即可带着真实的用户状态在后台抓取，轻松绕过知乎的安全验证（40362报错）和 X 的强制登录墙。

## 📂 项目结构

```text
.
├── clipper/                  # 核心应用程序源代码
│   ├── adapters/             # 平台专属解析器（微信、知乎、Twitter 等）
│   ├── core/                 # 浏览器管理和处理流水线
│   ├── extractor/            # 通用兜底内容提取器（Readability, Trafilatura）
│   ├── processor/            # 后处理模块（HTML 清理、Markdown 转换、图片下载）
│   └── storage/              # Obsidian 文件存储逻辑
├── browser_data/             # 持久化的浏览器会话（Cookie、本地存储）- Git 忽略
├── Clippings/                # 生成的 Markdown 文件输出目录 - Git 忽略
├── Attachment/             # 下载的图片存储目录 - Git 忽略
├── login.py                  # 辅助脚本，用于登录并保存浏览器会话
├── links.txt                 # 输入文件，包含待抓取的链接（每行一个）
├── Extract_Links.bat         # 扫描当前目录下所有文件的链接
├── Extract_Links_Recursion.bat # 递归扫描子目录下所有文件的链接
├── requirements.txt         # Python 依赖列表
└── README_cn.md             # 本文件
```

### 目录作用说明

- **`clipper/adapters/`**：包含针对不同网站平台的专属适配器。每个适配器负责处理对应平台特殊的 DOM 结构（如图片懒加载、登录弹窗等）。
- **`clipper/core/`**：核心逻辑，包含 `browser.py`（Playwright 浏览器封装）和 `pipeline.py`（编排整个抓取流程）。
- **`clipper/extractor/`**：通用兜底内容提取器，使用 `readability-lxml` 和 `trafilatura` 等库尝试提取网页正文。
- **`clipper/processor/`**：后处理模块，负责清理 HTML、转换为 Markdown、并下载图片到本地。
- **`clipper/storage/`**：负责文件的写入、文件名过滤和 YAML 前置属性（Frontmatter）的生成。
- **`browser_data/`**：由 `login.py` 创建的持久化浏览器上下文，用于保存 Cookie 和登录状态，避免每次都需要手动登录。
- **`Clippings/`**：输出目录，存放抓取成功后生成的 Markdown 笔记文件。
- **`Attachment/`**：输出目录，存放所有自动下载的本地图片（Markdown 文件中通过相对路径引用此目录）。

## 🚀 安装指南

1. 请确保你的电脑已安装 Python。
2. 安装项目依赖：
   ```bash
   pip install -r requirements.txt
   ```
3. 安装 Playwright 所需的浏览器内核：
   ```bash
   python -m playwright install chromium
   ```

## 📖 使用方法

### 第一步：保存登录状态（强烈建议）
知乎和 X 等平台会对无头浏览器进行极严的拦截。为了解决这个问题，请先运行本地持久化登录脚本：
```bash
python login.py
```
这会弹出一个真实的浏览器界面。请在这个窗口中手动扫码或密码登录知乎、X 等平台。登录完成后，**直接点击右上角关闭整个浏览器窗口**。
此时，你的登录状态和 Cookie 已经被永久保存在了本地的 `browser_data` 文件夹中。

### 第二步：准备要抓取的链接
将你需要抓取的网页链接复制到项目根目录下的 `links.txt` 文件中（每行一个链接）。

**💡 辅助小工具：一键提取链接**
如果你的链接散落在各种笔记或文本文档中，可以直接使用项目内附带的 Windows 批处理脚本一键生成 `links.txt`：
- **`Extract_Links.bat`**：扫描当前目录下的所有 `.txt` 和 `.md` 文件，提取其中的所有 HTTP/HTTPS 链接并去重，最终输出到 `links.txt`。
- **`Extract_Links_Recursion.bat`**：功能同上，但会**递归扫描**（包括所有子文件夹在内）的文本文件进行提取。
*(只需双击运行对应的 `.bat` 文件即可自动完成)*

### 第三步：运行剪藏程序
```bash
python -m clipper.main
```
程序将在后台静默运行，依次处理 `links.txt` 中的链接，并在控制台实时打印进度。

## 📁 输出目录

抓取完成后，所有的笔记都会保存在根目录自动创建的 `Clippings` 文件夹中，图片则保存在同级的 `Attachment` 文件夹中：
```text
Clippings/
├── 某篇文章真实标题.md
├── 另一篇同名文章_1.md
Attachment/
├── a1b2c3d4e5.png
└── f6g7h8i9j0.webp
```

## 🛠 扩展支持

本项目采用了高度解耦的模块化架构。如果你想让它完美支持某个排版特殊的网站，只需在 `clipper/adapters/` 目录下新建一个继承自 `BaseAdapter` 的适配器，实现 `match()`、`preprocess()` 和 `extract()` 方法，最后在 `clipper/main.py` 的 Pipeline 中注册即可。