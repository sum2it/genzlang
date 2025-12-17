"""
Abstract Syntax Tree node definitions for Gen Z Lang
"""

from dataclasses import dataclass
from typing import Any, List, Optional


@dataclass
class ASTNode:
    """Base class for all AST nodes"""
    line: int
    column: int


# ============= Program =============

@dataclass
class Program(ASTNode):
    """Root node containing list of statements"""
    statements: List['Statement']


# ============= Statements =============

@dataclass
class Statement(ASTNode):
    """Base class for all statements"""
    pass


@dataclass
class VarDeclaration(Statement):
    """Variable declaration: rizz x = 5"""
    name: str
    value: 'Expression'


@dataclass
class Assignment(Statement):
    """Variable assignment: x = 10"""
    name: str
    value: 'Expression'


@dataclass
class YeetStatement(Statement):
    """Print statement: yeet x"""
    expression: 'Expression'


@dataclass
class FrFrStatement(Statement):
    """Emphasized print: fr fr "message" """
    expression: 'Expression'


@dataclass
class IfStatement(Statement):
    """
    Conditional statement:
    vibe? condition:
        body
    no vibe?:
        else_if_body
    dead:
        else_body
    """
    condition: 'Expression'
    then_block: List[Statement]
    elif_blocks: List[tuple['Expression', List[Statement]]]  # List of (condition, body) pairs
    else_block: Optional[List[Statement]]


@dataclass
class WhileLoop(Statement):
    """While loop: keep slaying while condition:"""
    condition: 'Expression'
    body: List[Statement]


@dataclass
class ForLoop(Statement):
    """
    For loop:
    - grind from x in iterable:
    - grind from i = 0 to 10:
    """
    variable: str
    iterable: Optional['Expression']  # For "in" loops
    start: Optional['Expression']  # For range loops
    end: Optional['Expression']  # For range loops
    body: List[Statement]
    is_range: bool  # True for "to" loops, False for "in" loops


@dataclass
class FunctionDef(Statement):
    """Function definition: main character name(params):"""
    name: str
    params: List[str]
    body: List[Statement]


@dataclass
class ReturnStatement(Statement):
    """Return statement: send it value"""
    value: Optional['Expression']


@dataclass
class BreakStatement(Statement):
    """Break statement: dip"""
    pass


@dataclass
class ContinueStatement(Statement):
    """Continue statement: skip it"""
    pass


@dataclass
class ExpressionStatement(Statement):
    """Expression as statement"""
    expression: 'Expression'


# ============= Expressions =============

@dataclass
class Expression(ASTNode):
    """Base class for all expressions"""
    pass


@dataclass
class BinaryOp(Expression):
    """Binary operation: left op right"""
    left: Expression
    operator: str  # +, -, *, /, %, ^
    right: Expression


@dataclass
class UnaryOp(Expression):
    """Unary operation: op operand"""
    operator: str  # nah (not), - (negative)
    operand: Expression


@dataclass
class Comparison(Expression):
    """Comparison operation: left op right"""
    left: Expression
    operator: str  # no cap (==), cap (!=), lowkey < (<), highkey > (>), lowkey <= (<=), highkey >= (>=)
    right: Expression


@dataclass
class Logical(Expression):
    """Logical operation: left op right"""
    left: Expression
    operator: str  # and, or
    right: Expression


@dataclass
class FunctionCall(Expression):
    """Function call: name(args)"""
    name: str
    arguments: List[Expression]


@dataclass
class Identifier(Expression):
    """Variable reference"""
    name: str


@dataclass
class Literal(Expression):
    """Literal value: number, string, boolean"""
    value: Any  # int, float, str, bool


@dataclass
class VibeCheck(Expression):
    """
    Input expression:
    - vibe check "prompt"
    - lowkey ask "prompt"
    """
    prompt: Expression
    is_lowkey: bool  # True for "lowkey ask", False for "vibe check"
