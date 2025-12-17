"""
Lexer (tokenizer) for Gen Z Lang
Converts source code string into stream of tokens
"""

from typing import List
from .tokens import Token, TokenType, KEYWORDS
from .errors import lexer_error


class Lexer:
    """Lexical analyzer for Gen Z Lang"""

    def __init__(self, source: str):
        self.source = source
        self.pos = 0
        self.line = 1
        self.column = 1
        self.tokens: List[Token] = []
        self.indent_stack = [0]  # Track indentation levels
        self.at_line_start = True  # Track if we're at the start of a line

    def current_char(self) -> str:
        """Get current character or empty string if at end"""
        if self.pos >= len(self.source):
            return ''
        return self.source[self.pos]

    def peek(self, offset: int = 1) -> str:
        """Look ahead at character without consuming"""
        pos = self.pos + offset
        if pos >= len(self.source):
            return ''
        return self.source[pos]

    def advance(self) -> str:
        """Move to next character and return current"""
        char = self.current_char()
        self.pos += 1
        if char == '\n':
            self.line += 1
            self.column = 1
            self.at_line_start = True
        else:
            self.column += 1
        return char

    def skip_whitespace(self):
        """Skip spaces and tabs (but not newlines)"""
        while self.current_char() in ' \t':
            self.advance()

    def skip_line_comment(self):
        """Skip single-line comment starting with ngl"""
        # Already matched 'ngl', skip rest of line
        while self.current_char() not in ('', '\n'):
            self.advance()

    def skip_multiline_comment(self):
        """Skip multi-line comment tea: ... :tea"""
        # Already matched 'tea:', find closing ':tea'
        while self.current_char():
            if self.current_char() == ':' and self.peek(1) == 't' and \
               self.peek(2) == 'e' and self.peek(3) == 'a':
                # Found closing :tea
                self.advance()  # :
                self.advance()  # t
                self.advance()  # e
                self.advance()  # a
                return
            self.advance()
        # If we get here, comment never closed
        raise lexer_error('unterminated_string', self.line, self.column)

    def handle_indentation(self):
        """Handle indentation at the start of a line"""
        if not self.at_line_start:
            return

        # Count leading spaces
        indent_level = 0
        while self.current_char() in ' \t':
            if self.current_char() == ' ':
                indent_level += 1
            else:  # tab
                indent_level += 4
            self.advance()

        # Skip blank lines and comments
        if self.current_char() in ('', '\n'):
            return

        # Check for comment start
        if self.peek_word() == 'ngl':
            return

        current_indent = self.indent_stack[-1]

        if indent_level > current_indent:
            # Increased indentation
            self.indent_stack.append(indent_level)
            self.tokens.append(Token(TokenType.INDENT, None, self.line, self.column))
        elif indent_level < current_indent:
            # Decreased indentation
            while self.indent_stack and self.indent_stack[-1] > indent_level:
                self.indent_stack.pop()
                self.tokens.append(Token(TokenType.DEDENT, None, self.line, self.column))

            # Check for indentation error
            if not self.indent_stack or self.indent_stack[-1] != indent_level:
                raise lexer_error('inconsistent_indent', self.line, self.column)

        self.at_line_start = False

    def peek_word(self) -> str:
        """Peek at the next word without consuming characters"""
        pos = self.pos
        word = ''
        while pos < len(self.source) and (self.source[pos].isalnum() or self.source[pos] in '_?'):
            word += self.source[pos]
            pos += 1
        return word

    def read_number(self) -> Token:
        """Read a number (integer or float)"""
        start_line = self.line
        start_col = self.column
        num_str = ''

        while self.current_char().isdigit():
            num_str += self.advance()

        # Check for decimal point
        if self.current_char() == '.' and self.peek(1).isdigit():
            num_str += self.advance()  # .
            while self.current_char().isdigit():
                num_str += self.advance()
            return Token(TokenType.NUMBER, float(num_str), start_line, start_col)

        return Token(TokenType.NUMBER, int(num_str), start_line, start_col)

    def read_string(self, quote_char: str) -> Token:
        """Read a string literal"""
        start_line = self.line
        start_col = self.column
        self.advance()  # Skip opening quote

        string_val = ''
        while self.current_char() and self.current_char() != quote_char:
            if self.current_char() == '\\':
                self.advance()
                # Handle escape sequences
                escape_char = self.current_char()
                if escape_char == 'n':
                    string_val += '\n'
                elif escape_char == 't':
                    string_val += '\t'
                elif escape_char == '\\':
                    string_val += '\\'
                elif escape_char == quote_char:
                    string_val += quote_char
                else:
                    string_val += escape_char
                self.advance()
            else:
                string_val += self.advance()

        if not self.current_char():
            raise lexer_error('unterminated_string', start_line, start_col)

        self.advance()  # Skip closing quote
        return Token(TokenType.STRING, string_val, start_line, start_col)

    def read_identifier_or_keyword(self) -> Token:
        """Read an identifier or keyword"""
        start_line = self.line
        start_col = self.column
        word = ''

        # Read alphanumeric and underscore characters
        while self.current_char() and (self.current_char().isalnum() or self.current_char() in '_?'):
            word += self.advance()

        # Check if it's a keyword
        token_type = KEYWORDS.get(word, TokenType.IDENTIFIER)

        # For keywords, value is None; for identifiers, value is the name
        value = None if token_type != TokenType.IDENTIFIER else word

        return Token(token_type, value if value else word, start_line, start_col)

    def tokenize(self) -> List[Token]:
        """Convert source code into list of tokens"""
        while self.current_char():
            # Handle indentation at line start
            if self.at_line_start:
                self.handle_indentation()
                if not self.current_char():
                    break

            char = self.current_char()

            # Skip whitespace (not newlines)
            if char in ' \t':
                self.skip_whitespace()
                continue

            # Newline
            if char == '\n':
                # Only add newline if previous token wasn't already a newline
                if not self.tokens or self.tokens[-1].type != TokenType.NEWLINE:
                    self.tokens.append(Token(TokenType.NEWLINE, None, self.line, self.column))
                self.advance()
                continue

            # Numbers
            if char.isdigit():
                self.tokens.append(self.read_number())
                continue

            # Strings
            if char in ('"', "'"):
                self.tokens.append(self.read_string(char))
                continue

            # Check for comments before checking identifiers
            word = self.peek_word()
            if word == 'ngl':
                # Single-line comment
                self.advance()  # n
                self.advance()  # g
                self.advance()  # l
                self.skip_line_comment()
                continue
            elif word.startswith('tea') and self.peek(3) == ':':
                # Multi-line comment
                self.advance()  # t
                self.advance()  # e
                self.advance()  # a
                self.advance()  # :
                self.skip_multiline_comment()
                continue

            # Identifiers and keywords
            if char.isalpha() or char == '_':
                self.tokens.append(self.read_identifier_or_keyword())
                continue

            # Single-character operators
            if char == '+':
                self.tokens.append(Token(TokenType.PLUS, '+', self.line, self.column))
                self.advance()
                continue
            if char == '-':
                self.tokens.append(Token(TokenType.MINUS, '-', self.line, self.column))
                self.advance()
                continue
            if char == '*':
                self.tokens.append(Token(TokenType.STAR, '*', self.line, self.column))
                self.advance()
                continue
            if char == '/':
                self.tokens.append(Token(TokenType.SLASH, '/', self.line, self.column))
                self.advance()
                continue
            if char == '%':
                self.tokens.append(Token(TokenType.PERCENT, '%', self.line, self.column))
                self.advance()
                continue
            if char == '^':
                self.tokens.append(Token(TokenType.CARET, '^', self.line, self.column))
                self.advance()
                continue
            if char == '=':
                # Check for ==
                if self.peek(1) == '=':
                    # We don't use == in Gen Z Lang (we use "no cap")
                    # But if someone types it, consume it as two EQUAL tokens
                    self.tokens.append(Token(TokenType.EQUAL, '=', self.line, self.column))
                    self.advance()
                else:
                    self.tokens.append(Token(TokenType.EQUAL, '=', self.line, self.column))
                    self.advance()
                continue
            if char == '<':
                if self.peek(1) == '=':
                    self.tokens.append(Token(TokenType.LESS_EQUAL, '<=', self.line, self.column))
                    self.advance()
                    self.advance()
                else:
                    self.tokens.append(Token(TokenType.LESS, '<', self.line, self.column))
                    self.advance()
                continue
            if char == '>':
                if self.peek(1) == '=':
                    self.tokens.append(Token(TokenType.GREATER_EQUAL, '>=', self.line, self.column))
                    self.advance()
                    self.advance()
                else:
                    self.tokens.append(Token(TokenType.GREATER, '>', self.line, self.column))
                    self.advance()
                continue
            if char == '(':
                self.tokens.append(Token(TokenType.LPAREN, '(', self.line, self.column))
                self.advance()
                continue
            if char == ')':
                self.tokens.append(Token(TokenType.RPAREN, ')', self.line, self.column))
                self.advance()
                continue
            if char == ':':
                self.tokens.append(Token(TokenType.COLON, ':', self.line, self.column))
                self.advance()
                continue
            if char == ',':
                self.tokens.append(Token(TokenType.COMMA, ',', self.line, self.column))
                self.advance()
                continue

            # Unknown character
            raise lexer_error('unexpected_char', self.line, self.column, char=char)

        # Add remaining DEDENT tokens
        while len(self.indent_stack) > 1:
            self.indent_stack.pop()
            self.tokens.append(Token(TokenType.DEDENT, None, self.line, self.column))

        # Add EOF token
        self.tokens.append(Token(TokenType.EOF, None, self.line, self.column))

        return self.tokens
