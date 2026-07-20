class AuthException(Exception):
    """Base exception for all authentication-related errors."""

    def __init__(self, message: str):
        self.message = message
        super().__init__(message)


class EmailAlreadyExistsException(AuthException):
    def __init__(self):
        super().__init__("Email already exists.")


class UsernameAlreadyExistsException(AuthException):
    def __init__(self):
        super().__init__("Username already exists.")


class UserNotFoundException(AuthException):
    def __init__(self):
        super().__init__("User not found.")


class InvalidCredentialsException(AuthException):
    def __init__(self):
        super().__init__("Invalid email or password.")


class EmailNotVerifiedException(AuthException):
    def __init__(self):
        super().__init__("Email has not been verified.")


class InvalidTokenException(AuthException):
    def __init__(self):
        super().__init__("Invalid token.")


class TokenExpiredException(AuthException):
    def __init__(self):
        super().__init__("Token has expired.")


class InvalidEmailVerificationTokenException(AuthException):
    def __init__(self):
        super().__init__("Invalid email verification token.")


class EmailVerificationTokenExpiredException(AuthException):
    def __init__(self):
        super().__init__("Email verification token has expired.")


class InvalidPasswordResetTokenException(AuthException):
    def __init__(self):
        super().__init__("Invalid password reset token.")


class PasswordResetTokenExpiredException(AuthException):
    def __init__(self):
        super().__init__("Password reset token has expired.")


class AccountDisabledException(AuthException):
    def __init__(self):
        super().__init__("This account has been disabled.")


class UnauthorizedException(AuthException):
    def __init__(self):
        super().__init__("Unauthorized.")


class DatabaseException(Exception):
    """Generic database exception."""

    def __init__(self, message: str = "A database error occurred."):
        self.message = message
        super().__init__(message)