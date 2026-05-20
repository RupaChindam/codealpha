import re

# Open and read the text file
try:
    file = open("sample.txt", "r")

    content = file.read()

    file.close()

except FileNotFoundError:
    print("❌ sample.txt file not found!")
    exit()

# Regular expression pattern for emails
email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

# Find all email addresses
emails = re.findall(email_pattern, content)

# Check if emails found
if len(emails) == 0:
    print("⚠ No email addresses found.")

else:
    print("✅ Email addresses found:\n")

    # Display emails
    for email in emails:
        print(email)

    # Save emails to another file
    output_file = open("extracted_emails.txt", "w")

    output_file.write("Extracted Email Addresses\n")
    output_file.write("-" * 30 + "\n")

    for email in emails:
        output_file.write(email + "\n")

    output_file.close()

    print("\n✅ Emails saved to extracted_emails.txt")