import requests
from bs4 import BeautifulSoup
import re
from apply import apply_to_job
import config
import time

# Configuration
start_time = time.time()

BASE_URL = "https://www.tanitjobs.com"
CATEGORY_URL = config.CATEGORY_URL
MAX_PAGES = config.NUMBER_OF_PAGES


# Create authenticated session
session = requests.Session()

session.headers.update({
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/157.0.0.0 Safari/537.36"
    )
})

session.cookies.update({
    "PHPSESSID": config.SESSION_ID
})

# Get job IDs

def get_job_ids(page_number):

    if page_number == 1:
        url = BASE_URL + CATEGORY_URL
    else:
        url = BASE_URL + CATEGORY_URL + "?page=" + str(page_number)

    response = session.get(url)

    print(f"Page {page_number} - Status: {response.status_code}")

    if response.status_code != 200:
        print("Failed to retrieve page.")
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    job_ids = []

    job_cards = soup.find_all("div", class_="sj-card-title")

    for card in job_cards:

        link = card.find("a", href=True)

        if not link:
            continue

        href = link["href"]

        match = re.search(r"/job/(\d+)/", href)

        if match:
            job_id = match.group(1)
            job_ids.append(job_id)

    return job_ids


# Collect job IDs

all_job_ids = []

for page in range(1, MAX_PAGES + 1):

    job_ids = get_job_ids(page)

    all_job_ids.extend(job_ids)

    time.sleep(0.5)


# Remove duplicates while preserving order
all_job_ids = list(dict.fromkeys(all_job_ids))

print("\nTotal unique jobs:", len(all_job_ids))



# Apply to jobs
successful_applications = 0
failed_applications = 0

for i, job_id in enumerate(all_job_ids, start=1):

    print(f"\nApplying to job {i}/{len(all_job_ids)}")
    print("Job ID:", job_id)

    result = apply_to_job(
        job_id=job_id,
        session_id=config.SESSION_ID,
        cv_path=config.CV_PATH,
        resume_id=config.RESUME_ID,
        name=config.NAME,
        email=config.EMAIL,
        phone=config.PHONE,
        apply_message=config.APPLY_MESSAGE
    )

    if result:
        successful_applications += 1
    else:
        failed_applications += 1



# Statistics
end_time = time.time()

elapsed_time = end_time - start_time

print("\n========== RESULTS ==========")

print("Total jobs found:", len(all_job_ids))
print("Successful applications:", successful_applications)
print("Jobs you already applied to:", failed_applications)

print(f"Script took {elapsed_time:.2f} seconds to run")

