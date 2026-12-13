# Django Microblog

A small, secure-by-default microblog built with Django and Bootstrap 5. It was
created from scratch as a clean base to grow on, after an earlier learning
project was left unfinished.

## Features

- `Post` model with title, content, creation date and a `published` flag.
- Django admin configured to manage posts (list columns, filter, search).
- Class-based views: `PostListView` and `PostDetailView`.
- Bootstrap 5 via CDN (no build step, no Node.js).
- Environment-based configuration: `SECRET_KEY` and `DEBUG` are read from `.env`.

```.env.example
SECRET_KEY=replace-me-with-a-generated-key
DEBUG=True
```
- Root URL redirects to the blog listing.

## Tech stack

| Layer          | Choice                          |
| -------------- | ------------------------------- |
| Backend        | Django 6.x                      |
| Database       | SQLite (development)            |
| Frontend       | Bootstrap 5 (CDN)               |
| Secrets        | `python-dotenv` + `.env` file   |
| Python         | 3.12+                           |

## Project structure

```
├── blog/ # The blog app (models, views, urls, templates)
│ ├── templates/blog/ # base.html, post_list.html, post_detail.html
│ ├── admin.py
│ ├── models.py
│ ├── urls.py
│ └── views.py
├── mysite/ # Project configuration (settings, root urls)
├── manage.py
├── requirements.txt
├── .env.example
└── README.md
```


## Getting started


```bash
# 1. Clone the repository 
git clone https://github.com/<your-user>/<your-repo>.git
cd <your-repo>

# 2. Create and active a virtual environment
python -m venv venv

# macOS / Linux
source venv/bin/activate

# Windows
venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment variables
cp .env.example .env
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"

# 5. Apply migrations and create an admin user
python manage.py migrate
python manage.py createsuperuser

# 6. Run development server
python manage.py runserver
```

## Environment variables

|Variable	| Description	              | Example             |
| --------- | --------------------------- | ------------------- |
|SECRET_KEY	|Django secret key (required) |	django-insecure-... |
|DEBUG	    |Debug mode (True / False)	  | True                |
