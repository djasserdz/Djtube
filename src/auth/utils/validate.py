from email_validator import validate_email, EmailNotValidError


def validate_email_address(email: str) -> bool:
    """
    Validate email address format.
    """
    try:
        validate_email(email)
        return True
    except EmailNotValidError:
        return False