# URL Shortener Web Application - Project Report

## 1. Introduction
This project is an Advanced URL Shortener Web Application built using Flask and SQLAlchemy. It allows users to create accounts, login, and manage their shortened links with a personalized history dashboard.

## 2. Approach
I followed a structured development process:
- **Planning**: Defined the database schema and application flow to meet all user requirements, including authentication constraints.
- **Environment Setup**: Configured a Flask environment with necessary extensions like `Flask-SQLAlchemy` for database management and `Flask-Login` for session handling.
- **Database Design**: Created a relational model where URLs are linked to users. The short codes are generated randomly and checked for uniqueness.
- **Logic Implementation**:
    - Implemented strict validation for usernames (5-9 characters).
    - Integrated URL validation to prevent dead links.
    - Built a redirection engine that maps short codes to long URLs.
- **Frontend Design**: Focused on a premium User Experience (UX) using a "Dark Mode" aesthetic with glassmorphism components and smooth CSS animations.

## 3. Technology Stack
- **Frontend**: HTML5, CSS3 (Custom), Bootstrap 5.
- **Backend**: Python (Flask).
- **ORM**: SQLAlchemy.
- **Database**: SQLite.
- **Validation**: `validators` library.

## 4. Challenges & Solutions
- **Dependency Management**: Encountered a missing library issue during startup, which was quickly resolved by auditing the requirements.
- **Aesthetics**: Ensured the application looks professional and is not just a "basic" implementation, using high-quality fonts and gradients.

## 5. Conclusion
The application meets all the objectives specified in the project guidelines. It provides a secure, easy-to-use, and visually appealing solution for link management.
