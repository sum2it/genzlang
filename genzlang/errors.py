"""
Custom exception classes for Gen Z Lang with Gen Z slang error messages
"""


class GenZError(Exception):
    """Base error class for all Gen Z Lang errors"""

    def __init__(self, message: str, line: int = None, column: int = None):
        self.message = message
        self.line = line
        self.column = column

        # Format error message with location if available
        if line is not None and column is not None:
            super().__init__(f"{message} (line {line}, column {column})")
        elif line is not None:
            super().__init__(f"{message} (line {line})")
        else:
            super().__init__(message)


class LexerError(GenZError):
    """Tokenization errors"""
    pass


class ParseError(GenZError):
    """Syntax errors during parsing"""
    pass


class RuntimeError(GenZError):
    """Execution errors"""
    pass


class TypeError(GenZError):
    """Type mismatch errors"""
    pass


class ReturnValue(Exception):
    """Special exception for return statement control flow"""

    def __init__(self, value):
        self.value = value
        super().__init__()


class BreakException(Exception):
    """Special exception for break statement control flow"""
    pass


class ContinueException(Exception):
    """Special exception for continue statement control flow"""
    pass


# Error message templates with Gen Z slang
ERROR_MESSAGES = {
    # Lexer errors
    'unexpected_char': "Bruh, what even is this character '{char}'?",
    'unterminated_string': "Yikes, string never ends fam (missing closing quote)",
    'invalid_number': "Oof, that number format is giving ick",
    'unexpected_indent': "Sheesh, unexpected indentation bestie",
    'inconsistent_indent': "Bruh, indentation ain't consistent",

    # Parser errors
    'expected_token': "Sheesh, expected {expected} but got {got}",
    'expected_expression': "That syntax ain't it chief - expected expression after '{after}'",
    'expected_colon': "No cap, you forgot the ':' after {after}",
    'expected_paren': "No cap, you forgot to close that parenthesis",
    'invalid_syntax': "Yikes, that syntax ain't it chief",
    'invalid_assignment': "Bruh, can't assign to that",
    'return_outside_function': "Bruh, you can't use 'send it' outside a function",
    'break_outside_loop': "Yikes, 'dip' only works inside loops fam",
    'continue_outside_loop': "Sheesh, 'skip it' only works inside loops bestie",

    # Runtime errors
    'undefined_variable': "No cap, variable '{name}' doesn't exist fam",
    'undefined_function': "Yikes, function '{name}' not defined bestie",
    'division_by_zero': "That's not the vibe - can't divide by zero",
    'wrong_arg_count': "Bruh, function '{name}' expects {expected} args but got {got}",
    'not_callable': "Oof, '{name}' ain't a function, can't call it",

    # Type errors
    'type_mismatch': "Type mismatch giving major ick - {message}",
    'not_iterable': "Bruh, can't iterate over {type}",
    'invalid_operand': "That ain't it - can't use '{op}' on {type}",
}


def lexer_error(template_key: str, line: int, column: int, **kwargs) -> LexerError:
    """Create a lexer error with Gen Z slang message"""
    message = ERROR_MESSAGES.get(template_key, "Bruh, something went wrong").format(**kwargs)
    return LexerError(message, line, column)


def parse_error(template_key: str, line: int, column: int, **kwargs) -> ParseError:
    """Create a parser error with Gen Z slang message"""
    message = ERROR_MESSAGES.get(template_key, "Yikes, syntax error").format(**kwargs)
    return ParseError(message, line, column)


def runtime_error(template_key: str, line: int = None, column: int = None, **kwargs) -> RuntimeError:
    """Create a runtime error with Gen Z slang message"""
    message = ERROR_MESSAGES.get(template_key, "Oof, runtime error").format(**kwargs)
    return RuntimeError(message, line, column)


def type_error(template_key: str, line: int = None, column: int = None, **kwargs) -> TypeError:
    """Create a type error with Gen Z slang message"""
    message = ERROR_MESSAGES.get(template_key, "Type error fr fr").format(**kwargs)
    return TypeError(message, line, column)
