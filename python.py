import re
from email.utils import parsedate_to_datetime

# Read mailbox.txt
with open("mailbox.txt", "r", encoding="utf-8", errors="replace") as f:
    text = f.read()

# Split emails
emails = re.split(r"(?m)^From .*$", text)
emails = [e.strip() for e in emails if e.strip()]

results = []


def get_field(email, field):
    match = re.search(
        rf"(?m)^{re.escape(field)}:\s*(.*)$",
        email
    )
    return match.group(1).strip() if match else ""


def save_unique(title, values):
    values = sorted(set(v for v in values if v))
    results.append(f"\n{title}")
    results.extend(values)


# 1. Sender account names
senders = []
for email in emails:
    address = get_field(email, "From")
    match = re.search(r"([\w.+-]+)@", address)
    if match:
        senders.append(match.group(1))

save_unique("1. Sender account names:", senders)


# 2. Unique revisions
revisions = re.findall(r"[?&]rev=(\d+)", text)
save_unique("2. Revisions:", revisions)


# 3. Number of emails and lines in each email
results.append("\n3. Number of emails and lines:")
results.append(f"Total emails: {len(emails)}")

for i, email in enumerate(emails, 1):
    results.append(f"Email {i}: {len(email.splitlines())} lines")


# 4. Sender domains
sender_domains = []
for email in emails:
    address = get_field(email, "From")
    match = re.search(r"@([\w.-]+)", address)
    if match:
        sender_domains.append(match.group(1))

save_unique("4. Sender domains:", sender_domains)


# 5. DSPAM confidence scores
confidence = []
for email in emails:
    value = get_field(email, "X-DSPAM-Confidence")
    if value:
        confidence.append(value)

save_unique("5. Confidence scores:", confidence)


# 6. Number of log message lines
results.append("\n6. Log message lines:")

for i, email in enumerate(emails, 1):
    match = re.search(
        r"(?ms)^Log:\s*\n(.*?)(?=^This automatic notification)",
        email
    )

    if match:
        log_lines = [
            line for line in match.group(1).splitlines()
            if line.strip() and not re.fullmatch(r"-+", line.strip())
        ]
        count = len(log_lines)
    else:
        count = 0

    results.append(f"Email {i}: {count} lines")


# 7. Unique sent dates
dates = []

for email in emails:
    date = get_field(email, "Date")
    if date:
        try:
            dt = parsedate_to_datetime(date)
            dates.append(f"{dt.strftime('%b')} {dt.day}, {dt.year}")
        except Exception:
            pass

save_unique("7. Sent dates:", dates)


# 8. ESMTP IDs
esmtp_ids = re.findall(r"ESMTP id\s+([A-Za-z0-9]+)", text)
save_unique("8. ESMTP IDs:", esmtp_ids)


# 9. Unique IP addresses
ip_addresses = re.findall(
    r"\b(?:\d{1,3}\.){3}\d{1,3}\b", text
)
save_unique("9. IP addresses:", ip_addresses)


# 10. Number of lines containing gradebook
results.append("\n10. Lines containing 'gradebook':")

for i, email in enumerate(emails, 1):
    count = sum(
        1 for line in email.splitlines()
        if "gradebook" in line.lower()
    )
    results.append(f"Email {i}: {count}")


# 11. Cyrus versions
cyrus = re.findall(r"Cyrus\s+(v[\d.]+)", text)
save_unique("11. Cyrus versions:", cyrus)


# 12. SMTP IDs
smtp_ids = re.findall(r"with SMTP id\s+(\S+)", text)
save_unique("12. SMTP IDs:", smtp_ids)


# 13. Message-IDs
message_ids = re.findall(
    r"Message-ID:\s*<([^@>]+)@[^>]+>", text,
    re.IGNORECASE
)
save_unique("13. Message-IDs:", message_ids)


# 14. Recipient domains
recipient_domains = []

for email in emails:
    address = get_field(email, "To")
    match = re.search(r"@([\w.-]+)", address)
    if match:
        recipient_domains.append(match.group(1))

save_unique("14. Recipient domains:", recipient_domains)


# 15. Number of lines containing java
results.append("\n15. Lines containing 'java':")

for i, email in enumerate(emails, 1):
    count = sum(
        1 for line in email.splitlines()
        if "java" in line.lower()
    )
    results.append(f"Email {i}: {count}")


# 16. Unique time values
times = []

for email in emails:
    date = get_field(email, "Date")
    if date:
        try:
            dt = parsedate_to_datetime(date)
            times.append(dt.strftime("%H:%M:%S"))
        except Exception:
            pass

save_unique("16. Time values:", times)


# 17. Recipient account names
recipients = []

for email in emails:
    address = get_field(email, "To")
    match = re.search(r"([\w.+-]+)@", address)
    if match:
        recipients.append(match.group(1))

save_unique("17. Recipient account names:", recipients)


# 18. Shortest line
all_lines = text.splitlines()

if all_lines:
    shortest = min(all_lines, key=len)
    results.append("\n18. Shortest line:")
    results.append(shortest)


# Save all results
with open("output.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(results))

print("All 18 tasks completed successfully!")
print("Results saved in output.txt")