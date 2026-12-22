import json
from pathlib import Path

from gmail_reader import search_emails, get_message, get_header
from attachment_downloader import get_cv_attachments, save_attachment
from cv_text_extractor import extract_cv_text
from job_matcher import calculate_similarity_score, evaluate_candidate

JOB_DESCRIPTION_FILE = Path(__file__).resolve().parent / "job_test.txt"
PROCESSED_FILE = Path(__file__).resolve().parent / "processed_emails.json"


def main():
    if not JOB_DESCRIPTION_FILE.exists():
        raise FileNotFoundError("job_test.txt was not found in the project folder.")

    job_description = JOB_DESCRIPTION_FILE.read_text(encoding="utf-8")
    processed_ids = set(json.loads(PROCESSED_FILE.read_text(encoding="utf-8"))) if PROCESSED_FILE.exists() else set()

    print("Searching Gmail for emails with CV attachments...")
    messages = search_emails(query="in:anywhere (filename:pdf OR filename:docx)", max_results=5)

    if not messages:
        print("No emails with attachments found.")
        return

    for msg in messages:
        msg_id = msg["id"]
        if msg_id in processed_ids:
         continue

        full_message = get_message(msg_id)
        payload = full_message.get("payload", {})
        headers = payload.get("headers", [])
        subject = get_header(headers, "Subject")
        sender = get_header(headers, "From")
        attachments = get_cv_attachments(full_message)
        if not attachments:
            continue

        print(f"\n{'='*50}")
        print(f"From: {sender}")
        print(f"Subject: {subject}")

        for attachment in attachments:
            saved_path = save_attachment(msg_id, attachment)
            cv_text = extract_cv_text(str(saved_path))

            if not cv_text.strip():
                print(f"Warning: Could not extract text from {saved_path.name}")
                continue

            score = calculate_similarity_score(cv_text, job_description)
            evaluation = evaluate_candidate(cv_text, job_description)

            print(f"\n--- Candidate CV: {saved_path.name} ---")
            print(f"Match Score: {score}%")
            print(f"AI Evaluation:\n{json.dumps(evaluation, indent=2)}")
        processed_ids.add(msg_id)
        PROCESSED_FILE.write_text(json.dumps(list(processed_ids), indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
