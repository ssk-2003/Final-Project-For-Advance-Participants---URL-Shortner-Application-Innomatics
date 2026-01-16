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
        "The Advanced URL Shortener Web Application is a comprehensive full-stack solution designed to provide users with a secure and efficient way to manage long URLs. "
        "Beyond simple shortening, this application prioritizes user data persistence through a robust authentication system, allowing users to track their link history over time."
    )

    pdf.chapter_title('2. Technical Architecture')
    pdf.chapter_body(
        "The application follows a standard Model-View-Controller (MVC) architecture pattern:\n"
        "- Model: Handled by SQLAlchemy, defining the structure of the User and URL tables in a SQLite database.\n"
        "- View: Implemented using Jinja2 templates, rendering dynamic HTML with professional styling.\n"
        "- Controller: The Flask application routes handle top-level logic, including form processing, authentication checks, and redirection."
    )

    pdf.chapter_title('3. Implementation Approach')
    pdf.chapter_title('3.1 Authentication & Security')
    pdf.chapter_body(
        "User security was a primary focus. I implemented:\n"
        "- Input Validation: Usernames are strictly limited to 5-9 characters. Any violation triggers a user-friendly error message.\n"
        "- Uniqueness Constraints: The database enforces unique usernames to prevent account collision.\n"
        "- Session Management: Powered by Flask-Login, ensuring that only authenticated users can access the dashboard and their private history."
    )

    pdf.chapter_title('3.2 URL Shortening Logic')
    pdf.chapter_body(
        "The core engine uses a random string generator to create 6-character unique codes. To ensure reliability:\n"
        "- Collision Prevention: Every generated code is checked against the database before assignment.\n"
        "- Validation: The validators library ensures that only properly formatted URLs (starting with http/https) are accepted for shortening."
    )

    pdf.chapter_title('3.3 Database Schema Design')
    pdf.chapter_body(
        "The relational schema consists of two main entities:\n"
        "- User Table: Stores id, username, and password.\n"
        "- URL Table: Stores id, original_url, short_url, created_at, and a user_id foreign key.\n"
        "This structure ensures transactional integrity - deleting a user could cascade to their URLs, and every URL is always associated with its creator."
    )

    pdf.chapter_title('4. UI/UX Design Philosophy')
    pdf.chapter_body(
        "The front-end was crafted to deliver a Premium feel:\n"
        "- Glassmorphism: Using transparent backgrounds and blur filters for a modern aesthetic.\n"
        "- Responsive Layout: Utilizing Bootstrap’s grid system for cross-device compatibility.\n"
        "- User Feedback: Flash messages provide instant feedback on validation status.\n"
        "- Animations: Subtle CSS transitions added to components to create a living interface."
    )

    pdf.chapter_title('5. Challenges and Solutions')
    pdf.chapter_body(
        "- Handling Redirection Paths: Managed dynamic routing so that short URLs don't conflict with application routes.\n"
        "- Dependency Management: Ensured all libraries work harmoniously within the Flask environment."
    )

    pdf.chapter_title('6. Conclusion')
    pdf.chapter_body(
        "The project successfully delivers an advanced, secure, and visually stunning URL shortener. "
        "It demonstrates the effective use of a modern Python web stack to solve a common utility problem while maintaining high standards for user experience."
    )

    pdf.output('report.pdf')
    print("report.pdf successfully generated with detailed content!")

if __name__ == "__main__":
    generate_pdf()
