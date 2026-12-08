import requests
from pathlib import Path
import config

BASE_URL = "https://www.tanitjobs.com"

def apply_to_job(
    job_id,
    session_id,
    cv_path,
    resume_id,
    name,
    email,
    phone,
    apply_message
):

    cv_path = Path(cv_path)

    #  Create an authenticated session
    session = requests.Session()

    session.headers.update({
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/157.0.0.0 Safari/537.36"
        ),
        "X-Requested-With": "XMLHttpRequest",
    })

    session.cookies.update({
        "PHPSESSID": session_id
    })

    # Load application form
    response = session.get(
        f"{BASE_URL}/apply-now/",
        params={
            "listing_id": job_id,
            "ajaxRelocate": "1"
        }
    )

    print("Form status:", response.status_code)

    if response.status_code != 200:
        print("Could not load application form.")
        return False

    # Prepare application data
    data = [
        ("is_data_submitted", "1"),
        ("listing_id", str(job_id)),
        ("id_resume", str(resume_id)),
        ("name", name),
        ("email", email),
        ("phone", phone),
        ("keep_profile_phone", "0"),
        ("keep_profile_phone", "1"),
        ("id_resume", "0"),
        ("comments", apply_message),
    ]

    # Check CV path
    if not cv_path.exists():
        print("CV file not found:", cv_path)
        return False

    # Submit application
    with open(cv_path, "rb") as resume:

        files = {
            "file_tmp": (
                cv_path.name,
                resume,
                "application/pdf"
            )
        }

        response = session.post(
            f"{BASE_URL}/apply-now/",
            data=data,
            files=files
        )

    # Check application response
    print("Submission status:", response.status_code)

    if "Votre demande a été envoyée" in response.text:
        print(f"Successfully applied to job {job_id}!")
        return True

    if "Vous avez déjà postulé à ce poste" in response.text:
        print(f"you have already applied to job {job_id}")

    return False

if __name__ == "__main__":
    pass
