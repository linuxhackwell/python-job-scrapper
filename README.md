# Job Scraper

A lightweight web scraper that extracts job listings from a fake job board and filters them by keyword. The tool fetches job data, parses HTML content, and exports filtered results to a CSV file.

## Features

- 🌐 Fetches job listings from a static webpage
- 🔍 Filters jobs by keyword in the job title
- 💾 Saves results to a CSV file (`jobs.csv`)
- 🛡️ Handles HTTP request errors gracefully
- 📊 Uses pandas for structured data output

## Prerequisites

Before running this project, ensure you have the following installed:

- Python 3.7 or higher
- pip (Python package installer)

## Installation

1. Clone the repository:
git clone https://github.com/yourusername/job-scraper.git
cd job-scraper

2. Install the required dependencies:
pip install requests pandas beautifulsoap4

##Usage
Run the script from the command line: 
python job_scrapper.py

##Code Overview
Functions
Function	                          Description
fetch_page(url)	                  Fetches HTML content from a URL with error handling
parse_jobs(html)	                  Extracts job titles and company names using BeautifulSoup
filter_jobs(job_list, keyword)	  Filters jobs by keyword in the title
save_to_csv(job_list)	          Saves the filtered job list to a CSV file
main()	                          Orchestrates the entire scraping process


##Data Source

This scraper uses a fake jobs website for demonstration purposes:
https://realpython.github.io/fake-jobs/

##Customization
Change the URL

Modify the URL variable at the top of the script:
python

URL = 'https://your-target-website.com/jobs'

##Change the CSV filename

Update the save_to_csv function call in main():
python

save_to_csv(filtered_jobs, "custom_filename.csv")

##Add more fields

Extend the parse_jobs function to extract additional information:
python

job_list.append({
    'title': title.text.strip(),
    'company': company.text.strip() if company else "N/A",
    'location': location.text.strip() if location else "N/A",  # Add this
    'date_posted': date.text.strip() if date else "N/A"        # Add this
})

##Error Handling

The script includes basic error handling for:

    Network timeouts

    HTTP errors (404, 500, etc.)

    Missing HTML elements

    Empty data sets

##Limitations

    Static content only: Works only with server-rendered HTML, not JavaScript-heavy sites

    No pagination: Only scrapes the first page

    Hard-coded selectors: CSS selectors are specific to the target website

    No rate limiting: Consider adding delays (time.sleep()) for production use

##Future Improvements

    Add support for pagination

    Implement command-line arguments using argparse

    Add logging instead of print statements

    Support multiple output formats (JSON, Excel)

    Add user-agent rotation to avoid blocking

    Implement web scraping best practices (respect robots.txt)

    Add unit tests

##Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

    Fork the repository

    Create your feature branch (git checkout -b feature/AmazingFeature)

    Commit your changes (git commit -m 'Add some AmazingFeature')

    Push to the branch (git push origin feature/AmazingFeature)

    Open a Pull Request

##License

This project is open source and available under the MIT License.
Disclaimer

This tool is for educational purposes only. Always check the target website's robots.txt and terms of service before scraping. Respect website owners' resources by implementing appropriate delays and not overloading their servers.
Author

[linuxhackwell] - [https://github.com/linuxhackwell]
