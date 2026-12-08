from pathlib import Path 

# TanitJobs session ID (PHPSESSID)
# To find it, log in to your TanitJobs account.
# Open Chrome DevTools (F12) -> Application -> Cookies -> https://www.tanitjobs.com.
# Find the cookie named PHPSESSID and copy its Value
SESSION_ID = ""

# category of the job listing you are interested in, exemple "/categories/705/informatique-jobs/"
CATEGORY_URL = ""

# number of pages the script will collect jobs ids from 
NUMBER_OF_PAGES = 3

# information used when applying for a job, your name, email and phone number
NAME = ""
EMAIL = ""
PHONE = ""

# application message 
APPLY_MESSAGE = ""

# CV file, located in the same folder as this file
CV_PATH = Path(__file__).parent / "resume file name.pdf"

# ID of the CV uploaded to the TanitJobs profile
# To find it, submit a job application manually on TanitJobs.
# Open Chrome DevTools (F12) -> Network -> POST apply-now/ -> Payload -> Form Data.
# Copy the FIRST id_resume value (not the second one, which is 0).
RESUME_ID = ""

