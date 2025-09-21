import logging
from functools import wraps

logger = logging.getLogger(__name__)
'''
The log_message decorator is a function that takes a function as an argument and returns a wrapped function. 
The wrapped function logs the message of the function it wraps.
'''
def log_message(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        if isinstance(result, tuple):
            if len(result) == 2:
                success, message = result
                logger.info(f"- {message}")
                return success
            elif len(result) == 3:
                success, message, next_action = result
                if next_action is None:
                    logger.info(f"- {message}")
                    return None
                logger.info(f"- {message}")
                if callable(next_action):
                    next_action()
                    return success
                else:
                    return next_action
        return result
    return wrapper
'''
The log_action function is a function that takes a string as an argument and returns a tuple containing a boolean and the string. 
The boolean indicates whether the action was successful and the string is the message to log.
'''''
@log_message
def log_action(text):
    return True, text

