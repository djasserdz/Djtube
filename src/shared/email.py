import aiosmtplib
from email.message import EmailMessage
import os
from typing import Optional


class EmailClient:
    def __init__(self):
        self.smtp_host = os.getenv("SMTP_HOST", "localhost")
        self.smtp_port = int(os.getenv("SMTP_PORT", "1025"))
        self.smtp_user = os.getenv("SMTP_USER", "")
        self.smtp_password = os.getenv("SMTP_PASSWORD", "")
        self.email_from = os.getenv("EMAIL_FROM", "noreply@example.com")
        self.email_from_name = os.getenv("EMAIL_FROM_NAME", "FastAPI App")

    async def send_email(
        self,
        to_email: str,
        subject: str,
        html_content: str,
        text_content: Optional[str] = None,
    ) -> bool:
        """
        Send an email using SMTP.
        
        Args:
            to_email: Recipient email address
            subject: Email subject
            html_content: HTML content of the email
            text_content: Plain text content (optional)
            
        Returns:
            bool: True if email was sent successfully, False otherwise
        """
        try:
            message = EmailMessage()
            message["From"] = f"{self.email_from_name} <{self.email_from}>"
            message["To"] = to_email
            message["Subject"] = subject

            message.set_content(text_content or html_content)
            message.add_alternative(html_content, subtype="html")

            await aiosmtplib.send(
                message,
                hostname=self.smtp_host,
                port=self.smtp_port,
                username=self.smtp_user if self.smtp_user else None,
                password=self.smtp_password if self.smtp_password else None,
                use_tls=False,  # Mailhog doesn't use TLS by default
            )
            
            print(f"Email sent successfully to {to_email}")
            return True
            
        except Exception as e:
            print(f"Failed to send email to {to_email}: {e}")
            return False

    async def send_verification_email(
        self,
        to_email: str,
        verification_link: str,
    ) -> bool:
        """
        Send a verification email with a link.
        
        Args:
            to_email: Recipient email address
            verification_link: Verification link to include in email
            
        Returns:
            bool: True if email was sent successfully, False otherwise
        """
        subject = "Verify Your Email Address"
        html_content = f"""
        <html>
            <body>
                <h2>Verify Your Email Address</h2>
                <p>Please click the link below to verify your email address:</p>
                <p><a href="{verification_link}">{verification_link}</a></p>
                <p>If you didn't request this verification, please ignore this email.</p>
            </body>
        </html>
        """
        text_content = f"Verify your email address by clicking this link: {verification_link}"
        
        return await self.send_email(to_email, subject, html_content, text_content)

    async def send_password_reset_email(
        self,
        to_email: str,
        reset_link: str,
    ) -> bool:
        """
        Send a password reset email with a link.
        
        Args:
            to_email: Recipient email address
            reset_link: Password reset link to include in email
            
        Returns:
            bool: True if email was sent successfully, False otherwise
        """
        subject = "Reset Your Password"
        html_content = f"""
        <html>
            <body>
                <h2>Reset Your Password</h2>
                <p>You have requested to reset your password. Please click the link below:</p>
                <p><a href="{reset_link}">{reset_link}</a></p>
                <p>This link will expire in 30 minutes.</p>
                <p>If you didn't request this password reset, please ignore this email.</p>
            </body>
        </html>
        """
        text_content = f"Reset your password by clicking this link: {reset_link}. This link will expire in 30 minutes."
        
        return await self.send_email(to_email, subject, html_content, text_content)


# Global email client instance
email_client = EmailClient()
