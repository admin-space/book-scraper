"""
Book Scraper - Web Scraping Project
Scrapes book information from books.toscrape.com
"""

import requests
from bs4 import BeautifulSoup
import csv
import json
from datetime import datetime
import time


class BookScraper:
    """A web scraper for extracting book information."""
    
    def __init__(self, base_url="https://books.toscrape.com"):
        self.base_url = base_url
        self.books = []
        
    def scrape_page(self, page_num=1):
        """Scrape a single page of books."""
        url = f"{self.base_url}/catalogue/page-{page_num}.html"
        
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            book_containers = soup.find_all('article', class_='product_pod')
            
            page_books = []
            for book in book_containers:
                book_data = self._extract_book_data(book)
                page_books.append(book_data)
                
            return page_books
            
        except requests.RequestException as e:
            print(f"Error scraping page {page_num}: {e}")
            return []
    
    def _extract_book_data(self, book_element):
        """Extract data from a single book element."""
        # Extract title
        title = book_element.find('h3').find('a')['title']
        
        # Extract price
        price = book_element.find('p', class_='price_color').text.strip()
        
        # Extract rating
        rating_element = book_element.find('p', class_='star-rating')
        rating = rating_element['class'][1] if rating_element else 'No rating'
        
        # Extract availability
        availability = book_element.find('p', class_='instock availability')
        availability = availability.text.strip() if availability else 'Unknown'
        
        # Extract image URL
        img_element = book_element.find('img')
        image_url = img_element['src'] if img_element else ''
        if image_url:
            image_url = self.base_url + '/' + image_url.replace('../', '')
        
        return {
            'title': title,
            'price': price,
            'rating': rating,
            'availability': availability,
            'image_url': image_url,
            'scraped_at': datetime.now().isoformat()
        }
    
    def scrape_multiple_pages(self, num_pages=5):
        """Scrape multiple pages of books."""
        print(f"Starting to scrape {num_pages} pages...")
        
        for page in range(1, num_pages + 1):
            print(f"Scraping page {page}...")
            page_books = self.scrape_page(page)
            self.books.extend(page_books)
            
            # Be polite - add delay between requests
            time.sleep(1)
        
        print(f"Scraping complete! Total books: {len(self.books)}")
        return self.books
    
    def save_to_csv(self, filename='books.csv'):
        """Save scraped books to CSV file."""
        if not self.books:
            print("No books to save!")
            return
        
        keys = ['title', 'price', 'rating', 'availability', 'image_url', 'scraped_at']
        
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(self.books)
        
        print(f"Saved {len(self.books)} books to {filename}")
    
    def save_to_json(self, filename='books.json'):
        """Save scraped books to JSON file."""
        if not self.books:
            print("No books to save!")
            return
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.books, f, indent=2, ensure_ascii=False)
        
        print(f"Saved {len(self.books)} books to {filename}")
    
    def get_statistics(self):
        """Get statistics about scraped books."""
        if not self.books:
            return "No books scraped yet."
        
        rating_counts = {}
        for book in self.books:
            rating = book['rating']
            rating_counts[rating] = rating_counts.get(rating, 0) + 1
        
        return {
            'total_books': len(self.books),
            'rating_distribution': rating_counts
        }


def main():
    """Main function to run the scraper."""
    scraper = BookScraper()
    
    # Scrape 3 pages
    scraper.scrape_multiple_pages(num_pages=3)
    
    # Save results
    scraper.save_to_csv('books.csv')
    scraper.save_to_json('books.json')
    
    # Print statistics
    stats = scraper.get_statistics()
    print("\nStatistics:")
    print(f"Total books scraped: {stats['total_books']}")
    print("\nRating distribution:")
    for rating, count in stats['rating_distribution'].items():
        print(f"  {rating}: {count}")


if __name__ == "__main__":
    main()