from fpdf import FPDF

class PDFReport(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'URL Shortener Web Application - Project Report', 0, 1, 'C')
        self.ln(10)

    def chapter_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, title, 0, 1, 'L')
        self.ln(4)

    def chapter_body(self, body):
        self.set_font('Arial', '', 11)
        self.multi_cell(0, 7, body)
        self.ln()

def generate_pdf():
    pdf = PDFReport()
    pdf.add_page()

    pdf.chapter_title('1. Introduction')
    pdf.chapter_body(
        "This project is an Advanced URL Shortener Web Application built using Flask and SQLAlchemy. "
        "It allows users to create accounts, login, and manage their shortened links with a personalized history dashboard."
    )

    pdf.chapter_title('2. Approach')
    pdf.chapter_body(
        "- Planning: Defined the database schema and application flow to meet all user requirements, including authentication constraints.\n"
        "- Environment Setup: Configured a Flask environment with necessary extensions like Flask-SQLAlchemy and Flask-Login.\n"
        "- Database Design: Created a relational model where URLs are linked to users. The short codes are generated randomly and checked for uniqueness.\n"
        "- Logic Implementation: Implemented strict validation for usernames (5-9 characters) and integrated URL validation.\n"
        "- Frontend Design: Focused on a premium User Experience (UX) using a Dark Mode aesthetic with glassmorphism components."
    )

    pdf.chapter_title('3. Technology Stack')
    pdf.chapter_body(
        "- Frontend: HTML5, CSS3 (Custom), Bootstrap 5.\n"
        "- Backend: Python (Flask).\n"
        "- ORM: SQLAlchemy.\n"
        "- Database: SQLite.\n"
        "- Validation: validators library."
    )

    pdf.chapter_title('4. Challenges & Solutions')
    pdf.chapter_body(
        "- Dependency Management: Encountered a missing library issue during startup, which was quickly resolved by auditing requirements.\n"
        "- Aesthetics: Ensured the application looks professional and is not just a basic implementation, using high-quality fonts and gradients."
    )

    pdf.chapter_title('5. Conclusion')
    pdf.chapter_body(
        "The application meets all the objectives specified in the project guidelines. "
        "It provides a secure, easy-to-use, and visually appealing solution for link management."
    )

    pdf.output('report.pdf')
    print("report.pdf successfully generated!")

if __name__ == "__main__":
    generate_pdf()
