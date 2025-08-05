import asyncio
from playwright.async_api import async_playwright
from openpyxl import Workbook


async def scrape_amazon():
    url = "https://www.amazon.com/s?k=jeans"

    wb = Workbook()
    ws = wb.active
    ws.append(["Название", "Ссылка", "Изображение", "Рейтинг", "Отзывы", "Amazon's Choice"])

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        current_page = 1

        while True:
            print(f"Собираю страницу {current_page}...")
            await page.goto(f"{url}&page={current_page}", timeout=60000)
            await page.wait_for_selector("div.s-main-slot")

            items = await page.query_selector_all('div.s-main-slot > div[data-asin][data-component-type="s-search-result"]')

            if not items:
                print("Нет товаров на странице.")
                break

            for item in items:
                title_el = await item.query_selector('h2 span')
                link_el = await item.query_selector('a.a-link-normal.s-no-outline')
                image_el = await item.query_selector('img')
                rating_el = await item.query_selector('span.a-icon-alt')
                reviews_el = await item.query_selector('a[href*="customerReviews"] span.a-size-base')
                reviews = await reviews_el.inner_text() if reviews_el else '—'
                choice_el = await item.query_selector('span[aria-label*="Amazon\'s Choice"]')

                title = await title_el.inner_text() if title_el else '—'
                link = await link_el.get_attribute('href') if link_el else '—'
                if link != '—' and not link.startswith('http'):
                    link = "https://www.amazon.com" + link

                image = await image_el.get_attribute('src') if image_el else '—'
                rating = await rating_el.inner_text() if rating_el else '—'
                choice = "Да" if choice_el else "Нет"

                ws.append([title, link, image, rating, reviews, choice])

            # Проверка наличия следующей страницы
            next_button = await page.query_selector('a.s-pagination-next')
            is_disabled = await next_button.get_attribute('aria-disabled') if next_button else 'true'
            if is_disabled == 'true':
                break

            current_page += 1

        await browser.close()
        wb.save("amazon_products.xlsx")
        print("Сохранено в файл amazon_products.xlsx")


if __name__ == "__main__":
    asyncio.run(scrape_amazon())