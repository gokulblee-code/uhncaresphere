# UHN CareSphere

**UHN CareSphere** is a web-based hospital and patient management system built with Django. It introduces a **Universal Health Number (UHN)** — a unique, auto-generated ID assigned to every patient — that lets hospitals identify a patient and access their unified medical history across the network, including when a patient is transferred from one hospital to another.

The platform brings patients, doctors, hospitals, an administrator, and a government health authority together on a single system for appointments, prescriptions, payments, complaints, and inter-hospital patient transfers.

---

## Key Features

- **Universal Health Number (UHN)** — every patient is issued a unique 6-digit ID (`000001`, `000002`, …) automatically on registration.
- **Multi-role access** — separate dashboards and permissions for:
  - **Patients (Users)** — register, search hospitals, book appointments, pay consultation fees, view prescriptions, raise complaints.
  - **Doctors** — manage appointments, add/edit/delete prescriptions, view patient history.
  - **Hospitals** — register doctors, manage appointments, transfer patients to other hospitals.
  - **Admin** — approve/reject doctors, manage hospital and doctor listings, respond to complaints.
  - **Government** — view network-wide patient records and details.
- **Appointment booking** — patients book time-slotted appointments with doctors and pay online.
- **Prescription management** — doctors attach prescriptions to appointments; patients can view them.
- **Online payments** — consultation fee payment flow with cancellation support.
- **Complaints** — patients file complaints; admin replies to them.
- **Inter-hospital patient transfer** — hospitals transfer patients (with their UHN history) to another hospital, with cancellation support.

## Tech Stack

- **Backend:** Python, Django 5.2
- **Database:** SQLite (default; the bundled `db.sqlite3` is git-ignored)
- **Frontend:** HTML, CSS, JavaScript, Bootstrap (KaiAdmin admin template)

## Project Structure

```
uhn_caresphere/
├── manage.py
├── uhn_caresphere/        # Project settings, root URLconf, WSGI/ASGI
│   ├── settings.py
│   └── urls.py
└── GRSS/                  # Main application
    ├── models.py          # Login, User, Hospital, Doctor, Appointment,
    │                      # Payment, Complaint, PatientTransfer
    ├── views.py           # Role-based views and business logic
    ├── urls.py            # App routes
    └── static/            # Login / Admin / User / payment templates & assets
```

### Core Models

| Model | Purpose |
|-------|---------|
| `Login` | Credentials and role (`usertype`) for every account |
| `User` | Patient profile; auto-generates the `uhn_id` |
| `Hospital` | Registered hospital details |
| `Doctor` | Doctor profile, specialization, fee, linked hospital |
| `Appointment` | Booking between a patient and a doctor, with prescription & status |
| `Payment` | Consultation payment record for an appointment |
| `Complaint` | Patient complaint and admin reply |
| `PatientTransfer` | Transfer of a patient between two hospitals |

## Getting Started

### Prerequisites
- Python 3.10+
- pip

### Setup

```bash
# 1. Clone the repository
git clone https://github.com/gokulblee-code/uhncaresphere.git
cd uhncaresphere

# 2. (Recommended) create and activate a virtual environment
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Apply database migrations
python manage.py migrate

# 5. Create an admin account (optional, for /admin)
python manage.py createsuperuser

# 6. Run the development server
python manage.py runserver
```

Then open **http://127.0.0.1:8000/** in your browser.

> **Note:** `db.sqlite3` is intentionally excluded from version control. A fresh database is created when you run `migrate`.

## Author

**Gokul B**
[LinkedIn](https://www.linkedin.com/in/gokul-b-8aa694406)

## License

This project is licensed under the **[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)** license — see the [LICENSE](LICENSE) file for details.

You are free to use, share, and adapt this work (including commercially), **provided you give appropriate credit** to Gokul B and link back to this project.

> Suggested attribution: *"UHN CareSphere" by Gokul B ([LinkedIn](https://www.linkedin.com/in/gokul-b-8aa694406)), licensed under CC BY 4.0.*

Third-party assets bundled with this project (Bootstrap, KaiAdmin, Font Awesome, etc.) remain under their own respective licenses.

---

*This project was built for learning purposes. `DEBUG` is enabled and the secret key is a development key — configure these properly before any production deployment.*
