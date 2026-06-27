# Cold Email Automation System

A Python-based cold email automation system that generates personalized business emails and sends them through an SMTP server. The project is designed with a modular architecture, making it easy to maintain, extend, and customize for different outreach campaigns.

---

# Features

* Read business data from a CSV file
* Assign industry-specific problem statements automatically
* Generate a processed CSV ready for email campaigns
* Personalize HTML email templates using Jinja2
* Support multiple email templates
* Alternate templates for A/B testing
* Send emails securely using SMTP
* Responsive HTML emails for desktop and mobile clients
* Easily extendable architecture

---

# Project Structure

```text
cold-email/
│
├── data/
│   └── test.csv                 # Original business data
│
├── output/
│   └── test_business.csv        # Processed CSV with problem statements
│
├── templates/
│   ├── template1.html
│   └── template2.html
│
├── logo/
│   └── sgs logo.png
│
├── CsvProcessor.py              # Prepares the business data
├── EmailSender.py               # Creates and sends emails
├── main.py                      # Runs the complete workflow
│
├── .env                         # SMTP credentials
├── requirements.txt
└── README.md
```

---

# Workflow

```
Business CSV
      │
      ▼
CsvProcessor.py
      │
      ├── Reads business data
      ├── Detects business industry
      ├── Assigns industry-specific problem
      ├── Creates processed CSV
      │
      ▼
output/test_business.csv
      │
      ▼
EmailSender.py
      │
      ├── Loads processed CSV
      ├── Selects Template 1 or Template 2
      ├── Renders HTML using Jinja2
      ├── Replaces placeholders
      ├── Builds EmailMessage
      └── Sends email via SMTP
```

---

# Module Responsibilities

## CsvProcessor.py

This module prepares the business data before any emails are sent.

### Responsibilities

* Read the original business CSV.
* Validate required fields.
* Detect the business industry.
* Assign a predefined problem statement based on the industry.
* Create a new processed CSV containing all required information.
* Keep the original CSV unchanged.

### Output

```
output/test_business.csv
```

The processed CSV contains all fields required for email generation.

---

## EmailSender.py

This module is responsible for generating and sending personalized emails.

### Responsibilities

* Load the processed CSV.
* Read each business record.
* Select an email template.
* Render the template using Jinja2.
* Replace placeholders with business data.
* Create an HTML email using `EmailMessage`.
* Send the email through the configured SMTP server.

### Dynamic Placeholders

The templates support the following variables:

```jinja
{{ business_name }}
{{ city }}
{{ Industry }}
{{ problem }}
```

These values are automatically populated from the processed CSV.

---

## main.py

Acts as the project's entry point.

Execution order:

```text
Run main.py

↓

CsvProcessor.py

↓

Generate processed CSV

↓

EmailSender.py

↓

Generate HTML

↓

Send Email
```

---

# Technologies Used

* Python 3
* Pandas
* Jinja2
* SMTP (`smtplib`)
* EmailMessage
* dotenv

---

# Installation

```bash
git clone <repository-url>

cd cold-email

pip install -r requirements.txt
```

---

# Configuration

Create a `.env` file:

```env
EMAIL=your_email@gmail.com
PASSWORD=your_app_password
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
```

---

# Running the Project

```bash
python main.py
```

The system will:

1. Read the original CSV.
2. Generate the processed business CSV.
3. Personalize each email.
4. Select an HTML template.
5. Send the email via SMTP.

---

# Future Improvements

* AI-generated personalized opening lines
* Multiple SMTP account rotation
* Campaign analytics
* Email open tracking
* Click tracking
* Scheduled email campaigns
* Retry mechanism for failed emails
* Logging and reporting
* CRM integration
* Web dashboard
* Automatic follow-up sequences
* Template management interface

---

# License

This project is intended for educational purposes and legitimate business outreach. Users are responsible for complying with applicable laws, email provider policies, and anti-spam regulations when sending emails.
