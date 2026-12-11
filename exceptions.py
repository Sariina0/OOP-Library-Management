__all__ =[
    "LibraryError",
    "ValidationError",
    "NotFoundError",
    "LoanError",
]

class LibraryError(Exception):
    default_message = "A library error occurred."
    
    def __init__(self, message=None):
        super().__init__(message or self.default_message)
        
        
class ValidationError(LibraryError,ValueError):
        default_message = "The value is not valid."
        
        
class NotFoundError(LibraryError):
    default_message = "The requested item was not found."
    
    
class LoanError(LibraryError):
    default_message = "This loan operation is not allowed."