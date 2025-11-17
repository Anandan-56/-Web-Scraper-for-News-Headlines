Task 3 – Web Scraping Using Python**
Project Title:

News Headline Scraper using BeautifulSoup

Description:

This project is a Python script that scrapes the latest news headlines from a website.
The program sends an HTTP GET request to the webpage, parses the HTML using
**BeautifulSoup**, extracts all headings (`<h1>`, `<h2>`, `<h3>`), removes duplicates,
and saves the collected headlines into a text file named **`headlines.txt`**.

This task demonstrates basic web scraping, HTML parsing, and file handling in Python.

---

File Name:

`news_scraper.py`

---

Requirements

Install the required Python libraries before running the script:

```bash
pip install requests
pip install beautifulsoup4
```

---

How to Run

1. Save the file as news_scraper.py
2. Open a terminal in the folder where the file is located
3. Run the script using:

```bash
python news_scraper.py
```

4. After running, you will see:

```
Saved XX headlines to headlines.txt
```

5. Open **headlines.txt** to view all the extracted headlines.

---

Output:

The script generates:
 ```
headlines.txt
```
  A text file containing all scraped headlines listed one per line.

Example:

```
1. Breaking News Headline Here
2. Another Important Headline
3. ...
```

---

## **Key Concepts Used**

* Web Scraping
* HTTP GET Requests
* BeautifulSoup HTML Parsing
* String Cleaning
* File Handling in Python
* Exception Handling

---


