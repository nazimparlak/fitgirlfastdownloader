# 🚀 FitGirl & FuckingFast Auto-Downloader Bot (IDM Supported)

This tool allows you to quickly and automatically download FuckingFast.co links from the FitGirl Repacks website.

Normally, when downloading large games, you are faced with dozens of different links. Clicking each link one by one, hitting the 'Download' button, and skipping annoying ads is a huge waste of time. This script solves exactly this problem by handling the entire process effortlessly on your behalf.

Depending on your preference, you can either download the files directly using your browser's (Chrome) built-in download manager, or you can add them to a queue using **Internet Download Manager (IDM)**. 

When you run the application for the first time, the system will redirect you to the IDM extension installation page. If you want to use IDM, you can install the extension; if not, you can simply skip the installation and press the `ENTER` key to proceed directly.

💡 **Developer Advice:** It is highly recommended to use IDM for downloads. As the downloads appear on the screen, you can press the 'Download Later' button to list all the files in a single queue and download them all together at maximum speed whenever you prefer.

---

## ⚡ Usage (No Code or Installation Required!)

You don't need to install Python or anything else! You can run it directly as a standalone `.exe`:

1. Download the latest version of the application (`IDM_Bot.exe` or Zip archive) from the **[Releases](#)** section to your computer.
2. Extract the program to a folder and double-click the `IDM_Bot.exe` file to run it.
3. The console screen that opens will ask for the **FitGirl Pastebin Link** (e.g., `https://paste.fitgirl-repacks.site/?88387d...`). Paste it there and press `ENTER`.
4. The bot will automatically fetch the links from the site and start downloading!

*(If you already have a ready-made line-by-line URL list from somewhere else, you can simply create a file named `linkler.txt` next to the program, paste your links inside, leave the link question empty, and start downloading directly).*

---

## 👨‍💻 For Developers (Running from Source Code)

If you want to modify the code or run it in pure `.py` format:

1. **Install Python** (Make sure *Add to PATH* is checked during installation).
2. Open your terminal and install the required libraries:
   ```bash
   pip install selenium webdriver-manager
   ```
3. Run the main code:
   ```bash
   python idm_otomasyon.py
   ```
*(The bot uses dynamic pathing, therefore it will keep its configurations inside its startup folder regardless of execution method.)*
