"""
Token definitions for Gen Z Lang
"""

from enum import Enum, auto
from dataclasses import dataclass
from typing import Any


class TokenType(Enum):
    """All token types in Gen Z Lang"""

    # Literals
    NUMBER = auto()
    STRING = auto()
    IDENTIFIER = auto()

    # Keywords - Variables
    RIZZ = auto()  # Variable declaration

    # Keywords - Output
    YEET = auto()  # Print
    FR = auto()  # For "fr fr" (emphasized print)

    # Keywords - Input
    VIBE = auto()  # For "vibe check" and "vibe?"
    CHECK = auto()  # For "vibe check"
    LOWKEY = auto()  # For "lowkey ask" and "lowkey <"
    ASK = auto()  # For "lowkey ask"

    # Keywords - Comments (handled by lexer, not tokenized)
    # ngl, tea:...:tea

    # Keywords - Conditionals
    VIBE_QUESTION = auto()  # vibe? (if)
    NO = auto()  # For "no vibe?"
    DEAD = auto()  # else

    # Keywords - Loops
    KEEP = auto()  # For "keep slaying while"
    SLAYING = auto()  # For "keep slaying while"
    WHILE = auto()  # For "keep slaying while"
    GRIND = auto()  # For "grind from"
    FROM = auto()  # For "grind from"
    IN = auto()  # For iteration
    TO = auto()  # For range loops

    # Keywords - Functions
    MAIN = auto()  # For "main character"
    CHARACTER = auto()  # For "main character"
    SEND = auto()  # For "send it" (return)
    IT = auto()  # For "send it"

    # Keywords - Comparison/Boolean
    NO_CAP = auto()  # == (equals)
    CAP = auto()  # != (not equals)
    HIGHKEY = auto()  # For "highkey >" (greater than)
    BUSSIN = auto()  # true
    MID = auto()  # false

    # Keywords - Control Flow
    DIP = auto()  # break
    SKIP = auto()  # For "skip it" (continue)

    # Keywords - Logical Operators
    AND = auto()  # and
    OR = auto()  # or
    NAH = auto()  # not

    # Operators
    PLUS = auto()  # +
    MINUS = auto()  # -
    STAR = auto()  # *
    SLASH = auto()  # /
    PERCENT = auto()  # %
    CARET = auto()  # ^ (power)
    EQUAL = auto()  # =
    LESS = auto()  # <
    GREATER = auto()  # >
    LESS_EQUAL = auto()  # <=
    GREATER_EQUAL = auto()  # >=

    # Delimiters
    LPAREN = auto()  # (
    RPAREN = auto()  # )
    COLON = auto()  # :
    COMMA = auto()  # ,
    NEWLINE = auto()  # \n

    # Indentation (Python-like)
    INDENT = auto()
    DEDENT = auto()

    # Special
    EOF = auto()


@dataclass
class Token:
    """Represents a single token"""
    type: TokenType
    value: Any
    line: int
    column: int

    def __repr__(self):
        return f"Token({self.type.name}, {self.value!r}, {self.line}:{self.column})"


# Multi-word keywords mapping (check these first, longest match)
MULTI_WORD_KEYWORDS = {
    ('fr', 'fr'): TokenType.FR,  # Note: This creates TWO FR tokens, handled specially in lexer
    ('vibe', 'check'): (TokenType.VIBE, TokenType.CHECK),
    ('lowkey', 'ask'): (TokenType.LOWKEY, TokenType.ASK),
    ('no', 'cap'): TokenType.NO_CAP,
    ('no', 'vibe?'): (TokenType.NO, TokenType.VIBE_QUESTION),  # "no vibe?" for else if
    ('keep', 'slaying', 'while'): (TokenType.KEEP, TokenType.SLAYING, TokenType.WHILE),
    ('grind', 'from'): (TokenType.GRIND, TokenType.FROM),
    ('main', 'character'): (TokenType.MAIN, TokenType.CHARACTER),
    ('send', 'it'): (TokenType.SEND, TokenType.IT),
    ('skip', 'it'): (TokenType.SKIP, TokenType.IT),
}

# Single-word keywords
KEYWORDS = {
    'rizz': TokenType.RIZZ,
    'yeet': TokenType.YEET,
    'fr': TokenType.FR,
    'vibe': TokenType.VIBE,
    'check': TokenType.CHECK,
    'lowkey': TokenType.LOWKEY,
    'ask': TokenType.ASK,
    'vibe?': TokenType.VIBE_QUESTION,
    'no': TokenType.NO,
    'dead': TokenType.DEAD,
    'keep': TokenType.KEEP,
    'slaying': TokenType.SLAYING,
    'while': TokenType.WHILE,
    'grind': TokenType.GRIND,
    'from': TokenType.FROM,
    'in': TokenType.IN,
    'to': TokenType.TO,
    'main': TokenType.MAIN,
    'character': TokenType.CHARACTER,
    'send': TokenType.SEND,
    'it': TokenType.IT,
    'cap': TokenType.CAP,
    'highkey': TokenType.HIGHKEY,
    'bussin': TokenType.BUSSIN,
    'mid': TokenType.MID,
    'dip': TokenType.DIP,
    'skip': TokenType.SKIP,
    'and': TokenType.AND,
    'or': TokenType.OR,
    'nah': TokenType.NAH,
}
