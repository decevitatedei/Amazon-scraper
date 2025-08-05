This project is a Python-based web scraping tool designed to extract product listings from Amazon based on a keyword query (e.g., “jeans”). The script uses the Playwright library for automated browsing and interaction, and OpenPyXL to export structured data to an Excel spreadsheet.

The scraper visits multiple pages of Amazon search results and collects detailed product information, including:
	•	Product title
	•	Product link
	•	Image URL
	•	Star rating
	•	Number of reviews
	•	Amazon’s Choice badge status

Each product is added as a new row in an Excel file (amazon_products.xlsx). The scraper automatically navigates through pagination until there are no more pages to process.

 Technologies & Skills Used:
	•	Python (Async/Await)
	•	Playwright (Headless browser automation)
	•	Excel automation via OpenPyXL
	•	Data cleaning and condition handling
	•	Pagination control
	•	Web structure parsing (XPath / CSS selectors)

This tool demonstrates proficiency in asynchronous scraping, data structuring, and exporting large datasets in a clean, automated format — useful for market research, price tracking, and e-commerce intelligence.

