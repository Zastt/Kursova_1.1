class WalletException(Exception):
    pass

class InsufficientFundsException(WalletException):
    pass

class EntityNotFoundException(WalletException):
    pass