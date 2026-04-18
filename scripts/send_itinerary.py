#!/usr/bin/env python3
"""Send a trip itinerary by email to the user and their companions.

Usage:
    python scripts/send_itinerary.py trips/destination-year.md

Credentials are read from .env in the vault root:
    SMTP_EMAIL         Your Outlook/Hotmail address
    SMTP_APP_PASSWORD  App password from account.microsoft.com/security
"""

import sys
import os
import re
import smtplib
from dotenv import load_dotenv
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from pathlib import Path

VAULT_ROOT = Path(__file__).parent.parent
SMTP_SERVER = "smtp-mail.outlook.com"
SMTP_PORT = 587

load_dotenv(VAULT_ROOT / ".env")


def get_field(profile_path: Path, field: str) -> str | None:
    """Extract a named field from a markdown profile file."""
    try:
        text = profile_path.read_text(encoding="utf-8")
        match = re.search(rf"^{field}:\s*(.+)$", text, re.MULTILINE | re.IGNORECASE)
        return match.group(1).strip() if match else None
    except FileNotFoundError:
        return None


def parse_trip(trip_path: Path) -> tuple[str, list[str], str]:
    """Return (title, companion_names, full_markdown) from a trip file."""
    text = trip_path.read_text(encoding="utf-8")

    title_match = re.search(r"^title:\s*(.+)$", text, re.MULTILINE)
    if title_match:
        title = title_match.group(1).strip()
    else:
        h1 = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
        title = h1.group(1).strip() if h1 else trip_path.stem

    profiles_match = re.search(r"^profiles:\s*\[(.+)\]$", text, re.MULTILINE)
    companions = []
    if profiles_match:
        names = [n.strip() for n in profiles_match.group(1).split(",")]
        companions = [n for n in names if n.lower() != "me"]

    return title, companions, text


def md_to_html(md: str) -> str:
    """Convert markdown to HTML, falling back to <pre> if markdown lib absent."""
    try:
        import markdown
        return markdown.markdown(md, extensions=["tables", "fenced_code"])
    except ImportError:
        escaped = md.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        return f"<pre style='font-family:monospace'>{escaped}</pre>"


def send(trip_file: str) -> None:
    smtp_email = os.environ.get("SMTP_EMAIL")
    smtp_password = os.environ.get("SMTP_APP_PASSWORD")

    if not smtp_email or not smtp_password:
        print("ERROR: Credentials not found. Copy .env.example to .env and fill in:")
        print("  SMTP_EMAIL         — your Outlook/Hotmail address")
        print("  SMTP_APP_PASSWORD  — app password from account.microsoft.com/security")
        sys.exit(1)

    trip_path = VAULT_ROOT / trip_file
    if not trip_path.exists():
        print(f"ERROR: Trip file not found: {trip_path}")
        sys.exit(1)

    title, companion_names, md_content = parse_trip(trip_path)

    # Build recipient list: always include self
    recipients = [smtp_email]
    missing_emails = []

    for name in companion_names:
        profile = VAULT_ROOT / "profiles" / "companions" / f"{name}.md"
        email = get_field(profile, "email")
        if email:
            recipients.append(email)
        else:
            missing_emails.append(name)

    if missing_emails:
        print(f"WARNING: No email found for: {', '.join(missing_emails)}")
        print("  Add 'email: address@example.com' to their profile file.")

    # Compose email
    msg = MIMEMultipart("alternative")
    msg["Subject"] = f"Trip Itinerary: {title}"
    msg["From"] = smtp_email
    msg["To"] = ", ".join(recipients)

    html_body = md_to_html(md_content)
    html = f"""<html><body>
<p>Hi,</p>
<p>Here is the itinerary for our upcoming trip. See below.</p>
<hr>
{html_body}
<hr>
<p><em>Sent by Travel Planner</em></p>
</body></html>"""

    msg.attach(MIMEText(md_content, "plain", "utf-8"))
    msg.attach(MIMEText(html, "html", "utf-8"))

    print(f"Sending '{title}' to: {', '.join(recipients)}")
    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.ehlo()
        server.starttls()
        server.login(smtp_email, smtp_password)
        server.sendmail(smtp_email, recipients, msg.as_string())

    print("Done — email sent.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python scripts/send_itinerary.py trips/<trip-file>.md")
        sys.exit(1)
    send(sys.argv[1])
