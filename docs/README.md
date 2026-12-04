# Watch te application demonstration: https://youtu.be/0smzGIMT6Gk
# CompanyHub – Employee & Computer Management System

CompanyHub is a web-based employee and computer management system developed using Python, Flask, and MySQL.

The application provides a centralized platform for managing company employees, computer equipment, and device assignments.

## Features

- **Dashboard** – Overview of employees, computers, available devices, and assigned devices.
- **Employee Management** – Add, edit, delete, and search employees.
- **Computer Management** – Register, edit, delete, and search computer equipment.
- **Assignment Management** – Assign computers to employees and track assignment history.
- **Computer Returns** – Record returned devices and automatically update their availability.
- **Department Management** – Organize employees by departments.
- **Database Integration** – Store and retrieve application data using MySQL.

## Technologies Used

- Python
- Flask
- MySQL
- SQLAlchemy
- PyMySQL
- HTML5
- CSS3
- JavaScript
- Chart.js

## Project Structure

```text
CompanyHub/
│
├── app.py
├── database.py
├── templates/
│   ├── dashboard.html
│   ├── employees.html
│   ├── add_employee.html
│   ├── edit_employee.html
│   ├── computers.html
│   ├── add_computer.html
│   ├── edit_computer.html
│   ├── assignments.html
│   └── add_assigment.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   ├── images/
│   └── script.js
│
└── README.md
```

## Database

The application uses a MySQL database managed through phpMyAdmin.

Main database tables:

- `employees`
- `departments`
- `computers`
- `assignments`

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/jankovnikola22-ctrl/CompanyHub.git
cd CompanyHub
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install Flask Flask-SQLAlchemy PyMySQL
```

### 5. Configure the database

Create a MySQL database named:

```sql
companyhub_db
```

Import or create the required database tables before running the application.

Configure the database connection in `app.py` to match your local MySQL settings.

### 6. Run the application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/dashboard
```

## Project Status

The project is under active development. New features and improvements will be added over time.

## Author

**Nikola Jankov**

GitHub: [jankovnikola22-ctrl](https://github.com/jankovnikola22-ctrl)
Watch te application demonstration: https://youtu.be/0smzGIMT6Gk



# README on Serbian language
# CompanyHub - Sistem za upravljanje zaposlenima i racunarima
CompanyHyb je veb aplikacija namenjena za upravljanje zaposlenima, raacunarskom opremom i zaduzenja unutar kompanije.
Aplikacija je razvijena koriscenjem Python-a, Flask-a i MySQL baze podataka. Omogucava centralizovano cuvanje(Svi podaci se cuvaju na jednom mestu), pregled i upravljanje podacima o zaposlenima i racunarskoj opremi.
## Funkcionalnosti
- Kontrolna tabla (Dashboard) - Pregled ukupnog broja zaposlenih, racunara, dostupnih i zaduzenih uredjaja
- Upravljanje zaposlenima - Dodavanje, izmena, brisanje i pretraga zaposlenih
- Upravljanje racunarima - Evidentiranje, izmena, brisanje i pretraga racunarske opreme.
- Upravljanje zaduzenjima - Dodeljivanje racunara zaposlenima i pracenje istorije zaduzenja
- Razduzivanje racunara - Evidentiranje vracenih uredjaja i automatsko azuriranje njihovog statusa
- Organizacija po odeljenjima - Povezivanje zaposlenih sa odgovarajucim odeljenjima 
- Integracija sa bazom podataka - Cuvanje i pristup podacima putem MySQL baze.

## Koriscene tehnologije
- Python
- Flask
- MySQL
- SQLAlchemy
- PyMySQL
- HTML5
- CSS3
- JavaScript
- Chart.js

## Struktura projekta

```text
CompanyHub/
│
├── app.py
├── database.py
├── templates/
│   ├── dashboard.html
│   ├── employees.html
│   ├── add_employee.html
│   ├── edit_employee.html
│   ├── computers.html
│   ├── add_computer.html
│   ├── edit_computer.html
│   ├── assignments.html
│   └── add_assigment.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   ├── images/
│   └── script.js
│
└── README.md
```

## Baza podataka
Aplikacija koristi MySQL bazu podataka kojom se moze upravljati putem phpMyAdmin alata.
Glavne tabele baze podataka su:
- `employes` - Podaci o zaposlenima
- `departments` - Podaci o organizaciji odeljenja
- `computers` - Evidencija racunarske opreme
- `assignments` - Evidencija zaduzenja i razduzenja opreme

## Instalacija i pokretanje
### 1. Preuzimanje projekta
```bash 
git clone https://github.com/jankovnikola22-ctrl/CompanyHub.git
cd CompanyHub
``` 
### 2. Kreiranje virtuelnog okruzenja
```bash
python -m venv venv
```

### 3. Aktiviranje virtuelnog okruzenja
Za Windows:
```brash
venv\Scripts\activate
```
### 4. Instalacija potrebnih biblioteka
```bash 
pip install Flask Flask-SQLAlchemy PyMySQL
```

### 5. Podesavanje baze podataka
Kreirati MySQL bazu podataka pod nazivom:
```sql
companyhub_db
```
Nakon toga potrebno je kreirati ili uvesti odgovarajuce tabele baze podataka.
Podesiti konekciju sa bazom podataka u fajlu `app.py` prema lokalnoj MySQL konfiguraciji

### 6. Pokretanje aplikacije
``` bash
python app.py
```
Nakon pokretanja, aplikaciji se pristupa putem browsera u adresi:
```text 
http://127.0.0.1:5000/dashboard
```
