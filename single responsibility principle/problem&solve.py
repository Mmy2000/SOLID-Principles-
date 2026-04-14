

# This code violates the Single Responsibility Principle because the EmailService class is responsible for both sending emails and managing email templates.
class EmailService:
    def send_email(self , recipient, subject, body):
        # Code to send email
        print(f"Email sent to {recipient} with subject '{subject}' and body '{body}'")

    def load_email_template(self, template_name):
        # Code to load email template
        print(f"Email template '{template_name}' loaded")

    def update_email_template(self, template_name, new_content):
        # Code to update email template
        print(f"Email template '{template_name}' updated with new content: '{new_content}'")

# To adhere to the Single Responsibility Principle, we can refactor the code by separating the responsibilities into two classes: EmailService for sending emails and EmailTemplateManager for managing email templates.
class EmailService:
    def send_email(self , recipient, subject, body):
        # Code to send email
        print(f"Email sent to {recipient} with subject '{subject}' and body '{body}'")

class EmailTemplateManager:
    def load_email_template(self, template_name):
        # Code to load email template
        print(f"Email template '{template_name}' loaded")

    def update_email_template(self, template_name, new_content):
        # Code to update email template
        print(f"Email template '{template_name}' updated with new content: '{new_content}'")