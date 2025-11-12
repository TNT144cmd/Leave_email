import json
import csv

EMAILS_FILE = 'emails.csv'
LEAVE_REQUESTS_FILE = "leave_requests.json"

leave_requests = []

# Function to lowercase text and find "leave"
def lowercase_row(subject, body):
    subject = subject.lower()
    body = body.lower()
    return "leave" in subject or "leave" in body


with open(EMAILS_FILE, mode="r") as f:
    reader = csv.DictReader(f)
    
    for row in reader:
        subject = row['subject']
        body = row['body']

        leave_check = lowercase_row(subject,body)

        if leave_check:
            leave_requests.append(
                {
                    "id": int(row['id']),
                    "sender": row['sender'],
                    "type": "leave_request",
                }
            )

with open(LEAVE_REQUESTS_FILE, 'w') as outfile:
    json.dump(leave_requests, outfile, indent=2)

print(f"Total leave requests: {len(leave_requests)}")


 