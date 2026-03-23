"""
FuckingFast.co Automator - Simple Version
-------------------------------------------
For each link:
  1. Go to page
  2. Click DOWNLOAD (1st click - opens ad)
  3. Close extra tabs
  4. Click DOWNLOAD again (2nd click - actual download)
  5. Wait a few seconds for IDM to trigger
  6. Move to next link

Installation:
  pip install selenium webdriver-manager

Usage:
  py idm_otomasyon.py
"""

import sys
import time
import ctypes
from pathlib import Path

try:
    if sys.stdout.encoding.lower() != 'utf-8':
        sys.stdout.reconfigure(encoding='utf-8')
except AttributeError:
    pass

# PyInstaller EXE compatibility base directory
if getattr(sys, 'frozen', False):
    BASE_DIR = Path(sys.executable).parent
else:
    BASE_DIR = Path(__file__).parent

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException

try:
    from webdriver_manager.chrome import ChromeDriverManager
    HAS_WDM = True
except ImportError:
    HAS_WDM = False

# ============================================================
#  SETTINGS
# ============================================================

LINKS_FILE    = BASE_DIR / "links.txt"   # One URL per line
# Wait between 1st and 2nd click (to let ad tab open)
CLICK_WAIT    = 1    # seconds

# Wait after 2nd click (for IDM to capture download)
IDM_WAIT      = 2    # seconds

# Max wait for finding button
BTN_TIMEOUT   = 20   # seconds

# ============================================================

# Fuckingfast.co DOWNLOAD button CSS/XPath selectors
SELECTORS = [
    (By.CSS_SELECTOR, "button.gay-button"),
    (By.CSS_SELECTOR, "button.link-button"),
    (By.XPATH,        "//button[normalize-space(text())='DOWNLOAD']"),
    (By.XPATH,        "//button[contains(@class,'download')]"),
]


def bring_console_to_front():
    if sys.platform == 'win32':
        import time
        time.sleep(2)  # Wait for Chrome to fully launch
        try:
            hwnd = ctypes.windll.kernel32.GetConsoleWindow()
            if hwnd:
                # Steal focus back via ALT key trick
                ctypes.windll.user32.keybd_event(0x12, 0, 0, 0) # Alt Down
                ctypes.windll.user32.keybd_event(0x12, 0, 2, 0) # Alt Up
                
                ctypes.windll.user32.ShowWindow(hwnd, 5) # SW_SHOW
                ctypes.windll.user32.SetForegroundWindow(hwnd)
        except:
            pass


def load_links():
    p = Path(LINKS_FILE)
    if not p.exists():
        return []
    links = [l.strip() for l in p.read_text("utf-8").splitlines()
             if l.strip().startswith("http")]
    return links

def extract_links(driver, paste_url):
    print(f"\n  [INFO] Navigating to: {paste_url}")
    try:
        driver.get(paste_url)
    except Exception as e:
        print(f"  [ERROR] Cannot open address: {e}")
        return []

    print("  [INFO] Page is loading, searching for FuckingFast links (up to 15s)...")
    wait = WebDriverWait(driver, 15)
    try:
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "a[href*='fuckingfast.co']")))
    except TimeoutException:
        print("  [ERROR] No 'fuckingfast.co' link found on this page, or timeout reached.")
        return []

    elements = driver.find_elements(By.CSS_SELECTOR, "a[href*='fuckingfast.co']")
    links = []
    for el in elements:
        href = el.get_attribute("href")
        if href and href not in links:
            links.append(href)

    if links:
        print(f"  [OK] Successfully extracted {len(links)} FuckingFast links!")
        p = Path(LINKS_FILE)
        p.write_text("\n".join(links), encoding="utf-8")
        print(f"  [OK] All links saved to '{LINKS_FILE}'.")
    else:
        print("  [ERROR] Links were detected but could not be read.")
    
    return links


def get_opts():
    opts = Options()
    opts.add_argument("--disable-blink-features=AutomationControlled")
    opts.add_argument("--disable-popup-blocking")
    opts.add_argument("--no-first-run")
    opts.add_argument("--no-default-browser-check")
    opts.add_argument("--hide-crash-restore-bubble")
    opts.add_experimental_option("excludeSwitches", ["enable-automation"])
    opts.add_experimental_option("useAutomationExtension", False)
    
    # 1) STANDALONE ISOLATED CHROME PROFILE
    bot_profile = BASE_DIR / "BotChromeProfili"
    opts.add_argument(f"--user-data-dir={bot_profile}")



    opts.page_load_strategy = 'eager'
    opts.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
    )
    return opts

def build_driver():
    import subprocess
    svc = Service(ChromeDriverManager().install()) if HAS_WDM else Service()
    svc.creation_flags = 0x08000000 # CREATE_NO_WINDOW for Pyinstaller

    print("  [DEBUG] Starting a NEW and PRIVATE Chrome instance for the bot...")
    driver = webdriver.Chrome(service=svc, options=get_opts())
    print("  [OK] WebDriver Started. IDM Extension is Automatically Active!")

    driver.set_page_load_timeout(30)
    driver.execute_cdp_cmd(
        "Page.addScriptToEvaluateOnNewDocument",
        {"source": "Object.defineProperty(navigator,'webdriver',{get:()=>undefined})"}
    )
    driver.maximize_window()
    return driver


def close_extra_tabs(driver, keep_handle):
    closed = 0
    for h in list(driver.window_handles):
        if h != keep_handle:
            try:
                driver.switch_to.window(h)
                driver.close()
                closed += 1
            except Exception:
                pass
    driver.switch_to.window(keep_handle)
    if closed:
        print(f"    ↳ Closed {closed} extra tabs.")


def find_button(driver, handle, timeout=BTN_TIMEOUT):
    driver.switch_to.window(handle)
    wait = WebDriverWait(driver, timeout)
    for by, sel in SELECTORS:
        try:
            return wait.until(EC.element_to_be_clickable((by, sel)))
        except TimeoutException:
            continue
    return None


def click_btn(driver, btn):
    try:
        btn.click()
    except Exception:
        driver.execute_script("arguments[0].click();", btn)


def process_link(driver, url, idx, total):
    print(f"\n{'='*55}")
    print(f"  [{idx}/{total}] {url.split('#')[1] if '#' in url else url}")
    print(f"{'='*55}")

    print("  [DEBUG] Navigating to page...")
    try:
        driver.get(url)
    except TimeoutException:
        print("  [WARNING] Page load took too long, proceeding anyway.")
    except WebDriverException as e:
        print(f"  [ERROR] Cannot open page: {e}")
        return False

    print("  [DEBUG] Page loaded, getting main tab handle...")
    main = driver.current_window_handle

    print("  [DEBUG] Searching for first button...")
    btn = find_button(driver, main)
    if btn is None:
        print("  [ERROR] DOWNLOAD button not found, skipping link.")
        return False

    print("  [1] Executing first click on DOWNLOAD button...")
    click_btn(driver, btn)

    print(f"  [DEBUG] Waiting {CLICK_WAIT} seconds for ads...")
    time.sleep(CLICK_WAIT)

    print("  [DEBUG] Closing extra ad tabs...")
    close_extra_tabs(driver, main)

    print("  [DEBUG] Searching for button a second time...")
    btn2 = find_button(driver, main, timeout=10)
    if btn2 is None:
        print("  [WARNING] Button not found for 2nd click, refreshing page...")
        driver.refresh()
        time.sleep(2)
        btn2 = find_button(driver, main)
        if btn2 is None:
            print("  [ERROR] 2nd click failed, skipping link.")
            return False

    print(f"  [2] Executing second click on DOWNLOAD button (actual download)...")
    click_btn(driver, btn2)

    print(f"  [DEBUG] Waiting for IDM ({IDM_WAIT} seconds)...")
    time.sleep(IDM_WAIT)

    print("  [DEBUG] Cleaning up ad tabs one last time...")
    close_extra_tabs(driver, main)

    print("  [OK] Completed.")
    return True


def main():
    print("+" + "="*53 + "+")
    print("| Fitgirl Repacks FuckingFast.co Automator - 2x Click System |")
    print("+" + "="*53 + "+\n")

    paste_url = input("  > Please enter the FitGirl/Pastebin link: ").strip()

    print("\n  [INFO] Browser is launching, please wait...")
    
    try:
        driver = build_driver()
        print("  [OK] Chrome launched successfully!\n")
    except Exception as e:
        print(f"\n[ERROR] Chrome failed to launch: {e}")
        print("Solution: Close Chrome completely and try again.")
        input("Press ENTER to exit...")
        return

    # First Run Check (IDM Extension Store Redirect)
    bot_profile = BASE_DIR / "BotChromeProfili"
    is_first_run_file = bot_profile / ".first_run_completed"
    
    if not is_first_run_file.exists():
        print("\n" + "="*60)
        print("  [IMPORTANT] FIRST RUN - MANUAL EXTENSION INSTALLATION")
        print("  You are now being redirected to the official IDM Chrome Store page.")
        print("  Required actions:")
        print("  1. Click the 'Add to Chrome' button on the opened Chrome tab.")
        print("  2. Successfully install the extension.")
        print("  3. AFTER installation, return to this black screen (terminal).")
        print("="*60)
        
        try:
            driver.get("https://chromewebstore.google.com/detail/idm-integration-module/ngpampappnmepgilojfohadhhmbhlaek")
        except:
            pass
            
        bring_console_to_front()
        input("\n  >>> Press ENTER to continue AFTER COMPLETING the extension installation... <<<")
        is_first_run_file.parent.mkdir(parents=True, exist_ok=True)
        is_first_run_file.touch()
        print("  [OK] First setup recorded. Starting operations...\n")

    if paste_url:
        extracted = extract_links(driver, paste_url)
        if not extracted:
            print("  [ERROR] Site could not be processed, closing program.")
            driver.quit()
            return

    links = load_links()
    total = len(links)
    if total == 0:
        print("  [ERROR] No downloadable links found (links.txt is empty or missing).")
        driver.quit()
        return

    print(f"\n  Total links in queue : {total}")
    print(f"  Click wait interval  : {CLICK_WAIT}s  |  IDM wait: {IDM_WAIT}s\n")

    ok_count  = 0
    err_count = 0
    err_list  = []

    print("  [INFO] Operations are starting...")

    try:
        for i, url in enumerate(links, start=1):
            if process_link(driver, url, i, total):
                ok_count += 1
            else:
                err_count += 1
                err_list.append((i, url))

    except KeyboardInterrupt:
        print("\n\n  [STOPPED] Cancelled by user.")

    finally:
        print(f"\n  Successful: {ok_count}  |  Failed: {err_count}")
        if err_list:
            print("\n  Failed links:")
            for i, u in err_list:
                print(f"    [{i}] {u}")

        input("\n  Done! Press ENTER to close the browser...")
        try:
            driver.quit()
        except Exception:
            pass


if __name__ == "__main__":
    main()
