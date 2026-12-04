import os
import time
from playwright.sync_api import sync_playwright

URLS = [
    "https://fuckingfast.co/pz8s3hqei9jc#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part01.rar",
    "https://fuckingfast.co/u5ivwasasiyf#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part02.rar",
    "https://fuckingfast.co/pqwheeu8eol7#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part03.rar",
    "https://fuckingfast.co/s9lepdtb8h68#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part04.rar",
    "https://fuckingfast.co/2t691ec8fezt#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part05.rar",
    "https://fuckingfast.co/nr6dy6eoz83o#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part06.rar",
    "https://fuckingfast.co/i7snjnq6gykv#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part07.rar",
    "https://fuckingfast.co/c1y0axvz2ch8#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part08.rar",
    "https://fuckingfast.co/bg4za8fmq866#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part09.rar",
    "https://fuckingfast.co/wv68oyesfg3i#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part10.rar",
    "https://fuckingfast.co/cxr7bq63ns6a#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part11.rar",
    "https://fuckingfast.co/0vv9ymkw70xc#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part12.rar",
    "https://fuckingfast.co/1em53zcxnapx#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part13.rar",
    "https://fuckingfast.co/hgpko9he86c9#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part14.rar",
    "https://fuckingfast.co/chmo9c37vndu#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part15.rar",
    "https://fuckingfast.co/j60nxm9ojcu3#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part16.rar",
    "https://fuckingfast.co/3j9ic0upzqrn#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part17.rar",
    "https://fuckingfast.co/g8fesabvuwj4#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part18.rar",
    "https://fuckingfast.co/pfy5ruukadwx#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part19.rar",
    "https://fuckingfast.co/40t9rqfzqwyj#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part20.rar",
    "https://fuckingfast.co/415ffvpa4w85#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part21.rar",
    "https://fuckingfast.co/hr4c88cdasvc#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part22.rar",
    "https://fuckingfast.co/az72hoqmq8z6#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part23.rar",
    "https://fuckingfast.co/otepqlqvxttz#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part24.rar",
    "https://fuckingfast.co/pafdkgy17rpi#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part25.rar",
    "https://fuckingfast.co/mjzipxi9oam8#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part26.rar",
    "https://fuckingfast.co/s284dv4udzx2#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part27.rar",
    "https://fuckingfast.co/ybv9q2weydwv#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part28.rar",
    "https://fuckingfast.co/fi1oldgdyt2t#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part29.rar",
    "https://fuckingfast.co/qzz3uk0xt6yy#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part30.rar",
    "https://fuckingfast.co/pdiv0egzqcko#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part31.rar",
    "https://fuckingfast.co/r4xe9mdx34r7#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part32.rar",
    "https://fuckingfast.co/g87kk7paurbk#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part33.rar",
    "https://fuckingfast.co/nfsirtxp5mem#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part34.rar",
    "https://fuckingfast.co/ryyl2glvad2r#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part35.rar",
    "https://fuckingfast.co/x3fa03lywk0f#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part36.rar",
    "https://fuckingfast.co/bwd1uzvnb1rr#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part37.rar",
    "https://fuckingfast.co/ir02unqbb5bn#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part38.rar",
    "https://fuckingfast.co/tyc4w6yqxcwt#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part39.rar",
    "https://fuckingfast.co/xr6luxmq6dn0#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part40.rar",
    "https://fuckingfast.co/3n1mlal8rlaf#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part41.rar",
    "https://fuckingfast.co/4r3k5vh7ocns#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part42.rar",
    "https://fuckingfast.co/dvru2miviyhf#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part43.rar",
    "https://fuckingfast.co/cs96itpy9omz#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part44.rar",
    "https://fuckingfast.co/erck1118i8j6#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part45.rar",
    "https://fuckingfast.co/jtxg7la6fjtf#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part46.rar",
    "https://fuckingfast.co/abmk33yegf5k#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part47.rar",
    "https://fuckingfast.co/skqdujaf1mia#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part48.rar",
    "https://fuckingfast.co/xsq3opuuq5td#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part49.rar",
    "https://fuckingfast.co/bn8lhgt9pqnl#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part50.rar",
    "https://fuckingfast.co/0qc4y3ymzrwb#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part51.rar",
    "https://fuckingfast.co/6boqqj6ackly#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part52.rar",
    "https://fuckingfast.co/j3782x9xqe3b#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part53.rar",
    "https://fuckingfast.co/i6gv5ntzujqu#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part54.rar",
    "https://fuckingfast.co/u970y1kcalym#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part55.rar",
    "https://fuckingfast.co/udbdhel8czul#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part56.rar",
    "https://fuckingfast.co/19pblqmrrbea#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part57.rar",
    "https://fuckingfast.co/exhkro0z8oos#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part58.rar",
    "https://fuckingfast.co/mfio1ek74uyu#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part59.rar",
    "https://fuckingfast.co/mkpjmhsike17#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part60.rar",
    "https://fuckingfast.co/pkzslqg9vvv2#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part61.rar",
    "https://fuckingfast.co/7a8z0uvshwf3#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part62.rar",
    "https://fuckingfast.co/jc1cc3j6oot9#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part63.rar",
    "https://fuckingfast.co/3ij7qdn05d3e#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part64.rar",
    "https://fuckingfast.co/3nhjhsoaqe5k#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part65.rar",
    "https://fuckingfast.co/cou3cs96t2aa#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part66.rar",
    "https://fuckingfast.co/f747qglwsnil#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part67.rar",
    "https://fuckingfast.co/91s82zzyilzy#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part68.rar",
    "https://fuckingfast.co/pypk244w2pwb#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part69.rar",
    "https://fuckingfast.co/i3lal73yjgqp#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part70.rar",
    "https://fuckingfast.co/09yzizlork7g#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part71.rar",
    "https://fuckingfast.co/jen7rpzo45xi#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part72.rar",
    "https://fuckingfast.co/4labglskad7i#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part73.rar",
    "https://fuckingfast.co/5jvl26ybhqhz#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part74.rar",
    "https://fuckingfast.co/wttju0edsv1n#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part75.rar",
    "https://fuckingfast.co/8ah26hrshs91#Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part76.rar",
]

OUTPUT_DIR = "downloads"
PROFILE_DIR = "pw_profile"
os.makedirs(OUTPUT_DIR, exist_ok=True)


def wait_for_verification_to_clear(page, max_wait=60):
    deadline = time.time() + max_wait
    announced = False
    while time.time() < deadline:
        try:
            body_text = (page.inner_text("body") or "").lower()
        except Exception:
            body_text = ""

        if "performing security verification" in body_text or "verify you are human" in body_text:
            if not announced:
                print("    Security verification detected—complete it in the browser window...")
                announced = True
            time.sleep(1.5)
        else:
            return True
    return False


def find_download_button(page):
    selectors = [
        "button:has-text('Download')",
        "a:has-text('Download')",
        "input[type='submit'][value*='Download' i]",
        "[class*='download' i] button, [class*='download' i] a",
        "button, a",
    ]
    for sel in selectors:
        loc = page.locator(sel)
        count = loc.count()
        for i in range(min(count, 15)):
            item = loc.nth(i)
            try:
                if item.is_visible():
                    txt = (item.inner_text() or "").strip()
                    if any(k in txt.lower() for k in ["download", "get file", "start", "free", ".rar"]):
                        return item, txt
            except Exception:
                continue
    return None, None


def download_all():
    failed = []

    with sync_playwright() as p:
        context = p.chromium.launch_persistent_context(
            user_data_dir=PROFILE_DIR,
            headless=False,
            accept_downloads=True,
            args=["--disable-blink-features=AutomationControlled"],
        )
        main_page = context.pages[0] if context.pages else context.new_page()

        def close_popups(new_page):
            if new_page != main_page:
                try:
                    new_page.close()
                except Exception:
                    pass

        context.on("page", close_popups)

        for idx, url in enumerate(URLS, start=1):
            filename = url.split("#", 1)[1]
            filepath = os.path.join(OUTPUT_DIR, filename)

            if os.path.exists(filepath) and os.path.getsize(filepath) > 100_000:
                print(f"[{idx}/{len(URLS)}] Skipping {filename} (already downloaded)")
                continue

            print(f"[{idx}/{len(URLS)}] Opening {filename}...")
            success = False

            for attempt in range(1, 4):
                try:
                    if main_page.is_closed():
                        main_page = context.new_page()

                    main_page.goto(url, wait_until="domcontentloaded", timeout=30_000)
                    time.sleep(2)

                    if not wait_for_verification_to_clear(main_page, max_wait=60):
                        raise RuntimeError("Security verification did not clear in time")

                    btn, btn_text = find_download_button(main_page)
                    if not btn:
                        print(f"    Page title: {main_page.title()} | URL: {main_page.url}")
                        raise RuntimeError("No visible download button found")

                    print(f"    Clicking element with text: '{btn_text}'")
                    try:
                        with main_page.expect_download(timeout=8_000) as download_info:
                            btn.click()
                    except Exception:
                        with main_page.expect_download(timeout=60_000) as download_info:
                            btn.click()

                    download = download_info.value
                    download.save_as(filepath)
                    size = os.path.getsize(filepath)
                    print(f"    Saved {filename} ({size:,} bytes)")
                    success = True
                    break
                except Exception as exc:
                    print(f"    Attempt {attempt} failed: {exc}")
                    time.sleep(2)

            if not success:
                failed.append((idx, filename, url))

            time.sleep(1)

        context.close()

    print("\nFinished.")
    if failed:
        print(f"{len(failed)} failed:")
        for idx, filename, url in failed:
            print(f"  Part {idx:02d}: {filename} -> {url}")


if __name__ == "__main__":
    download_all()