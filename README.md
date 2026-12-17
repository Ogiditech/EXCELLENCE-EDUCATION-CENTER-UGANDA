# Excellence Education Center Uganda

**A multi-page website for an education centre in Uganda**, covering programmes from nursery to executive education, with an online enquiry form.

> Portfolio project.

## Features

- **Home, About, Programmes, Admissions and Contact** pages
- **Programme pages** for each level:
  - Nursery & Kindergarten
  - Primary School
  - Secondary School (O & A Level)
  - Tertiary & Vocational Institutions
  - University Pathway Programs
  - Adult & Continuing Education
  - Executive & Career Institutes
- **Enquiry form** — submissions are saved to a SQLite database through a small JSON API
- Custom 404 page and responsive design

## Tech stack

Python · Flask · Jinja2 templates · SQLite · HTML · CSS · JavaScript

## Getting started

```bash
pip install -r requirements.txt
python app.py
```

Then open http://localhost:5000 in your browser.

## Project structure

```
app.py          Flask app — page routes and the enquiries API
templates/      HTML pages (Jinja2)
static/css/     Styles
static/js/      Site scripts and the contact form
```

## Author

Built by **Samuel Gideon Omurok** — [GitHub](https://github.com/Ogiditech) · [LinkedIn](https://www.linkedin.com/in/samuel-gideon-omurok-426749212)
