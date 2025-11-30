# Book Scraper 📚

A Python web scraping project that extracts book information from [Books to Scrape](https://books.toscrape.com), a website designed for practicing web scraping.

## Features

- 🔍 Scrapes book titles, prices, ratings, and availability
- 📊 Exports data to CSV and JSON formats
- 📈 Provides statistics on scraped data
- ⏱️ Implements polite scraping with delays
- 🛡️ Includes error handling and timeout protection

## Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/book-scraper.git
cd book-scraper
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

Run the scraper with default settings (scrapes 3 pages):
```bash
python book_scraper.py
```

### Advanced Usage

Use the scraper in your own code:
```python
from book_scraper import BookScraper

# Create scraper instance
scraper = BookScraper()

# Scrape 5 pages
scraper.scrape_multiple_pages(num_pages=5)

# Save results
scraper.save_to_csv('my_books.csv')
scraper.save_to_json('my_books.json')

# Get statistics
stats = scraper.get_statistics()
print(stats)
```

## Output Files

The scraper generates two files:

- **books.csv** - Comma-separated values format
- **books.json** - JSON format with full book details

## Project Structure
```
book-scraper/
│
├── book_scraper.py      # Main scraper script
├── requirements.txt     # Python dependencies
├── README.md           # This file
├── LICENSE             # MIT License
├── .gitignore          # Git ignore file
└── examples/           # Example outputs (optional)
    ├── books.csv
    └── books.json
```

## Example Output
```json
{
  "title": "A Light in the Attic",
  "price": "£51.77",
  "rating": "Three",
  "availability": "In stock",
  "image_url": "https://books.toscrape.com/media/cache/...",
  "scraped_at": "2024-11-30T10:30:00"
}
```

## Legal & Ethical Considerations

This scraper is designed to work with [books.toscrape.com](https://books.toscrape.com), a website specifically created for practicing web scraping. Always:

- ✅ Check a website's `robots.txt` and terms of service
- ✅ Implement delays between requests
- ✅ Respect rate limits
- ✅ Only scrape publicly available data
- ❌ Don't scrape personal information
- ❌ Don't overwhelm servers with requests

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Data source: [Books to Scrape](https://books.toscrape.com)
- Built with [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/)
- Requests library: [Requests](https://requests.readthedocs.io/)

## Future Improvements

- [ ] Add support for scraping individual book details
- [ ] Implement concurrent scraping for faster performance
- [ ] Add database storage option (SQLite/PostgreSQL)
- [ ] Create data visualization dashboard
- [ ] Add command-line arguments for customization
- [ ] Implement retry logic for failed requests