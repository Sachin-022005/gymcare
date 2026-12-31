# GymCare – Gym Membership and Maintenance Tracker

GymCare is a lightweight, browser-based gym management prototype designed to help a gym trainer track membership renewals and reported equipment maintenance issues.

## Problem Statement

R.A. FITNESS maintains membership payment records in a physical notebook. Equipment maintenance complaints are generally communicated verbally to the trainer.

Searching manual records and tracking upcoming renewals can be time-consuming. GymCare provides a centralized dashboard to improve visibility into these operational activities.

## Target User

- Name: Farhan Khan
- Role: Gym Trainer
- Organization: R.A. FITNESS

## Features

### Membership Management

- CSV-based membership records
- Automatic calendar-month renewal calculation
- Active membership tracking
- Renewals due today
- Overdue renewal identification
- Membership fee summaries
- Member ID search
- Membership status filtering
- Invalid data detection

### Equipment Maintenance

- Equipment complaint records
- Faulty equipment identification
- Repair status display
- Maintenance summary

### Dashboard

- Responsive browser-based interface
- Automatic date calculation using Indian Standard Time
- Real-time CSV reading on dashboard refresh
- Data validation warnings
- No external dependencies

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python |
| Frontend | HTML, CSS, JavaScript |
| Web Server | Python HTTPServer |
| Data Storage | CSV |
| Testing | Python unittest |
| Version Control | Git and GitHub |

## Project Structure

```text
gymcare/
├── app.py
├── data.example.csv
├── equipment.csv
├── research.md
├── fieldwork.md
├── README.md
├── .gitignore
├── evidence/
├── ai-chats/
├── src/
│   ├── __init__.py
│   ├── fees.py
│   └── maintenance.py
└── tests/
    └── test_fees.py
```

The authorized anonymized membership dataset, data.csv, is included in version control.

## Installation and Execution

### Prerequisites

- Python 3.10 or later
- Git
- Web browser

No external Python packages are required.

### Prepare the Demo Dataset

For a fresh repository checkout, create a local dataset using the synthetic example file:

```bash
cp -n data.example.csv data.csv
```

Do not execute this command if an existing data.csv file contains records that need to be preserved.

### Start the Application

```bash
python3 app.py
```

Open the following URL in a web browser:

http://localhost:8000

To stop the application, press Ctrl+C in the terminal.

## Observed Application Output

The application was executed locally on 1 January 2027 using the actual membership dataset.

The dashboard successfully displayed membership renewal statuses, fee summaries and equipment maintenance information.

Search and membership status filters were also manually tested.

Publication permission has been obtained for the anonymized membership dataset.

## Automated Testing

Run the automated tests using:

```bash
python3 -m unittest discover -s tests -v
```

The test suite covers:

- Normal membership renewal
- Year transition
- Month-end renewal
- Leap-year handling
- Active membership status
- Due-today status
- Overdue membership status
- Invalid CSV row handling

## Data Privacy

Authorized anonymized membership records are included in the repository.

The public example dataset contains synthetic demonstration records and must not be treated as genuine fieldwork data.

## Known Limitations

- The dashboard is currently read-only.
- Membership and equipment records must be updated manually in CSV files.
- Membership cancellations and advance payments are not handled separately.
- An overdue renewal does not necessarily indicate unpaid debt.
- Equipment maintenance status depends on manually updated records.
- The application does not certify equipment safety.
- Authentication and multi-user access are not implemented.
- The application is intended for local use, not public production deployment.

## Future Improvements

- Membership registration form
- Payment history
- Automatic renewal reminders
- Equipment complaint submission
- Repair history
- Database integration
- Authentication and role-based access

## Demonstration Video

The application demonstration video will be linked here before final submission.

## AI Assistance

AI assistance was used for technical guidance, application development, debugging, testing and documentation drafting.

Field observations and interview information were supplied by the fieldworker. 

## Data Privacy

The data.csv file contains 20 actual membership payment records collected from the gym register.

Publication permission has been obtained for the anonymized dataset. Member names and contact details are excluded.

The data.example.csv file contains synthetic demonstration records and is provided separately for testing purposes.

## Conclusion

GymCare demonstrates how a lightweight Python application can help organize membership renewal information and reported equipment maintenance issues without requiring a complex software infrastructure.

## Verified Application Results

The following results were observed on 1 January 2027
using the actual membership dataset.

| Metric | Result |
|---|---:|
| Total membership records | 20 |
| Total recorded fees | INR 30,000 |
| Active memberships | 19 |
| Due today | 1 |
| Overdue renewals | 0 |
| Expected renewal amount today | INR 1,500 |
| Reported faulty equipment | 2 |
| Automated tests passed | 8/8 |

The prototype was demonstrated to the gym trainer,
who expressed interest and tried using the application.

## Project Demonstration

The demonstration video covers the GymCare dashboard,
membership renewal tracking, equipment maintenance,
project structure, and automated testing.

[Watch GymCare Demonstration](https://drive.google.com/file/d/1L0u3vHu_bLaccyl4xYEIHDuKVzg9Mfxc/view?usp=drive_link)
