import asyncio
from playwright.async_api import async_playwright

SEEDS = range(64, 74)

async def get_sum(page, seed):
    url = f"https://sanand0.github.io/tdsdata/js_table/?seed={seed}"
    await page.goto(url, wait_until="networkidle")
    await page.wait_for_selector("table")

    total = await page.evaluate("""
    () => {
        let total = 0;
        document.querySelectorAll("td, th").forEach(el => {
            const t = el.innerText.trim();
            if (/^-?\\d+(\\.\\d+)?$/.test(t)) {
                total += parseFloat(t);
            }
        });
        return total;
    }
    """)
    return total

async def main():
    grand_total = 0
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()

        for seed in SEEDS:
            s = await get_sum(page, seed)
            print(f"Seed {seed} sum = {s}")
            grand_total += s

        await browser.close()

    print(f"TOTAL = {grand_total}")

asyncio.run(main())
