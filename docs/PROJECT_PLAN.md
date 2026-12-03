# CompanyHub
## Employee & Computer Management

**Opis:** Jednostavna web aplikacija za evidenciju zaposlenih, računara i zaduživanja računara u kompaniji.

**Tehnologije:** Python, Flask, MySQL, SQLAlchemy, HTML, CSS, JavaScript, phpMyAdmin.

## 1. Cilj aplikacije

Aplikacija omogućava kompaniji da:
- vodi evidenciju zaposlenih;
- organizuje zaposlene po odeljenjima;
- vodi evidenciju računara;
- evidentira koji zaposleni koristi koji računar;
- prati da li je računar slobodan ili zadužen.

U prvoj verziji aplikacija je namenjena administratoru. Ne pravimo prijavljivanje, različite korisničke uloge ni napredne module.

## 2. Glavne stranice

### Dashboard
Prikazuje ukupan broj zaposlenih, ukupan broj računara, broj slobodnih i broj zaduženih računara.

### Employees
Prikaz, dodavanje, izmena i brisanje zaposlenih, uz prikaz njihovog odeljenja.

### Computers
Prikaz, dodavanje, izmena i brisanje računara, uz prikaz njihovog statusa.

### Assignments
Dodeljivanje računara zaposlenom, evidentiranje datuma zaduživanja i vraćanja, kao i pregled istorije zaduživanja.

## 3. Baza podataka

Koristićemo četiri tabele:

### departments
- id — primarni ključ
- department_name — naziv odeljenja

### employees
- id — primarni ključ
- first_name — ime
- last_name — prezime
- email — email adresa
- job_title — radna pozicija
- department_id — strani ključ ka departments.id

### computers
- id — primarni ključ
- brand — proizvođač
- model — model računara
- serial_number — serijski broj
- purchase_date — datum nabavke
- status — Available ili Assigned

### assignments
- id — primarni ključ
- employee_id — strani ključ ka employees.id
- computer_id — strani ključ ka computers.id
- assigned_date — datum zaduživanja
- returned_date — datum vraćanja; NULL dok je računar zadužen

Jedan zaposleni i jedan računar mogu imati više zapisa o zaduživanju kroz vreme, ali računar može imati samo jedno aktivno zaduženje u istom trenutku.

## 4. Organizacija projekta

```text
CompanyHub/
│
├── app/
│   ├── __init__.py
│   ├── models.py
│   ├── routes.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── dashboard.html
│   │   ├── employees.html
│   │   ├── computers.html
│   │   └── assignments.html
│   └── static/
│       ├── css/
│       │   └── style.css
│       └── js/
│           └── main.js
│
├── database/
│   └── schema.sql
├── docs/
│   ├── PROJECT_PLAN.md
│   └── DATABASE_DESIGN.md
├── .env.example
├── .gitignore
├── requirements.txt
├── run.py
└── README.md
```

Fajlove ćemo praviti postepeno, kada nam budu potrebni.

## 5. Plan razvoja

### Faza 1 — Priprema
- [ ] Kreirati glavni folder projekta.
- [ ] Otvoriti projekat u VS Code-u.
- [ ] Proveriti Python instalaciju.
- [ ] Proveriti XAMPP/MySQL i phpMyAdmin.
- [ ] Napraviti osnovne projektne dokumente.

### Faza 2 — Baza podataka
- [ ] Osmisliti kolone i tipove podataka.
- [ ] Definisati PRIMARY KEY i FOREIGN KEY.
- [ ] Razumeti veze između četiri tabele.
- [ ] Napraviti bazu i tabele u MySQL-u.
- [ ] Uneti testne podatke.
- [ ] Vežbati SELECT, INSERT, UPDATE i DELETE.
- [ ] Vežbati JOIN, GROUP BY i COUNT.

### Faza 3 — Python backend
- [ ] Napraviti virtuelno okruženje.
- [ ] Instalirati Flask i potrebne biblioteke.
- [ ] Povezati Flask sa MySQL bazom.
- [ ] Napraviti modele.
- [ ] Napraviti rute za zaposlene.
- [ ] Napraviti rute za računare.
- [ ] Napraviti rute za zaduživanje i vraćanje.

### Faza 4 — Frontend
- [ ] Napraviti osnovni izgled aplikacije.
- [ ] Napraviti Dashboard.
- [ ] Napraviti Employees stranicu.
- [ ] Napraviti Computers stranicu.
- [ ] Napraviti Assignments stranicu.
- [ ] Povezati forme sa backend-om.

### Faza 5 — Testiranje i GitHub
- [ ] Testirati dodavanje, izmenu i brisanje podataka.
- [ ] Testirati zaduživanje i vraćanje računara.
- [ ] Proveriti da računar ne može biti aktivno dodeljen dvema osobama.
- [ ] Napisati README.
- [ ] Postaviti projekat na GitHub.

## 6. Pravila rada

1. Radimo korak po korak.
2. Pre svakog većeg zadatka objašnjavamo šta radimo i zašto.
3. Kod pišemo jednostavno i razumljivo.
4. Ne preskačemo SQL osnove.
5. Svaku funkcionalnost testiramo pre prelaska na sledeću.
6. Ne dodajemo nove funkcionalnosti dok osnovne ne rade.
7. Ažuriramo ovaj plan kada završimo neku fazu.

## 7. Trenutni status

- [x] Tema projekta odabrana.
- [x] Osnovne funkcionalnosti definisane.
- [x] Tehnologije odabrane.
- [x] Početni model baze predložen.
- [ ] Projekat kreiran lokalno.
- [ ] MySQL baza kreirana.
- [ ] Backend započet.
- [ ] Frontend započet.
- [ ] Testiranje završeno.
- [ ] Projekat postavljen na GitHub.
