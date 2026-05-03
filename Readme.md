# Web Clipper for Obsidian

A powerful, modular web clipper built with Python and Playwright. It extracts web articles and seamlessly converts them into clean, Obsidian-ready Markdown files, complete with local image attachments and YAML frontmatter.

## 🌟 Features

- **Obsidian-Ready Formatting**: Automatically generates standard YAML frontmatter (title, author, published date, source URL, description) and adds a clean metadata block inside the markdown body.
- **Local Image Downloading**: Never lose an image to a dead link again. It automatically downloads all images, saves them to an `Attachment` folder, and replaces the links in the markdown with local relative paths.
- **Smart Filenames**: Safely truncates and cleans article titles to prevent OS file path errors, while appending suffixes to prevent accidental overwrites.
- **Platform-Specific Adapters**: Built-in specialized adapters to bypass complex DOM structures:
  - **WeChat Official Accounts**: Bypasses lazy-loading (`data-src`) and extracts the pure article content, avoiding cluttered boilerplate.
  - **Zhihu**: Automatically expands "Read More" buttons, fetches HD images, and strips login popups.
  - **X (Twitter)**: Extracts tweet text, images, and author info from chaotic DOM and reconstructs it into clean HTML.
- **Anti-Bot Bypass**: Uses `playwright-stealth` and a Persistent Context. You can log in once, and the clipper will reuse your session to bypass strict WAFs (like Zhihu's `40362` error or X's login walls).

## 📂 Project Structure

```text
.
├── clipper/                  # Core application source code
│   ├── adapters/             # Platform-specific scrapers (WeChat, Zhihu, Twitter, etc.)
│   ├── core/                 # Browser management and processing pipeline
│   ├── extractor/            # General fallback content extractors (Readability, Trafilatura)
│   ├── processor/            # Post-processing (HTML cleaning, Markdown conversion, image downloading)
│   └── storage/              # Obsidian file saving logic
├── browser_data/             # Persisted browser session (cookies, local storage) - IGNORED by Git
├── Clippings/                # Output folder for generated Markdown files - IGNORED by Git
├── Attachment/             # Output folder for downloaded images - IGNORED by Git
├── login.py                  # Helper script to log in and save browser session
├── links.txt                 # Input file containing URLs to clip (one per line)
├── Extract_Links.bat         # Scans current directory for URLs
├── Extract_Links_Recursion.bat # Recursively scans subdirectories for URLs
├── requirements.txt         # Python dependencies
└── README.md                # This file
```

### Directory Purposes

- **`clipper/adapters/`**: Contains specialized adapters for different websites. Each adapter handles platform-specific DOM quirks (e.g., lazy-loading images, login popups).
- **`clipper/core/`**: Core logic including `browser.py` (Playwright wrapper) and `pipeline.py` (orchestrates the entire scraping flow).
- **`clipper/extractor/`**: General-purpose content extraction fallbacks using libraries like `readability-lxml` and `trafilatura`.
- **`clipper/processor/`**: Post-processing modules that clean HTML, convert to Markdown, and download images locally.
- **`clipper/storage/`**: Handles file writing, filename sanitization, and YAML frontmatter generation.
- **`browser_data/`**: Persistent browser context (created by `login.py`). Stores cookies so you don't need to log in every time.
- **`Clippings/`**: The output folder where your clipped Markdown files are saved.
- **`Images/`**: The folder where all downloaded images are stored (referenced by the Markdown files).

## 🚀 Installation

1. Make sure you have Python installed.
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Install the Playwright Chromium browser:
   ```bash
   python -m playwright install chromium
   ```

## 📖 Usage

### Step 1: Authentication (Optional but Recommended)
Platforms like Zhihu and X aggressively block headless browsers. To bypass this, you need to save your login state locally:
```bash
python login.py
```
A browser window will open. Manually log in to Zhihu, Twitter, or any other required sites. Once you are logged in, **close the browser window**. Your cookies and session are now saved in the `browser_data` directory.

### Step 2: Prepare URLs
Add the URLs you want to clip into `links.txt` in the root directory (one URL per line).

**💡 Bonus: Link Extraction Scripts**
If you have URLs scattered across your notes, you can use the provided Windows batch scripts to automatically generate the `links.txt`:
- **`Extract_Links.bat`**: Scans all `.txt` and `.md` files in the current directory, extracts all HTTP/HTTPS links, removes duplicates, and saves them to `links.txt`.
- **`Extract_Links_Recursion.bat`**: Does the exact same thing, but **recursively** scans all subdirectories.
*(Simply double-click the script file to run it).*

### Step 3: Run the Clipper
```bash
python -m clipper.main
```
The clipper will process each URL in the background.

## 📁 Output Structure

Your clipped files will be saved in the `Clippings` folder:
```text
Clippings/
├── Article Title.md
├── Another Article_1.md
Attachment/
├── a1b2c3d4e5.png
└── f6g7h8i9j0.webp
```

## 🛠 Extending the Clipper

This project uses a modular architecture. If you want to support a new complex website, simply create a new adapter in `clipper/adapters/` inheriting from `BaseAdapter`, implement `match()`, `preprocess()`, and `extract()`, and register it in `clipper/main.py`.

