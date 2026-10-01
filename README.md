# Gym App

This project is a gym management backend. It is built with Django and Django REST Framework. The app helps a gym manage users, trainers, members, workout plans, diet plans, attendance, membership, and progress.

This is not a full frontend website. It is mainly an API that can be used by a mobile app or a web app later.

## What this project does

- User signup and login support
- Role-based access for Admin, Trainer, and Member
- Trainers can create and manage workout plans
- Trainers can add exercises under each workout plan
- Trainers can create diet plans for members
- Members can view their own records
- Admin can manage attendance
- Members can buy a membership
- Members can track their fitness progress

## Main features

### 1. User roles
The system has three main roles:

- Admin: manages everything
- Trainer: creates workout and diet plans
- Member: joins the gym, views plans, and tracks progress

### 2. Workout plans
A trainer can create workout plans with a title and goal. Each workout plan can contain several exercises.

### 3. Diet plans
A trainer can create diet plans for members. Each plan includes meal time, items, and calories.

### 4. Attendance
Attendance is recorded by date and status. It can be tracked for members.

### 5. Membership
Members can buy or view their membership plan.

### 6. Progress tracking
Members can add their weight on different dates to track progress.

## Technologies used

- Python
- Django
- Django REST Framework
- SQLite database
- Django Filters
- Token Authentication

## Project structure

- `GA/` : main Django project settings and URLs
- `app/` : models, views, serializers, permissions, and routes
- `db.sqlite3` : local database file

## Why this app is useful

This app is useful for a gym or fitness center that wants to:

- organize members
- assign trainers
- manage exercise routines
- manage meals and nutrition
- track attendance
- monitor progress

## Simple summary

This project is a gym management system backend. It helps the gym owner, trainers, and members manage fitness data in one place.

## Future improvements

- Add login/logout API with better auth flow
- Add email and phone verification
- Add dashboard for admin
- Add frontend with React or HTML/CSS
- Add reports and charts for progress

---

If you want, I can also make a more professional version of this README with installation steps and API endpoints.
