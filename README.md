
# Student Management System

A three-tier Student Management Application deployed using Jenkins CI/CD on CentOS Stream 9.

## Architecture

1. Frontend: HTML, CSS and JavaScript.
2. Web Server: Nginx.
3. Backend: Python Flask with Gunicorn.
4. Database: MariaDB.
5. CI/CD: Jenkins Pipeline.
6. Source Control: GitHub.

## Application Flow

Browser → Nginx → Flask/Gunicorn → MariaDB

## Infrastructure

| Server | IP Address | Purpose |
|---|---|---|
| Jenkins VM | 192.168.226.108 | CI/CD automation |
| App Server | 192.168.226.109 | Application deployment |
| DNS Server | 192.168.226.200 | DNS resolution |

## Project Structure

```text
student-management-app/
├── frontend/
│   └── index.html
├── backend/
│   ├── app.py
│   └── requirements.txt
├── db/
│   └── init.sql
├── deploy/
│   ├── demoapp.service
│   └── nginx-demoapp.conf
├── Jenkinsfile
└── README.md
```

## Deployment Process

1. Developer pushes application code to GitHub.
2. Jenkins checks out the repository.
3. Jenkins validates required files.
4. Jenkins creates an application archive.
5. Jenkins transfers the archive to the App Server through SSH.
6. Jenkins installs Python dependencies.
7. systemd manages the Gunicorn backend.
8. Nginx serves the frontend and forwards API requests.
9. MariaDB stores student records.
10. Jenkins verifies the deployment.

## Application Features

- View student records.
- Add new students.
- Delete students.
- Check backend and database health.

## Application URL

http://192.168.226.109

## Backend Health Check

http://192.168.226.109/health

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /api/students | List students |
| POST | /api/students | Add student |
| DELETE | /api/students/{id} | Delete student |
| GET | /health | Backend health |

## Technology Stack

Linux, Git, GitHub, Jenkins, Python, Flask, Gunicorn, Nginx, MariaDB and systemd.
