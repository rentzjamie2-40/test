import re

def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def extract_domain(email):
    if '@' in email:
        return email.split('@')[1]
    return None

def validate_multiple_emails(email_list):
    results = {}
    for email in email_list:
        results[email] = {
            'valid': validate_email(email),
            'domain': extract_domain(email) if validate_email(email) else None
        }
    return results

if __name__ == "__main__":
    test_emails = [
        "user@example.com",
        "john.doe+tag@company.co.uk",
        "invalid.email",
        "@nodomain.com",
        "spaces in@email.com",
        "valid_email@test.org"
    ]

    print("Email validation results:")
    for email in test_emails:
        is_valid = validate_email(email)
        status = "✓ Valid" if is_valid else "✗ Invalid"
        domain = extract_domain(email) if is_valid else "N/A"
        print(f"{email:30} {status:10} Domain: {domain}")