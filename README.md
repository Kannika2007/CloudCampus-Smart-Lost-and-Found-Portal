# CloudCampus – Smart Campus Lost & Found Portal

A Flask-based web application that helps college students report lost and found items and view reported items in one place.

## Features
- Report lost items
- Report found items
- View all campus item reports
- Simple and user-friendly interface

## Technology Stack
- Python
- Flask
- SQLite
- HTML, CSS
- AWS EC2
- Amazon S3
- AWS IAM
- Nginx
- Gunicorn

## AWS Deployment
- Hosted on an Amazon EC2 instance.
- Nginx acts as a reverse proxy for the Flask application.
- Gunicorn runs the Flask application.
- Project files are backed up in a private Amazon S3 bucket.
- An IAM role provides EC2 with controlled S3 access.

## Live Application
http://54.252.253.42

## Run Locally

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

   pip install -r requirements.txt

4. Start the application:

   python app.py

5. Open http://127.0.0.1:5000 in your browser.

## Project Structure

- app.py
- requirements.txt
- templates/
- static/css/

## Author
Kannika M
## Week 2 Git Practice
Practicing Git branches, commits, pull requests, collaboration, and conflict resolution.
