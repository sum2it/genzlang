# Gen Z Lang - Complete Language Specification

**Version:** 0.1.0
**Last Updated:** December 2024

## Table of Contents

1. [Introduction](#introduction)
2. [Lexical Structure](#lexical-structure)
3. [Syntax and Grammar](#syntax-and-grammar)
4. [Type System](#type-system)
5. [Semantics](#semantics)
6. [Standard Library](#standard-library)
7. [Execution Model](#execution-model)
8. [Error Handling](#error-handling)

---

## 1. Introduction

Gen Z Lang is a dynamically-typed, interpreted programming language that uses Gen Z and Gen Alpha slang for keywords and operators. The language features:

- **Dynamic typing** with runtime type checking
- **First-class functions** with lexical closures
- **Imperative programming** with structured control flow
- **Python-style indentation** for block structure
- **Expression-oriented** design where most constructs return values

### Design Philosophy

1. **Expressiveness**: Code should read like natural Gen Z conversation
2. **Simplicity**: Minimize cognitive load with intuitive syntax
3. **Fun**: Programming should feel engaging and relatable
4. **Practicality**: Real functionality behind the slang

---

## 2. Lexical Structure

### 2.1 Character Set

Gen Z Lang source files must be UTF-8 encoded text files with the `.genz` extension.

### 2.2 Whitespace and Indentation

**Significant Whitespace:**
- **Indentation** defines block structure (like Python)
- Blocks must be indented with spaces (tabs converted to 4 spaces)
- All statements in a block must have the same indentation level
- Inconsistent indentation raises `LexerError`

**Insignificant Whitespace:**
- Spaces and tabs between tokens (except indentation)
- Blank lines (ignored)

### 2.3 Comments

**Single-line comments:**
```genz
ngl This is a comment
ngl Comments extend to end of line
```

**Multi-line comments:**
```genz
tea:
This is a multi-line comment
It can span multiple lines
:tea
```

### 2.4 Keywords

Gen Z Lang has the following reserved keywords:

| Keyword | Purpose | Example |
|---------|---------|---------|
| `rizz` | Variable declaration | `rizz x = 10` |
| `yeet` | Print statement | `yeet "hello"` |
| `fr fr` | Emphasized print | `fr fr "important"` |
| `vibe check` | Get user input | `vibe check "name?"` |
| `lowkey ask` | Get input (casual) | `lowkey ask "age?"` |
| `vibe?` | If condition | `vibe? x > 5:` |
| `no vibe?` | Else-if condition | `no vibe? x > 2:` |
| `dead` | Else clause | `dead:` |
| `keep slaying while` | While loop | `keep slaying while x < 10:` |
| `grind from` | For loop | `grind from i = 1 to 10:` |
| `in` | For-each iterator | `grind from x in list:` |
| `to` | Range loop | `grind from i = 1 to 10:` |
| `main character` | Function definition | `main character func():` |
| `send it` | Return statement | `send it value` |
| `no cap` | Equals (==) | `x no cap 5` |
| `cap` | Not equals (!=) | `x cap 5` |
| `lowkey` | Prefix for < or <= | `lowkey < 10` |
| `highkey` | Prefix for > or >= | `highkey > 10` |
| `bussin` | Boolean true | `rizz flag = bussin` |
| `mid` | Boolean false | `rizz flag = mid` |
| `dip` | Break from loop | `dip` |
| `skip it` | Continue loop | `skip it` |
| `and` | Logical AND | `x > 0 and x < 10` |
| `or` | Logical OR | `x < 0 or x > 10` |
| `nah` | Logical NOT | `nah flag` |

### 2.5 Identifiers

**Rules:**
- Start with letter (a-z, A-Z) or underscore (_)
- Followed by letters, digits (0-9), or underscores
- Case-sensitive
- Cannot be a keyword

**Examples:**
```genz
valid_name
userName
_private
count2
```

**Invalid:**
```genz
2count      ngl starts with digit
my-name     ngl contains hyphen
vibe?       ngl keyword
```

### 2.6 Literals

#### 2.6.1 Number Literals

**Integers:**
```genz
0
42
1000
```

**Floating-point:**
```genz
3.14
0.5
100.0
```

**Scientific notation:** Not currently supported

#### 2.6.2 String Literals

**Single or double quotes:**
```genz
"Hello, World!"
'Gen Z Lang'
```

**Escape sequences:**
- `\n` - Newline
- `\t` - Tab
- `\\` - Backslash
- `\"` - Double quote
- `\'` - Single quote

**Examples:**
```genz
"Line 1\nLine 2"
"She said \"no cap\""
'Path: C:\\Users\\folder'
```

**Multi-line strings:** Not currently supported (use `\n`)

#### 2.6.3 Boolean Literals

```genz
bussin    ngl true
mid       ngl false
```

### 2.7 Operators

#### Arithmetic Operators
| Operator | Operation | Example | Result |
|----------|-----------|---------|--------|
| `+` | Addition | `5 + 3` | `8` |
| `-` | Subtraction | `5 - 3` | `2` |
| `*` | Multiplication | `5 * 3` | `15` |
| `/` | Division | `5 / 2` | `2.5` |
| `%` | Modulo | `5 % 2` | `1` |
| `^` | Exponentiation | `2 ^ 3` | `8` |
| `-` | Unary negation | `-5` | `-5` |

#### Comparison Operators
| Operator | Meaning | Example |
|----------|---------|---------|
| `no cap` | Equal to (==) | `x no cap 5` |
| `cap` | Not equal (!=) | `x cap 5` |
| `lowkey <` | Less than | `x lowkey < 5` |
| `lowkey <=` | Less than or equal | `x lowkey <= 5` |
| `highkey >` | Greater than | `x highkey > 5` |
| `highkey >=` | Greater than or equal | `x highkey >= 5` |

#### Logical Operators
| Operator | Operation | Example |
|----------|-----------|---------|
| `and` | Logical AND | `x > 0 and x < 10` |
| `or` | Logical OR | `x < 0 or x > 10` |
| `nah` | Logical NOT | `nah flag` |

#### Assignment Operator
| Operator | Operation | Example |
|----------|-----------|---------|
| `=` | Assignment | `x = 10` |

### 2.8 Delimiters

| Delimiter | Purpose |
|-----------|---------|
| `(` `)` | Function calls, grouping expressions |
| `:` | Block start (after if/while/for/function) |
| `,` | Separate parameters/arguments |
| `NEWLINE` | Statement terminator |
| `INDENT` | Begin block |
| `DEDENT` | End block |

---

## 3. Syntax and Grammar

### 3.1 Formal Grammar (EBNF-style)

```ebnf
program        → statement* EOF

statement      → varDecl | assignment | printStmt | inputStmt
               | ifStmt | whileStmt | forStmt | funcDef
               | returnStmt | breakStmt | continueStmt | exprStmt

varDecl        → "rizz" IDENTIFIER "=" expression NEWLINE

assignment     → IDENTIFIER "=" expression NEWLINE

printStmt      → "yeet" expression NEWLINE
               | "fr" "fr" expression NEWLINE

ifStmt         → "vibe?" expression ":" block
                 ("no" "vibe?" expression ":" block)*
                 ("dead" ":" block)?

whileStmt      → "keep" "slaying" "while" expression ":" block

forStmt        → "grind" "from" IDENTIFIER "=" expression "to" expression ":" block
               | "grind" "from" IDENTIFIER "in" expression ":" block

funcDef        → "main" "character" IDENTIFIER "(" params? ")" ":" block

returnStmt     → "send" "it" expression? NEWLINE

breakStmt      → "dip" NEWLINE

continueStmt   → "skip" "it" NEWLINE

exprStmt       → expression NEWLINE

block          → INDENT statement+ DEDENT

params         → IDENTIFIER ("," IDENTIFIER)*

expression     → logical

logical        → comparison (("and" | "or") comparison)*

comparison     → term (compOp term)*

compOp         → "no" "cap" | "cap"
               | "lowkey" ("<" | "<=")
               | "highkey" (">" | ">=")

term           → factor (("+" | "-") factor)*

factor         → unary (("*" | "/" | "%") unary)*

unary          → ("nah" | "-")? power

power          → primary ("^" primary)*

primary        → NUMBER | STRING | "bussin" | "mid"
               | IDENTIFIER ("(" arguments? ")")?
               | "vibe" "check" expression
               | "lowkey" "ask" expression
               | "(" expression ")"

arguments      → expression ("," expression)*
```

### 3.2 Operator Precedence (Highest to Lowest)

1. **Primary**: Literals, identifiers, function calls, parentheses
2. **Power**: `^` (right-associative)
3. **Unary**: `-`, `nah`
4. **Factor**: `*`, `/`, `%`
5. **Term**: `+`, `-`
6. **Comparison**: `no cap`, `cap`, `lowkey <`, `lowkey <=`, `highkey >`, `highkey >=`
7. **Logical**: `and`, `or`

### 3.3 Associativity

- Most operators are **left-associative**: `a + b + c` → `(a + b) + c`
- Power is **right-associative**: `2 ^ 3 ^ 2` → `2 ^ (3 ^ 2)` = `512`

---

## 4. Type System

### 4.1 Overview

Gen Z Lang is **dynamically typed**:
- Variables do not have declared types
- Types are associated with values at runtime
- Type checking occurs during execution
- Automatic type coercion in some contexts

### 4.2 Built-in Types

#### 4.2.1 Number (int, float)

**Integer:**
```genz
rizz count = 42
rizz negative = -10
```

**Float:**
```genz
rizz pi = 3.14159
rizz ratio = 0.5
```

**Operations:**
- Arithmetic: `+`, `-`, `*`, `/`, `%`, `^`
- Comparison: All comparison operators
- Type coercion: `int` + `int` → `int`, any operation with `float` → `float`

#### 4.2.2 String (str)

**Creation:**
```genz
rizz name = "Alice"
rizz message = 'Hello, World!'
```

**Operations:**
- Concatenation: `"Hello" + " " + "World"` → `"Hello World"`
- String + any type: Converts other type to string
- Comparison: All comparison operators (lexicographic)
- Length: `ick(string)` returns length

#### 4.2.3 Boolean (bool)

**Values:**
```genz
rizz is_valid = bussin    ngl true
rizz is_error = mid       ngl false
```

**Operations:**
- Logical: `and`, `or`, `nah`
- Comparison: `no cap`, `cap`

**Truthiness:**
- `bussin` (true) → truthy
- `mid` (false) → falsy
- `0`, `0.0` → falsy
- Any non-zero number → truthy
- Empty string `""` → falsy
- Non-empty string → truthy
- `None` (from functions) → falsy

#### 4.2.4 Function

**User-defined functions:**
```genz
main character greet(name):
  yeet "Hello, "
  yeet name
```

**Properties:**
- First-class values (can be assigned to variables)
- Can be passed as arguments
- Can be returned from functions
- Create closures over enclosing scope

**Built-in functions:** See section 6

### 4.3 Type Conversions

**Explicit conversions:**
```genz
rizz num_str = "42"
rizz num = glow_up(num_str)      ngl Convert to int
rizz text = vibe_shift(num)      ngl Convert to string
rizz decimal = energy(num_str)   ngl Convert to float
```

**Implicit conversions:**
- String concatenation: `"Value: " + 42` → `"Value: 42"`
- Division always returns float: `5 / 2` → `2.5`

---

## 5. Semantics

### 5.1 Variables

#### Declaration
```genz
rizz variable_name = value
```
- Creates new variable in current scope
- Initializes with given value
- Can shadow variables in outer scopes

#### Assignment
```genz
variable_name = new_value
```
- Updates existing variable
- Searches up scope chain
- Raises error if variable not declared

#### Scope Rules
1. **Global scope**: Top-level variables
2. **Function scope**: Function parameters and local variables
3. **Block scope**: Loop variables are scoped to the loop
4. **Lexical scoping**: Inner scopes can access outer scope variables
5. **No hoisting**: Variables must be declared before use

**Example:**
```genz
rizz global_var = 100

main character outer():
  rizz outer_var = 50

  main character inner():
    rizz inner_var = 25
    yeet global_var    ngl Can access global: 100
    yeet outer_var     ngl Can access outer: 50
    yeet inner_var     ngl Can access own: 25

  inner()
```

### 5.2 Control Flow

#### If-Elif-Else

```genz
vibe? condition1:
  ngl Execute if condition1 is truthy
no vibe? condition2:
  ngl Execute if condition1 is falsy and condition2 is truthy
dead:
  ngl Execute if all conditions are falsy
```

**Evaluation:**
- Conditions evaluated in order
- First truthy condition's block executes
- Remaining conditions not evaluated (short-circuit)
- `dead` block executes if no condition is truthy

#### While Loops

```genz
keep slaying while condition:
  ngl Loop body
  ngl Executed while condition is truthy
```

**Semantics:**
1. Evaluate condition
2. If falsy, exit loop
3. If truthy, execute body
4. Repeat from step 1

**Control flow:**
- `dip`: Exit loop immediately
- `skip it`: Skip to next iteration

#### For Loops

**Range-based:**
```genz
grind from i = start to end:
  ngl i goes from start to end (inclusive)
```

**For-each:**
```genz
grind from item in iterable:
  ngl Iterate over each item
```

**Semantics:**
- Loop variable automatically declared
- Range loops include both start and end values
- For-each loops iterate over strings (characters) or any iterable

### 5.3 Functions

#### Definition

```genz
main character function_name(param1, param2):
  ngl Function body
  send it return_value
```

**Properties:**
- Functions are first-class values
- Stored in variables like any other value
- Create closures over lexical scope

#### Calling

```genz
result = function_name(arg1, arg2)
```

**Call semantics:**
1. Evaluate all arguments left-to-right
2. Create new scope with function's closure as parent
3. Bind parameters to argument values
4. Execute function body
5. Return value (or `None` if no return)

#### Return Values

```genz
main character add(a, b):
  send it a + b    ngl Returns sum

main character no_return():
  yeet "No return"  ngl Implicitly returns None
```

#### Closures

```genz
main character make_counter():
  rizz count = 0

  main character increment():
    count = count + 1
    send it count

  send it increment

rizz counter = make_counter()
yeet counter()  ngl 1
yeet counter()  ngl 2
```

**Closure semantics:**
- Inner functions capture variables from enclosing scope
- Captured variables remain accessible after outer function returns
- Multiple closures can share same captured variables

### 5.4 Expression Evaluation

#### Order of Evaluation

1. **Arguments**: Left-to-right
2. **Binary operators**: Left-to-right (except power)
3. **Short-circuit**: Logical operators stop early

**Example:**
```genz
rizz x = func1() + func2() * func3()
ngl Order: func1(), func2(), func3(), multiply, then add
```

#### Short-circuit Evaluation

**AND operator:**
```genz
vibe? expensive_check() and another_check():
  ngl another_check() only runs if expensive_check() is truthy
```

**OR operator:**
```genz
vibe? quick_check() or slow_check():
  ngl slow_check() only runs if quick_check() is falsy
```

---

## 6. Standard Library

### 6.1 Built-in Functions

#### Type Conversions

**`glow_up(value)` → int**
- Converts value to integer
- Strings: Parses decimal integer
- Floats: Truncates to integer
- Raises error if conversion fails

```genz
rizz num = glow_up("42")      ngl 42
rizz rounded = glow_up(3.9)   ngl 3
```

**`vibe_shift(value)` → str**
- Converts value to string representation

```genz
rizz text = vibe_shift(42)       ngl "42"
rizz bool_str = vibe_shift(bussin) ngl "True"
```

**`energy(value)` → float**
- Converts value to floating-point number

```genz
rizz decimal = energy("3.14")    ngl 3.14
rizz float_num = energy(42)      ngl 42.0
```

#### Utility Functions

**`ick(value)` → int**
- Returns length of string or iterable
- Raises error for non-iterable types

```genz
rizz len = ick("hello")    ngl 5
```

**`slay_time()` → int**
- Returns current Unix timestamp (seconds since epoch)

```genz
rizz now = slay_time()     ngl e.g., 1703001234
```

**`random_vibe()` → float**
- Returns random float between 0.0 and 1.0

```genz
rizz rand = random_vibe()  ngl e.g., 0.7834521
```

### 6.2 Input/Output

**Output:**
```genz
yeet expression           ngl Print value
fr fr expression         ngl Print with emphasis (prefixed with ">>>")
```

**Input:**
```genz
rizz input = vibe check "Prompt: "      ngl Get user input
rizz casual = lowkey ask "Question: "   ngl Same as vibe check
```

---

## 7. Execution Model

### 7.1 Program Execution

1. **Lexical Analysis**: Source code → Tokens
2. **Syntax Analysis**: Tokens → AST (Abstract Syntax Tree)
3. **Interpretation**: Walk AST and execute

### 7.2 Runtime Environment

**Global Environment:**
- Created at program start
- Contains built-in functions
- Stores top-level variables

**Function Environments:**
- Created for each function call
- Parent is function's closure (where defined)
- Contains parameters and local variables

**Stack:**
- Call stack tracks function calls
- Stack overflow from infinite recursion
- No explicit stack manipulation

### 7.3 Error Propagation

**Error types:**
1. **LexerError**: Invalid tokens
2. **ParseError**: Syntax errors
3. **RuntimeError**: Execution errors (undefined variables, division by zero)
4. **TypeError**: Type mismatches

**Handling:**
- Errors immediately halt execution
- Error message includes line/column if available
- No try-catch mechanism (future enhancement)

---

## 8. Error Handling

### 8.1 Error Messages

All errors use Gen Z slang for relatability:

**Lexer errors:**
- `"Bruh, what even is this character '@'?"`
- `"Yikes, string never ends fam (missing closing quote)"`
- `"Oof, that number format is giving ick"`

**Parser errors:**
- `"Sheesh, expected ':' after condition"`
- `"No cap, you forgot to close that parenthesis"`
- `"Bruh, you can't use 'send it' outside a function"`

**Runtime errors:**
- `"No cap, variable 'x' doesn't exist fam"`
- `"That's not the vibe - can't divide by zero"`
- `"Yikes, function 'foo' not defined bestie"`

### 8.2 Common Errors

#### Undefined Variable
```genz
yeet undefined_var
ngl Error: No cap, variable 'undefined_var' doesn't exist fam
```

#### Type Mismatch
```genz
rizz x = "hello"
rizz y = x / 2
ngl Error: Type mismatch giving major ick
```

#### Function Call Errors
```genz
main character greet(name):
  yeet "Hello, " + name

greet()  ngl Too few arguments
greet("Alice", "Bob")  ngl Too many arguments
```

#### Scope Errors
```genz
main character test():
  rizz local = 10

yeet local  ngl Error: 'local' doesn't exist in global scope
```

---

## 9. Advanced Topics

### 9.1 Recursive Functions

```genz
main character factorial(n):
  vibe? n lowkey <= 1:
    send it 1
  send it n * factorial(n - 1)

yeet factorial(5)  ngl 120
```

### 9.2 Higher-Order Functions

Functions that accept or return other functions:

```genz
main character apply_twice(func, value):
  send it func(func(value))

main character double(x):
  send it x * 2

yeet apply_twice(double, 5)  ngl 20
```

### 9.3 Anonymous Functions via Closures

While Gen Z Lang lacks lambda syntax, closures provide similar functionality:

```genz
main character make_adder(n):
  main character adder(x):
    send it x + n
  send it adder

rizz add5 = make_adder(5)
yeet add5(10)  ngl 15
```

### 9.4 State Machines

```genz
main character create_fsm():
  rizz state = "idle"

  main character transition(event):
    vibe? state no cap "idle" and event no cap "start":
      state = "running"
    no vibe? state no cap "running" and event no cap "pause":
      state = "paused"
    no vibe? state no cap "paused" and event no cap "resume":
      state = "running"
    no vibe? state no cap "running" and event no cap "stop":
      state = "idle"

    send it state

  send it transition

rizz fsm = create_fsm()
yeet fsm("start")   ngl "running"
yeet fsm("pause")   ngl "paused"
yeet fsm("resume")  ngl "running"
```

---

## 10. Limitations and Future Enhancements

### Current Limitations

1. **No exception handling**: Errors halt execution
2. **No classes/objects**: Only functions and primitives
3. **No modules/imports**: Single-file programs
4. **No list/array literals**: Must use workarounds
5. **No dictionary/map type**: Limited data structures
6. **No lambda expressions**: Must define functions explicitly
7. **No async/await**: Synchronous execution only
8. **Limited standard library**: Basic functions only

### Planned Enhancements

1. **Data structures**: Native lists and dictionaries
2. **Module system**: Import/export functionality
3. **Exception handling**: try-catch-finally
4. **Classes and OOP**: Object-oriented programming support
5. **Lambda expressions**: Anonymous functions
6. **String interpolation**: Embedded expressions in strings
7. **File I/O**: Read/write files
8. **Network operations**: HTTP requests, sockets
9. **Regular expressions**: Pattern matching
10. **Decorators**: Function wrappers

---

## 11. Best Practices

### 11.1 Naming Conventions

**Variables and functions:**
- Use `snake_case` for multi-word names
- Be descriptive but concise
- Avoid single letters except for loop counters

```genz
rizz user_count = 0
rizz max_retries = 3

main character calculate_total(items):
  ngl Good function name
```

### 11.2 Code Organization

**Structure:**
1. Comments explaining purpose
2. Function definitions
3. Main program logic

```genz
ngl Calculate and display user statistics

main character get_average(numbers):
  ngl Helper function
  send it total / count

main character main():
  ngl Main program
  rizz scores = ...
  yeet get_average(scores)

main()
```

### 11.3 Error Prevention

**Initialize variables:**
```genz
rizz count = 0    ngl Good
ngl count = count + 1  would fail without initialization
```

**Check inputs:**
```genz
main character divide(a, b):
  vibe? b no cap 0:
    yeet "Error: cannot divide by zero"
    send it 0
  send it a / b
```

### 11.4 Performance Tips

**Avoid repeated calculations:**
```genz
ngl Bad
grind from i = 0 to 100:
  yeet expensive_function()

ngl Good
rizz result = expensive_function()
grind from i = 0 to 100:
  yeet result
```

**Use appropriate loops:**
```genz
ngl For known iterations, use range loops
grind from i = 0 to 10:
  yeet i

ngl For unknown iterations, use while loops
keep slaying while user_wants_to_continue():
  ngl Process
```

---

## 12. Complete Example Programs

### 12.1 Calculator Program

```genz
ngl Simple calculator with multiple operations

main character add(a, b):
  send it a + b

main character subtract(a, b):
  send it a - b

main character multiply(a, b):
  send it a * b

main character divide(a, b):
  vibe? b no cap 0:
    yeet "Error: Division by zero"
    send it 0
  send it a / b

main character calculator():
  yeet "=== Gen Z Calculator ==="

  rizz num1_str = vibe check "Enter first number: "
  rizz num2_str = vibe check "Enter second number: "
  rizz op = vibe check "Enter operation (+, -, *, /): "

  rizz num1 = energy(num1_str)
  rizz num2 = energy(num2_str)

  rizz result = 0

  vibe? op no cap "+":
    result = add(num1, num2)
  no vibe? op no cap "-":
    result = subtract(num1, num2)
  no vibe? op no cap "*":
    result = multiply(num1, num2)
  no vibe? op no cap "/":
    result = divide(num1, num2)
  dead:
    yeet "Unknown operation"
    send it mid

  yeet "Result: "
  yeet result
  send it bussin

calculator()
```

### 12.2 Prime Number Checker

```genz
ngl Check if a number is prime

main character is_prime(n):
  vibe? n lowkey <= 1:
    send it mid

  vibe? n lowkey <= 3:
    send it bussin

  vibe? n % 2 no cap 0:
    send it mid

  rizz i = 3
  keep slaying while i * i lowkey <= n:
    vibe? n % i no cap 0:
      send it mid
    i = i + 2

  send it bussin

main character find_primes(limit):
  yeet "Prime numbers up to "
  yeet limit
  yeet ":"

  grind from num = 2 to limit:
    vibe? is_prime(num):
      yeet num

find_primes(50)
```

### 12.3 Text Analysis

```genz
ngl Analyze text input

main character count_words(text):
  rizz count = 0
  rizz in_word = mid

  grind from i = 0 to ick(text) - 1:
    ngl Simple word counting logic
    count = count + 1

  send it count

main character analyze_text():
  yeet "=== Text Analyzer ==="
  rizz text = vibe check "Enter text: "

  rizz length = ick(text)
  rizz word_count = count_words(text)

  yeet "Characters: "
  yeet length
  yeet "Words: "
  yeet word_count

analyze_text()
```

---

## Appendix A: Keyword Reference

Complete alphabetical list of all keywords and their meanings:

| Keyword | Type | Meaning | Gen Z Origin |
|---------|------|---------|--------------|
| `and` | Logical | Logical AND | Standard |
| `bussin` | Literal | True | "Really good" |
| `cap` | Operator | Not equal (!=) | "Lie" |
| `dead` | Control | Else clause | "Done/over" |
| `dip` | Control | Break | "Leave" |
| `fr fr` | Output | Emphasized print | "For real for real" |
| `grind from` | Control | For loop | "Work hard" |
| `highkey` | Operator | Greater than prefix | "Definitely/obviously" |
| `in` | Control | For-each iterator | Standard |
| `keep slaying while` | Control | While loop | "Keep succeeding" |
| `lowkey` | Operator | Less than prefix | "Sort of/kind of" |
| `lowkey ask` | Input | Get input | "Casually ask" |
| `main character` | Function | Function definition | "Important person/protagonist" |
| `mid` | Literal | False | "Mediocre" |
| `nah` | Operator | Logical NOT | "No" |
| `ngl` | Comment | Single-line comment | "Not gonna lie" |
| `no cap` | Operator | Equal (==) | "No lie/truth" |
| `no vibe?` | Control | Else-if | "No feeling?" |
| `or` | Logical | Logical OR | Standard |
| `rizz` | Declaration | Variable declaration | "Charisma" |
| `send it` | Control | Return statement | "Give it/send" |
| `skip it` | Control | Continue | "Skip" |
| `tea` | Comment | Multi-line comment | "Gossip/information" |
| `to` | Control | Range loop | Standard |
| `vibe?` | Control | If statement | "Feeling?" |
| `vibe check` | Input | Get input | "Check the feeling" |
| `yeet` | Output | Print | "Throw" |

---

## Appendix B: Grammar Summary

Quick reference for Gen Z Lang grammar:

```
Variable:      rizz name = value
Assignment:    name = value
Print:         yeet value
Input:         rizz x = vibe check "prompt"
If:            vibe? condition: ... dead: ...
While:         keep slaying while condition: ...
For (range):   grind from i = start to end: ...
For (each):    grind from x in iterable: ...
Function:      main character name(params): ...
Return:        send it value
Comment:       ngl text
```

---

This specification provides complete documentation for building complex software in Gen Z Lang. It covers lexical structure, syntax, semantics, type system, and advanced patterns.
