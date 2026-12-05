# Grand-Theft-Auto-6-Repack
A Python script that allows for self-automated execution of the recompile of the game to just download automatically in the background without you manually clicking each link 76 times. An automated script that self-automates the process of downloading all 76 parts of the game.

Video https://www.youtube.com/watch?v=yKBfQIWgnMU&t=83s

<div align="center">

# DL.py — Multi-Part Archive Downloader

**Automated sequential downloading of multi-part archives from file hosts, powered by Python + Playwright.**

[![Python 3.x](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Playwright](https://img.shields.io/badge/Playwright-Chromium-2EAD33?logo=playwright&logoColor=white)](https://playwright.dev/python/)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-0078D6?logo=windows&logoColor=white)](#prerequisites)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/BadInfluence69/DL?style=social)](https://github.com/BadInfluence69/DL/stargazers)
[![GitHub last commit](https://img.shields.io/github/last-commit/BadInfluence69/DL)](https://github.com/BadInfluence69/DL/commits)
[![GitHub issues](https://img.shields.io/github/issues/BadInfluence69/DL)](https://github.com/BadInfluence69/DL/issues)
[![Downloads](https://img.shields.io/github/downloads/BadInfluence69/DL/total?label=Downloads&color=brightgreen)](https://github.com/BadInfluence69/DL/releases)

[Features](#-features) • [Screenshots](#-screenshots) • [Install](#-installation) • [Usage](#-usage) • [Configuration](#-configuration) • [FAQ](#-faq)

</div>

---

## 📖 Overview

**DL.py** walks through a list of multi-part archive links **one at a time**, clicks the download button on each, and saves the file to a folder you choose. It handles the annoying parts of file-host downloading for you:

- Closes stray **ad popup tabs** automatically while keeping the download tab active.
- **Pauses for human-verification** checks and waits for you to solve them in the browser.
- Uses a **persistent browser profile**, so cookies and site settings survive between runs.
- **Skips files you already have**, so re-running after a crash or rate-limit just picks up where it left off.

| | |
|---|---|
| **Language** | Python 3.x |
| **Browser engine** | Playwright (Chromium / Chrome for Testing) |
| **Target workflow** | Sequential multi-part downloads from file hosts with popup ads and anti-bot checks |
| **Default output folder** | `downloads/` — created next to `DL.py`, **not** in `C:\Users\<You>\Downloads` |
| **Session folder** | `pw_profile/` — stores cookies, session state, and site settings |
| **Resume rule** | Skips any existing file larger than **100,000 bytes (100 KB)** |

---

## ✨ Features

- 🔗 **Ordered queue** — paste your part links in order and let the script work through them.
- 🪟 **Popup killer** — extra tabs opened by ad clicks are closed instantly.
- 🛡️ **Verification-aware** — detects security checks and waits instead of failing.
- 💾 **Persistent session** — log in or pass a check once; it's remembered next run.
- ⏭️ **Smart resume** — completed parts are skipped on every re-run.
- 📂 **Custom output folder** — name the folder after the archive you're grabbing.
- 🖥️ **Visible browser** — you see exactly what's happening and can step in anytime.

---

## 📸 Screenshots

> Place your images in an `assets/` folder in the repo root so the paths below resolve.

| Terminal progress | Verification prompt | Output folder |
|:---:|:---:|:---:|
| ![Terminal Progress](assets/terminal-progress.png) | ![Security Verification](assets/security-verification.png) | ![Output Folder](assets/output-folder.png) |
| Part indexing (`[1/76]`, `[2/76]`), popup dismissal, download clicks, saved byte sizes | The human-verification screen where the script pauses for you | Completed parts saved inside your custom target directory |

<details>
<summary>🎬 Demo GIF</summary>

![Demo](assets/demo.gif)

</details>

---

## 🧰 Prerequisites

| Requirement | Notes |
|---|---|
| **Python 3.8+** | Download from [python.org](https://www.python.org/downloads/). On Windows, tick **Add Python to PATH** during install. |
| **Playwright** | Installed via pip (below). |
| **Chromium** | Installed via Playwright (below). |

---

## 🚀 Installation

**1. Install Playwright and the browser binaries**

```powershell
python -m pip install playwright
python -m playwright install chromium
```

**2. Get the script**

```powershell
git clone https://github.com/BadInfluence69/DL.git
cd DL
```

Or just download `DL.py` into any folder you like.

---

## ⚙️ Configuration

Open `DL.py` in any text editor and edit the two settings at the top.

**Your part links, in order:**

```python
URLS = [
    "https://example-host.com/file/part1.rar",
    "https://example-host.com/file/part2.rar",
    "https://example-host.com/file/part3.rar",
    # ...
]
```

**Where to save them:**

```python
OUTPUT_DIR = "downloads"
```

The folder is created automatically **inside the directory `DL.py` lives in**. For example:

```python
OUTPUT_DIR = "Grand Theft Auto 6"
```

creates a `Grand Theft Auto 6` subfolder right next to `DL.py`.

---

## ▶️ Usage

Run from the folder that contains `DL.py`:

```powershell
python DL.py
```

**What happens next**

1. A Chromium window opens using the `pw_profile/` session.
2. Each URL is visited in order; the download button is clicked.
3. Any popup tabs that appear are closed; the download tab stays active.
4. If a **security check** appears, the script waits — solve it in the browser and it continues on its own.
5. Each finished part is saved to `OUTPUT_DIR` and its size is printed.

**Interrupted or rate-limited?** Just run it again:

```powershell
python DL.py
```

Anything already downloaded (over 100 KB) is skipped and the queue resumes from the remaining parts.

---

## 🗂️ Project Structure

```
DL/
├── DL.py                  # The script — edit URLS and OUTPUT_DIR here
├── downloads/             # Default output folder (auto-created)
├── pw_profile/            # Persistent browser profile (auto-created)
├── assets/                # Screenshots / demo GIF for this README
│   ├── terminal-progress.png
│   ├── security-verification.png
│   ├── output-folder.png
│   └── demo.gif
├── README.md
└── LICENSE
```

> 💡 Add `downloads/` and `pw_profile/` to your `.gitignore` — they can get large and contain session cookies.

---

## ❓ FAQ

<details>
<summary><b>Why isn't the file in my normal Downloads folder?</b></summary>

By design. Files go to `OUTPUT_DIR`, which is relative to `DL.py`. This keeps every multi-part set together in one place.
</details>

<details>
<summary><b>A part was skipped but it's incomplete.</b></summary>

The resume check only looks at size (> 100 KB). Delete the bad part and re-run; it will be downloaded again.
</details>

<details>
<summary><b>The verification screen keeps appearing.</b></summary>

Make sure you're not deleting `pw_profile/` between runs — that folder is what remembers you passed the check.
</details>

<details>
<summary><b>Can I use my normal Chrome instead of Chromium?</b></summary>

Yes — Playwright can launch an installed Chrome by setting `channel="chrome"` in the launch call. Chromium is the default because it's installed with one command.
</details>

---

## 🏷️ Topics

`python` `playwright` `automation` `downloader` `download-manager` `browser-automation` `multi-part-archives` `file-host` `web-scraping` `popup-blocker` `anti-bot` `resume-download` `chromium` `windows` `powershell` `headful-browser` `persistent-profile`

> Add these under **About → Topics** on the repo page so people can find the project.

---

## 🤝 Contributing

Issues and pull requests are welcome. If you hit a file host that doesn't work, open an issue with the host name and what the page looked like when it stalled.

## ⚠️ Disclaimer

This tool automates clicking a download button in a browser. Only download content you have the right to access, and respect each host's terms of service.

## 📄 License

Released under the [MIT License](LICENSE).

---

<div align="center">

Made by [BadInfluence69](https://github.com/BadInfluence69) · If this saved you some clicks, consider leaving a ⭐

</div>


