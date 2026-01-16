# URL Shortener Web Application

## URL Shortener Web Application For Basic Users

### What will our Web app do (Objectives)?
1. As the name suggests, it shortens URLs.
2. Users can also save URLS by coming to the web app.

### Why do we need URL Shortener?
Sometimes we need to share or send links and this can be tiresome and annoying to copy and paste long URLs. That is where URL shorteners come in. Not only it helps in shortening the URL but it also allows the user to copy the shortened URL with a click of a button.

### Project Structure
- **Frontend**: HTML, CSS, and Bootstrap
- **Backend**: Flask (Python)
- **ORM**: SQLAlchemy
- **Database**: SQLite

### Front-End Information
The front-end consists of 2 web pages:
1. **Home Page**: A page will be shown where the user can enter the URL he/she wants to shorten. After the ‘shorten’ button is clicked, the shortened URL is displayed in the text-field which the user can copy using the copy button.
2. **History Page**: Containing all the Original URLs along with the Shortened URLs.

### Project Workflow
1. Users can enter the URL they want to shorten. After entering a URL, click on the ‘Shorten’ URL button to display the shortened URL in the following text-field which can be copied by clicking on the copy button.
2. After the ‘Shorten’ button is clicked, the URL that is entered is saved in our database with the shortened URL. It is saved in the database so that the user can look into the previous URLs he entered in our web-app with their shortened URL.
3. **URL Verification**: The system verifies the URL entered by the user is correct.

---

## URL Shortener Web Application For Advance Users

### What will our Web app do (Objectives)?
- Core URL shortening functionality.
- Save URLs locally or via user account logging.

### Front-End Information
The front-end consists of 3 webpages:
1. **Home**: User login or signup.
2. **Signup**: Page to enter details regarding username and password.
3. **Dashboard**: Post-login page to shorten URLs and view personal history.

### Project Workflow
- **Signup**: Requires a unique username between 5 and 9 characters long.
- **Login**: Secure access to the shortener tool.
- **Shortening**: After the ‘shorten’ button is clicked, the URL is saved in the database with the shortened URL.

### Adding Login Functionality (Development Reference)
1. Install `flask_login`.
2. Handle database migrations for the User table.
3. Implement `app.py` logic for session management.

---

## Project Submission Guidelines
1. **Individual Work**: Worked individually on this project.
2. **Plagiarism**: Plagiarism-free original development.
3. **Report**: Detailed report explaining the approach (available in `report.pdf`).
4. **Archive**: Assignment solution kept in `submission.zip`.

---

## How to Run
1. Install dependencies: `pip install flask flask-sqlalchemy flask-login flask-migrate validators fpdf2`
2. Run the application: `python app.py`
3. Generate the report: `python generate_report.py`
