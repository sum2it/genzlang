"""
Environment for variable and function scope management in Gen Z Lang
"""

from typing import Any, Dict, Optional
from .errors import runtime_error


class Environment:
    """Manages variable scopes with parent chain for nested scopes"""

    def __init__(self, parent: Optional['Environment'] = None):
        self.parent = parent
        self.variables: Dict[str, Any] = {}

    def define(self, name: str, value: Any):
        """Define a new variable in the current scope"""
        self.variables[name] = value

    def get(self, name: str, line: int = None, column: int = None) -> Any:
        """Get variable value, searching up the scope chain"""
        if name in self.variables:
            return self.variables[name]

        if self.parent:
            return self.parent.get(name, line, column)

        # Variable not found
        raise runtime_error('undefined_variable', line, column, name=name)

    def set(self, name: str, value: Any, line: int = None, column: int = None):
        """Set existing variable value, searching up the scope chain"""
        if name in self.variables:
            self.variables[name] = value
            return

        if self.parent:
            self.parent.set(name, value, line, column)
            return

        # Variable not found
        raise runtime_error('undefined_variable', line, column, name=name)

    def exists(self, name: str) -> bool:
        """Check if variable exists in any scope"""
        if name in self.variables:
            return True

        if self.parent:
            return self.parent.exists(name)

        return False
