"""
Interpreter for Gen Z Lang
Executes the Abstract Syntax Tree
"""

from typing import Any, List
from .ast_nodes import *
from .environment import Environment
from .errors import (
    runtime_error, type_error, ReturnValue, BreakException, ContinueException
)
from .builtins import BUILTINS


class Function:
    """Represents a user-defined function"""

    def __init__(self, name: str, params: List[str], body: List[Statement], closure: Environment):
        self.name = name
        self.params = params
        self.body = body
        self.closure = closure  # Lexical scope where function was defined


class Interpreter:
    """Tree-walking interpreter for Gen Z Lang"""

    def __init__(self):
        self.global_env = Environment()
        self.current_env = self.global_env

        # Register built-in functions
        for name, func in BUILTINS.items():
            self.global_env.define(name, func)

    def interpret(self, program: Program):
        """Execute the entire program"""
        try:
            for statement in program.statements:
                self.execute_statement(statement)
        except ReturnValue:
            # Return outside function should be caught by parser, but just in case
            raise runtime_error('return_outside_function', None, None)

    def execute_statement(self, stmt: Statement):
        """Execute a single statement"""
        if isinstance(stmt, VarDeclaration):
            self.execute_var_declaration(stmt)
        elif isinstance(stmt, Assignment):
            self.execute_assignment(stmt)
        elif isinstance(stmt, YeetStatement):
            self.execute_yeet(stmt)
        elif isinstance(stmt, FrFrStatement):
            self.execute_fr_fr(stmt)
        elif isinstance(stmt, IfStatement):
            self.execute_if(stmt)
        elif isinstance(stmt, WhileLoop):
            self.execute_while(stmt)
        elif isinstance(stmt, ForLoop):
            self.execute_for(stmt)
        elif isinstance(stmt, FunctionDef):
            self.execute_function_def(stmt)
        elif isinstance(stmt, ReturnStatement):
            self.execute_return(stmt)
        elif isinstance(stmt, BreakStatement):
            raise BreakException()
        elif isinstance(stmt, ContinueStatement):
            raise ContinueException()
        elif isinstance(stmt, ExpressionStatement):
            self.evaluate_expression(stmt.expression)
        else:
            raise runtime_error('invalid_syntax', stmt.line, stmt.column)

    def execute_var_declaration(self, stmt: VarDeclaration):
        """Execute variable declaration: rizz x = 5"""
        value = self.evaluate_expression(stmt.value)
        self.current_env.define(stmt.name, value)

    def execute_assignment(self, stmt: Assignment):
        """Execute assignment: x = 10"""
        value = self.evaluate_expression(stmt.value)
        self.current_env.set(stmt.name, value, stmt.line, stmt.column)

    def execute_yeet(self, stmt: YeetStatement):
        """Execute print statement: yeet x"""
        value = self.evaluate_expression(stmt.expression)
        print(value)

    def execute_fr_fr(self, stmt: FrFrStatement):
        """Execute emphasized print: fr fr "message" """
        value = self.evaluate_expression(stmt.expression)
        # Could add emphasis like "‼️ {value} ‼️" but keeping it simple
        print(f">>> {value}")

    def execute_if(self, stmt: IfStatement):
        """Execute if statement"""
        condition = self.evaluate_expression(stmt.condition)

        if self.is_truthy(condition):
            for s in stmt.then_block:
                self.execute_statement(s)
        else:
            # Check elif conditions
            executed = False
            for elif_condition, elif_body in stmt.elif_blocks:
                if self.is_truthy(self.evaluate_expression(elif_condition)):
                    for s in elif_body:
                        self.execute_statement(s)
                    executed = True
                    break

            # Execute else block if no elif was executed
            if not executed and stmt.else_block:
                for s in stmt.else_block:
                    self.execute_statement(s)

    def execute_while(self, stmt: WhileLoop):
        """Execute while loop: keep slaying while condition:"""
        try:
            while self.is_truthy(self.evaluate_expression(stmt.condition)):
                try:
                    for s in stmt.body:
                        self.execute_statement(s)
                except ContinueException:
                    continue
        except BreakException:
            pass

    def execute_for(self, stmt: ForLoop):
        """Execute for loop"""
        try:
            if stmt.is_range:
                # Range-based loop: grind from i = 0 to 10:
                start = self.evaluate_expression(stmt.start)
                end = self.evaluate_expression(stmt.end)

                # Type check
                if not isinstance(start, (int, float)) or not isinstance(end, (int, float)):
                    raise type_error('type_mismatch', stmt.line, stmt.column,
                                     message="range bounds must be numbers")

                start = int(start)
                end = int(end)

                for i in range(start, end + 1):
                    self.current_env.define(stmt.variable, i)
                    try:
                        for s in stmt.body:
                            self.execute_statement(s)
                    except ContinueException:
                        continue
            else:
                # For-each loop: grind from x in iterable:
                iterable = self.evaluate_expression(stmt.iterable)

                # Check if iterable
                if not hasattr(iterable, '__iter__'):
                    raise type_error('not_iterable', stmt.line, stmt.column,
                                     type=type(iterable).__name__)

                for item in iterable:
                    self.current_env.define(stmt.variable, item)
                    try:
                        for s in stmt.body:
                            self.execute_statement(s)
                    except ContinueException:
                        continue
        except BreakException:
            pass

    def execute_function_def(self, stmt: FunctionDef):
        """Execute function definition: main character name(params):"""
        # Create function object with current environment as closure
        func = Function(stmt.name, stmt.params, stmt.body, self.current_env)
        self.current_env.define(stmt.name, func)

    def execute_return(self, stmt: ReturnStatement):
        """Execute return statement: send it value"""
        value = None
        if stmt.value:
            value = self.evaluate_expression(stmt.value)
        raise ReturnValue(value)

    def evaluate_expression(self, expr: Expression) -> Any:
        """Evaluate an expression and return its value"""
        if isinstance(expr, Literal):
            return expr.value

        elif isinstance(expr, Identifier):
            return self.current_env.get(expr.name, expr.line, expr.column)

        elif isinstance(expr, BinaryOp):
            return self.evaluate_binary_op(expr)

        elif isinstance(expr, UnaryOp):
            return self.evaluate_unary_op(expr)

        elif isinstance(expr, Comparison):
            return self.evaluate_comparison(expr)

        elif isinstance(expr, Logical):
            return self.evaluate_logical(expr)

        elif isinstance(expr, FunctionCall):
            return self.evaluate_function_call(expr)

        elif isinstance(expr, VibeCheck):
            return self.evaluate_vibe_check(expr)

        else:
            raise runtime_error('invalid_syntax', expr.line, expr.column)

    def evaluate_binary_op(self, expr: BinaryOp) -> Any:
        """Evaluate binary operation"""
        left = self.evaluate_expression(expr.left)
        right = self.evaluate_expression(expr.right)

        if expr.operator == '+':
            if isinstance(left, str) or isinstance(right, str):
                return str(left) + str(right)
            return left + right
        elif expr.operator == '-':
            return left - right
        elif expr.operator == '*':
            return left * right
        elif expr.operator == '/':
            if right == 0:
                raise runtime_error('division_by_zero', expr.line, expr.column)
            return left / right
        elif expr.operator == '%':
            return left % right
        elif expr.operator == '^':
            return left ** right
        else:
            raise runtime_error('invalid_operand', expr.line, expr.column,
                                op=expr.operator, type=type(left).__name__)

    def evaluate_unary_op(self, expr: UnaryOp) -> Any:
        """Evaluate unary operation"""
        operand = self.evaluate_expression(expr.operand)

        if expr.operator == 'nah':
            return not self.is_truthy(operand)
        elif expr.operator == '-':
            return -operand
        else:
            raise runtime_error('invalid_operand', expr.line, expr.column,
                                op=expr.operator, type=type(operand).__name__)

    def evaluate_comparison(self, expr: Comparison) -> bool:
        """Evaluate comparison operation"""
        left = self.evaluate_expression(expr.left)
        right = self.evaluate_expression(expr.right)

        if expr.operator == 'no cap':  # ==
            return left == right
        elif expr.operator == 'cap':  # !=
            return left != right
        elif expr.operator == 'lowkey <':  # <
            return left < right
        elif expr.operator == 'lowkey <=':  # <=
            return left <= right
        elif expr.operator == 'highkey >':  # >
            return left > right
        elif expr.operator == 'highkey >=':  # >=
            return left >= right
        else:
            raise runtime_error('invalid_operand', expr.line, expr.column,
                                op=expr.operator, type=type(left).__name__)

    def evaluate_logical(self, expr: Logical) -> Any:
        """Evaluate logical operation with short-circuit"""
        left = self.evaluate_expression(expr.left)

        if expr.operator == 'and':
            if not self.is_truthy(left):
                return left
            return self.evaluate_expression(expr.right)
        elif expr.operator == 'or':
            if self.is_truthy(left):
                return left
            return self.evaluate_expression(expr.right)
        else:
            raise runtime_error('invalid_operand', expr.line, expr.column,
                                op=expr.operator, type=type(left).__name__)

    def evaluate_function_call(self, expr: FunctionCall) -> Any:
        """Evaluate function call"""
        func = self.current_env.get(expr.name, expr.line, expr.column)

        # Evaluate arguments
        args = [self.evaluate_expression(arg) for arg in expr.arguments]

        # Check if it's a built-in function
        if callable(func) and not isinstance(func, Function):
            try:
                return func(*args)
            except Exception as e:
                raise runtime_error('type_mismatch', expr.line, expr.column,
                                    message=str(e))

        # Check if it's a user-defined function
        if not isinstance(func, Function):
            raise runtime_error('not_callable', expr.line, expr.column, name=expr.name)

        # Check argument count
        if len(args) != len(func.params):
            raise runtime_error('wrong_arg_count', expr.line, expr.column,
                                name=expr.name, expected=len(func.params), got=len(args))

        # Create new environment for function execution
        func_env = Environment(parent=func.closure)

        # Bind parameters to arguments
        for param, arg in zip(func.params, args):
            func_env.define(param, arg)

        # Execute function body
        old_env = self.current_env
        self.current_env = func_env

        try:
            for stmt in func.body:
                self.execute_statement(stmt)
            # If no return statement, return None
            return None
        except ReturnValue as ret:
            return ret.value
        finally:
            self.current_env = old_env

    def evaluate_vibe_check(self, expr: VibeCheck) -> str:
        """Evaluate input expression"""
        prompt = self.evaluate_expression(expr.prompt)
        return input(str(prompt))

    def is_truthy(self, value: Any) -> bool:
        """Determine if a value is truthy"""
        if isinstance(value, bool):
            return value
        if value is None:
            return False
        if isinstance(value, (int, float)):
            return value != 0
        if isinstance(value, str):
            return len(value) > 0
        return True
