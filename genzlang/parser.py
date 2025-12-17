"""
Parser for Gen Z Lang
Converts token stream into Abstract Syntax Tree using recursive descent parsing
"""

from typing import List, Optional
from .tokens import Token, TokenType
from .ast_nodes import *
from .errors import parse_error


class Parser:
    """Recursive descent parser for Gen Z Lang"""

    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.pos = 0
        self.in_loop = False  # Track if we're inside a loop
        self.in_function = False  # Track if we're inside a function

    def current_token(self) -> Token:
        """Get current token"""
        if self.pos >= len(self.tokens):
            return self.tokens[-1]  # Return EOF
        return self.tokens[self.pos]

    def peek(self, offset: int = 1) -> Token:
        """Look ahead at token without consuming"""
        pos = self.pos + offset
        if pos >= len(self.tokens):
            return self.tokens[-1]  # Return EOF
        return self.tokens[pos]

    def advance(self) -> Token:
        """Move to next token and return current"""
        token = self.current_token()
        if token.type != TokenType.EOF:
            self.pos += 1
        return token

    def match(self, *token_types: TokenType) -> bool:
        """Check if current token matches any of the given types"""
        return self.current_token().type in token_types

    def expect(self, token_type: TokenType, message: str = None) -> Token:
        """Consume token of expected type or raise error"""
        token = self.current_token()
        if token.type != token_type:
            if message:
                raise parse_error('invalid_syntax', token.line, token.column)
            else:
                raise parse_error('expected_token', token.line, token.column,
                                  expected=token_type.name, got=token.type.name)
        return self.advance()

    def skip_newlines(self):
        """Skip any newline tokens"""
        while self.match(TokenType.NEWLINE):
            self.advance()

    def parse(self) -> Program:
        """Parse the entire program"""
        statements = []
        self.skip_newlines()

        while not self.match(TokenType.EOF):
            stmt = self.parse_statement()
            if stmt:
                statements.append(stmt)
            self.skip_newlines()

        return Program(statements=statements, line=1, column=1)

    def parse_statement(self) -> Optional[Statement]:
        """Parse a single statement"""
        token = self.current_token()

        # Variable declaration: rizz
        if self.match(TokenType.RIZZ):
            return self.parse_var_declaration()

        # Print: yeet
        if self.match(TokenType.YEET):
            return self.parse_yeet_statement()

        # Emphasized print: fr fr
        if self.match(TokenType.FR) and self.peek(1).type == TokenType.FR:
            return self.parse_fr_fr_statement()

        # Conditional: vibe?
        if self.match(TokenType.VIBE_QUESTION):
            return self.parse_if_statement()

        # While loop: keep slaying while
        if self.match(TokenType.KEEP):
            return self.parse_while_loop()

        # For loop: grind from
        if self.match(TokenType.GRIND):
            return self.parse_for_loop()

        # Function definition: main character
        if self.match(TokenType.MAIN):
            return self.parse_function_def()

        # Return: send it
        if self.match(TokenType.SEND):
            return self.parse_return_statement()

        # Break: dip
        if self.match(TokenType.DIP):
            return self.parse_break_statement()

        # Continue: skip it
        if self.match(TokenType.SKIP):
            return self.parse_continue_statement()

        # Assignment or expression statement
        if self.match(TokenType.IDENTIFIER):
            # Look ahead to see if it's an assignment
            if self.peek(1).type == TokenType.EQUAL:
                return self.parse_assignment()
            else:
                # Expression statement (e.g., function call)
                return self.parse_expression_statement()

        # If we get here and there's a non-newline token, it's an error
        if not self.match(TokenType.NEWLINE, TokenType.EOF, TokenType.DEDENT):
            raise parse_error('invalid_syntax', token.line, token.column)

        return None

    def parse_var_declaration(self) -> VarDeclaration:
        """Parse variable declaration: rizz x = 5"""
        token = self.advance()  # rizz
        name_token = self.expect(TokenType.IDENTIFIER, "Expected variable name after 'rizz'")
        name = name_token.value
        self.expect(TokenType.EQUAL, "Expected '=' in variable declaration")
        value = self.parse_expression()
        self.expect(TokenType.NEWLINE, "Expected newline after variable declaration")

        return VarDeclaration(name=name, value=value, line=token.line, column=token.column)

    def parse_assignment(self) -> Assignment:
        """Parse assignment: x = 10"""
        name_token = self.advance()  # identifier
        name = name_token.value
        self.expect(TokenType.EQUAL, "Expected '=' in assignment")
        value = self.parse_expression()
        self.expect(TokenType.NEWLINE, "Expected newline after assignment")

        return Assignment(name=name, value=value, line=name_token.line, column=name_token.column)

    def parse_yeet_statement(self) -> YeetStatement:
        """Parse print statement: yeet x"""
        token = self.advance()  # yeet
        expr = self.parse_expression()
        self.expect(TokenType.NEWLINE, "Expected newline after yeet")

        return YeetStatement(expression=expr, line=token.line, column=token.column)

    def parse_fr_fr_statement(self) -> FrFrStatement:
        """Parse emphasized print: fr fr "message" """
        token = self.advance()  # fr
        self.advance()  # fr
        expr = self.parse_expression()
        self.expect(TokenType.NEWLINE, "Expected newline after fr fr")

        return FrFrStatement(expression=expr, line=token.line, column=token.column)

    def parse_if_statement(self) -> IfStatement:
        """Parse if statement with optional elif and else"""
        token = self.advance()  # vibe?
        condition = self.parse_expression()
        self.expect(TokenType.COLON, "Expected ':' after condition")
        self.expect(TokenType.NEWLINE)

        # Parse then block
        then_block = self.parse_block()

        # Parse elif blocks (no vibe?)
        elif_blocks = []
        while self.match(TokenType.NO) and self.peek(1).type == TokenType.VIBE_QUESTION:
            self.advance()  # no
            self.advance()  # vibe?
            elif_condition = self.parse_expression()
            self.expect(TokenType.COLON, "Expected ':' after condition")
            self.expect(TokenType.NEWLINE)
            elif_body = self.parse_block()
            elif_blocks.append((elif_condition, elif_body))

        # Parse else block (dead:)
        else_block = None
        if self.match(TokenType.DEAD):
            self.advance()  # dead
            self.expect(TokenType.COLON, "Expected ':' after 'dead'")
            self.expect(TokenType.NEWLINE)
            else_block = self.parse_block()

        return IfStatement(
            condition=condition,
            then_block=then_block,
            elif_blocks=elif_blocks,
            else_block=else_block,
            line=token.line,
            column=token.column
        )

    def parse_while_loop(self) -> WhileLoop:
        """Parse while loop: keep slaying while condition:"""
        token = self.advance()  # keep
        self.expect(TokenType.SLAYING)
        self.expect(TokenType.WHILE)
        condition = self.parse_expression()
        self.expect(TokenType.COLON, "Expected ':' after while condition")
        self.expect(TokenType.NEWLINE)

        # Parse body with loop context
        old_in_loop = self.in_loop
        self.in_loop = True
        body = self.parse_block()
        self.in_loop = old_in_loop

        return WhileLoop(condition=condition, body=body, line=token.line, column=token.column)

    def parse_for_loop(self) -> ForLoop:
        """Parse for loop: grind from x in/to ...:"""
        token = self.advance()  # grind
        self.expect(TokenType.FROM)
        var_token = self.expect(TokenType.IDENTIFIER)
        variable = var_token.value

        # Check for "in" (for-each) or "=" (range)
        if self.match(TokenType.IN):
            # For-each loop: grind from x in iterable:
            self.advance()  # in
            iterable = self.parse_expression()
            self.expect(TokenType.COLON, "Expected ':' after for loop")
            self.expect(TokenType.NEWLINE)

            old_in_loop = self.in_loop
            self.in_loop = True
            body = self.parse_block()
            self.in_loop = old_in_loop

            return ForLoop(
                variable=variable,
                iterable=iterable,
                start=None,
                end=None,
                body=body,
                is_range=False,
                line=token.line,
                column=token.column
            )
        elif self.match(TokenType.EQUAL):
            # Range loop: grind from i = 0 to 10:
            self.advance()  # =
            start = self.parse_expression()
            self.expect(TokenType.TO)
            end = self.parse_expression()
            self.expect(TokenType.COLON, "Expected ':' after for loop")
            self.expect(TokenType.NEWLINE)

            old_in_loop = self.in_loop
            self.in_loop = True
            body = self.parse_block()
            self.in_loop = old_in_loop

            return ForLoop(
                variable=variable,
                iterable=None,
                start=start,
                end=end,
                body=body,
                is_range=True,
                line=token.line,
                column=token.column
            )
        else:
            raise parse_error('invalid_syntax', token.line, token.column)

    def parse_function_def(self) -> FunctionDef:
        """Parse function definition: main character name(params):"""
        token = self.advance()  # main
        self.expect(TokenType.CHARACTER)
        name_token = self.expect(TokenType.IDENTIFIER)
        name = name_token.value

        # Parse parameters
        self.expect(TokenType.LPAREN)
        params = []
        if not self.match(TokenType.RPAREN):
            param_token = self.expect(TokenType.IDENTIFIER)
            params.append(param_token.value)
            while self.match(TokenType.COMMA):
                self.advance()
                param_token = self.expect(TokenType.IDENTIFIER)
                params.append(param_token.value)
        self.expect(TokenType.RPAREN)

        self.expect(TokenType.COLON, "Expected ':' after function signature")
        self.expect(TokenType.NEWLINE)

        # Parse body with function context
        old_in_function = self.in_function
        self.in_function = True
        body = self.parse_block()
        self.in_function = old_in_function

        return FunctionDef(name=name, params=params, body=body, line=token.line, column=token.column)

    def parse_return_statement(self) -> ReturnStatement:
        """Parse return statement: send it value"""
        token = self.advance()  # send

        if not self.in_function:
            raise parse_error('return_outside_function', token.line, token.column)

        self.expect(TokenType.IT)

        # Check if there's a return value
        value = None
        if not self.match(TokenType.NEWLINE):
            value = self.parse_expression()

        self.expect(TokenType.NEWLINE, "Expected newline after return")

        return ReturnStatement(value=value, line=token.line, column=token.column)

    def parse_break_statement(self) -> BreakStatement:
        """Parse break statement: dip"""
        token = self.advance()  # dip

        if not self.in_loop:
            raise parse_error('break_outside_loop', token.line, token.column)

        self.expect(TokenType.NEWLINE, "Expected newline after dip")

        return BreakStatement(line=token.line, column=token.column)

    def parse_continue_statement(self) -> ContinueStatement:
        """Parse continue statement: skip it"""
        token = self.advance()  # skip

        if not self.in_loop:
            raise parse_error('continue_outside_loop', token.line, token.column)

        self.expect(TokenType.IT)
        self.expect(TokenType.NEWLINE, "Expected newline after skip it")

        return ContinueStatement(line=token.line, column=token.column)

    def parse_expression_statement(self) -> ExpressionStatement:
        """Parse expression as statement"""
        expr = self.parse_expression()
        self.expect(TokenType.NEWLINE, "Expected newline after expression")

        return ExpressionStatement(expression=expr, line=expr.line, column=expr.column)

    def parse_block(self) -> List[Statement]:
        """Parse an indented block of statements"""
        self.expect(TokenType.INDENT)
        statements = []

        while not self.match(TokenType.DEDENT, TokenType.EOF):
            self.skip_newlines()
            if self.match(TokenType.DEDENT, TokenType.EOF):
                break
            stmt = self.parse_statement()
            if stmt:
                statements.append(stmt)

        self.expect(TokenType.DEDENT)
        return statements

    # Expression parsing (precedence climbing)

    def parse_expression(self) -> Expression:
        """Parse expression (top level)"""
        return self.parse_logical()

    def parse_logical(self) -> Expression:
        """Parse logical operations: and, or"""
        left = self.parse_comparison()

        while self.match(TokenType.AND, TokenType.OR):
            op_token = self.advance()
            operator = op_token.value
            right = self.parse_comparison()
            left = Logical(left=left, operator=operator, right=right, line=op_token.line, column=op_token.column)

        return left

    def parse_comparison(self) -> Expression:
        """Parse comparison operations"""
        left = self.parse_term()

        while True:
            token = self.current_token()

            # Handle "no cap" (==)
            if self.match(TokenType.NO) and self.peek(1).type == TokenType.CAP:
                self.advance()  # no
                self.advance()  # cap
                right = self.parse_term()
                left = Comparison(left=left, operator='no cap', right=right, line=token.line, column=token.column)

            # Handle "cap" (!=)
            elif self.match(TokenType.CAP):
                self.advance()
                right = self.parse_term()
                left = Comparison(left=left, operator='cap', right=right, line=token.line, column=token.column)

            # Handle "lowkey <" and "lowkey <="
            elif self.match(TokenType.LOWKEY):
                self.advance()
                if self.match(TokenType.LESS_EQUAL):
                    self.advance()
                    right = self.parse_term()
                    left = Comparison(left=left, operator='lowkey <=', right=right, line=token.line, column=token.column)
                elif self.match(TokenType.LESS):
                    self.advance()
                    right = self.parse_term()
                    left = Comparison(left=left, operator='lowkey <', right=right, line=token.line, column=token.column)
                else:
                    # Just "lowkey" by itself is not a comparison
                    self.pos -= 1  # Back up
                    break

            # Handle "highkey >" and "highkey >="
            elif self.match(TokenType.HIGHKEY):
                self.advance()
                if self.match(TokenType.GREATER_EQUAL):
                    self.advance()
                    right = self.parse_term()
                    left = Comparison(left=left, operator='highkey >=', right=right, line=token.line, column=token.column)
                elif self.match(TokenType.GREATER):
                    self.advance()
                    right = self.parse_term()
                    left = Comparison(left=left, operator='highkey >', right=right, line=token.line, column=token.column)
                else:
                    # Just "highkey" by itself is not a comparison
                    self.pos -= 1  # Back up
                    break
            else:
                break

        return left

    def parse_term(self) -> Expression:
        """Parse addition and subtraction"""
        left = self.parse_factor()

        while self.match(TokenType.PLUS, TokenType.MINUS):
            op_token = self.advance()
            operator = op_token.value
            right = self.parse_factor()
            left = BinaryOp(left=left, operator=operator, right=right, line=op_token.line, column=op_token.column)

        return left

    def parse_factor(self) -> Expression:
        """Parse multiplication, division, modulo"""
        left = self.parse_unary()

        while self.match(TokenType.STAR, TokenType.SLASH, TokenType.PERCENT):
            op_token = self.advance()
            operator = op_token.value
            right = self.parse_unary()
            left = BinaryOp(left=left, operator=operator, right=right, line=op_token.line, column=op_token.column)

        return left

    def parse_unary(self) -> Expression:
        """Parse unary operations: nah (not), - (negative)"""
        if self.match(TokenType.NAH):
            op_token = self.advance()
            operand = self.parse_unary()
            return UnaryOp(operator='nah', operand=operand, line=op_token.line, column=op_token.column)

        if self.match(TokenType.MINUS):
            op_token = self.advance()
            operand = self.parse_unary()
            return UnaryOp(operator='-', operand=operand, line=op_token.line, column=op_token.column)

        return self.parse_power()

    def parse_power(self) -> Expression:
        """Parse exponentiation: ^"""
        left = self.parse_primary()

        if self.match(TokenType.CARET):
            op_token = self.advance()
            right = self.parse_power()  # Right associative
            return BinaryOp(left=left, operator='^', right=right, line=op_token.line, column=op_token.column)

        return left

    def parse_primary(self) -> Expression:
        """Parse primary expressions: literals, identifiers, function calls, parentheses"""
        token = self.current_token()

        # Numbers
        if self.match(TokenType.NUMBER):
            self.advance()
            return Literal(value=token.value, line=token.line, column=token.column)

        # Strings
        if self.match(TokenType.STRING):
            self.advance()
            return Literal(value=token.value, line=token.line, column=token.column)

        # Booleans
        if self.match(TokenType.BUSSIN):
            self.advance()
            return Literal(value=True, line=token.line, column=token.column)

        if self.match(TokenType.MID):
            self.advance()
            return Literal(value=False, line=token.line, column=token.column)

        # Input: vibe check "prompt"
        if self.match(TokenType.VIBE) and self.peek(1).type == TokenType.CHECK:
            self.advance()  # vibe
            self.advance()  # check
            prompt = self.parse_primary()
            return VibeCheck(prompt=prompt, is_lowkey=False, line=token.line, column=token.column)

        # Input: lowkey ask "prompt"
        if self.match(TokenType.LOWKEY) and self.peek(1).type == TokenType.ASK:
            self.advance()  # lowkey
            self.advance()  # ask
            prompt = self.parse_primary()
            return VibeCheck(prompt=prompt, is_lowkey=True, line=token.line, column=token.column)

        # Identifiers and function calls
        if self.match(TokenType.IDENTIFIER):
            name = token.value
            self.advance()

            # Check for function call
            if self.match(TokenType.LPAREN):
                self.advance()
                arguments = []
                if not self.match(TokenType.RPAREN):
                    arguments.append(self.parse_expression())
                    while self.match(TokenType.COMMA):
                        self.advance()
                        arguments.append(self.parse_expression())
                self.expect(TokenType.RPAREN)
                return FunctionCall(name=name, arguments=arguments, line=token.line, column=token.column)

            # Just an identifier
            return Identifier(name=name, line=token.line, column=token.column)

        # Parenthesized expression
        if self.match(TokenType.LPAREN):
            self.advance()
            expr = self.parse_expression()
            self.expect(TokenType.RPAREN)
            return expr

        # If we get here, unexpected token
        raise parse_error('expected_expression', token.line, token.column, after=token.value)
