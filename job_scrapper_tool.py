import requests
import pandas as pd
from bs4 import BeautifulSoup

url = 'https://realpython.github.io/fake-jobs/'

response = requests.get(url)


try:
    response = requests.get(url, timeout=5)
    if response.status_code == 200:
        html = response.text
    else:
        print(f"There was an error fetching page: {response.status_code}")

    soup = BeautifulSoup(html, "html.parser")

    job_list = []
    
    jobs = soup.find_all("div", class_="card-content")

    search_string = input("Enter keyword: ").strip().lower()

    if not jobs:
        print("No jobs found.")

    match_count = 0

    for job in jobs:
        title = job.find('h2', class_='title')
        if not title:
            continue
        title = title.text.strip()

        if search_string in title.lower():
            company = job.find('h3', class_='company')
            company = company.text.strip() if company else "N/A"

            job_list.append({
                'title' : title,
                'company' : company
            })
            match_count +=1
        
    if match_count > 0:
        df = pd.DataFrame(job_list)
        df.to_csv("jobs.csv", index=False)
        print(f"{match_count} matches found. Saved to jobs.csv")
    else:
        print(f"No matches found for '{search_string}'")

except requests.ConnectionError:
    print(f"Error: No internet access or server unreachable")
except requests.Timeout:
    print("Error: The request timed out.")
except requests.RequestException as e:
    print(f"An unexpected error occured: {e}")