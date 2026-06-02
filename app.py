"""
╔══════════════════════════════════════════════════════════════════╗
║         EduBot — Rule-Based AI Chatbot Using Python + Flask      ║
║  Department of Computer Science, PDUAM, Dalgaon, Assam           ║
║  Group A | FYUGP B.Sc Computer Science | 6th Semester            ║
║  Project Coordinator: Azgar Ali                                  ║
╚══════════════════════════════════════════════════════════════════╝

HOW TO RUN:
  1. pip install flask
  2. python app.py
  3. Open http://127.0.0.1:5000 in your browser
"""

import re
import random
import os
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)


# ═══════════════════════════════════════════════════════════════════
#  RULE BASE
# ═══════════════════════════════════════════════════════════════════

RULES = [

    # ── Greetings ──────────────────────────────────────────────────
    {
        "patterns": [
            r"\b(hi|hello|hey|howdy|greetings)\b",
            r"\bgood\s*(morning|evening|afternoon)\b",
        ],
        "responses": [
            "Hello! I am EduBot, your CS academic assistant.\n"
            "Ask me about Python, DBMS, OS, Networks, Compiler Design, or AI!",
            "Hi there! Ready to help. What CS topic can I assist you with?",
            "Hey! Welcome to EduBot. Type 'help' to see all topics.",
        ],
    },

    # ── Farewell ───────────────────────────────────────────────────
    {
        "patterns": [r"\b(bye|goodbye|exit|quit|see\s*you|farewell|take\s*care)\b"],
        "responses": [
            "Goodbye! Keep coding and stay curious.",
            "See you! Remember: every expert was once a beginner. Bye!",
            "Farewell! Good luck with your studies. Come back anytime!",
        ],
    },

    # ── Thanks ─────────────────────────────────────────────────────
    {
        "patterns": [r"\b(thanks|thank\s*you|thx|ty|appreciate)\b"],
        "responses": [
            "You're welcome! Happy to help.",
            "Anytime! Let me know if you have more questions.",
            "My pleasure! Ask me anything else about CS topics.",
        ],
    },

    # ── How are you ────────────────────────────────────────────────
    {
        "patterns": [r"\bhow are you\b", r"\bwhat'?s up\b", r"\bhow'?s it going\b"],
        "responses": [
            "I am just lines of Python logic, but running perfectly! How can I help?",
            "All systems go! Ready to answer your CS questions.",
        ],
    },

    # ═══════════════════════════════════════════════════════════════
    #  PYTHON
    # ═══════════════════════════════════════════════════════════════
    """
╔══════════════════════════════════════════════════════════════════╗
║   EduBot — Python Syllabus Rules (All 8 Units)                   ║
║   Copy the PYTHON_RULES list below and paste it inside           ║
║   the main RULES list in app.py                                  ║
║                                                                  ║
║   Syllabus covered:                                              ║
║   Unit 1 - Introduction to Python Programming                    ║
║   Unit 2 - Control Statements and Functions                      ║
║   Unit 3 - Python Data Structures                                ║
║   Unit 4 - Exception Handling                                    ║
║   Unit 5 - File Handling                                         ║
║   Unit 6 - OOP in Python                                         ║
║   Unit 7 - Introduction to Libraries in Python                   ║
║   Unit 8 - Python SQL Database Access                            ║
╚══════════════════════════════════════════════════════════════════╝
"""

PYTHON_RULES = [

    # ══════════════════════════════════════════════════════════════
    #  UNIT 1 — INTRODUCTION TO PYTHON PROGRAMMING
    # ══════════════════════════════════════════════════════════════

    # ── What is Python ────────────────────────────────────────────
    {
        "patterns": [
            r"\bwhat\s+is\s+python\b",
            r"\bdefine\s+python\b",
            r"\bintroduction\s+to\s+python\b",
            r"\babout\s+python\b",
        ],
        "responses": [
            "INTRODUCTION TO PYTHON\n"
            "Python is a high-level, interpreted, general-purpose programming\n"
            "language created by Guido van Rossum and first released in 1991.\n\n"
            "Key features:\n"
            "  Simple and readable syntax (English-like)\n"
            "  Interpreted - runs line by line, no compilation needed\n"
            "  Dynamically typed - no need to declare variable types\n"
            "  Object-oriented, procedural, and functional support\n"
            "  Large standard library and active community\n\n"
            "Uses: Web development, Data Science, AI/ML, Automation,\n"
            "      Scripting, Scientific computing, GUI applications.",
        ],
    },

    # ── Python Interpreter ────────────────────────────────────────
    {
        "patterns": [
            r"\bpython\s+interpreter\b",
            r"\binstallation\s+of\s+python\b",
            r"\binstall\s+python\b",
            r"\bpython\s+shell\b",
            r"\binteractive\s+mode\b",
        ],
        "responses": [
            "PYTHON INTERPRETER AND INSTALLATION\n"
            "The Python Interpreter reads and executes Python code line by line.\n\n"
            "Two modes of execution:\n"
            "  Interactive Mode (Python Shell):\n"
            "    Open terminal -> type 'python' or 'python3'\n"
            "    Type code directly and see results immediately\n"
            "    Example: >>> print('Hello')  ->  Hello\n\n"
            "  Script Mode:\n"
            "    Write code in a .py file (e.g. hello.py)\n"
            "    Run with: python hello.py\n\n"
            "Installation:\n"
            "  Download from https://www.python.org\n"
            "  Windows: run installer, check 'Add Python to PATH'\n"
            "  Linux  : sudo apt install python3",
        ],
    },

    # ── Code Indentation ─────────────────────────────────────────
    {
        "patterns": [
            r"\bcode\s+indentation\b",
            r"\bindentation\s+in\s+python\b",
            r"\bpython\s+indentation\b",
        ],
        "responses": [
            "CODE INDENTATION IN PYTHON\n"
            "Python uses indentation (spaces or tabs) to define blocks of code.\n"
            "Unlike other languages that use { } braces, Python REQUIRES\n"
            "consistent indentation.\n\n"
            "Standard: 4 spaces per level.\n\n"
            "Example:\n"
            "  if x > 0:\n"
            "      print('Positive')   # indented block\n"
            "  else:\n"
            "      print('Not positive')\n\n"
            "IndentationError occurs if indentation is inconsistent.",
        ],
    },

    # ── Identifiers ───────────────────────────────────────────────
    {
        "patterns": [
            r"\bidentifier(s)?\s+in\s+python\b",
            r"\bwhat\s+is\s+an?\s+identifier\b",
            r"\bpython\s+identifier(s)?\b",
        ],
        "responses": [
            "IDENTIFIERS IN PYTHON\n"
            "An identifier is a name given to a variable, function, class,\n"
            "module, or any other object in Python.\n\n"
            "Rules for identifiers:\n"
            "  Can contain letters (a-z, A-Z), digits (0-9), underscore (_)\n"
            "  Cannot start with a digit\n"
            "  Cannot be a keyword (if, while, for, etc.)\n"
            "  Case-sensitive: 'Name' and 'name' are different\n"
            "  No spaces or special characters allowed\n\n"
            "Valid  : myVar, _count, student1, total_marks\n"
            "Invalid: 1var, my-var, for, my var",
        ],
    },

    # ── Keywords ─────────────────────────────────────────────────
    {
        "patterns": [
            r"\bkeyword(s)?\s+in\s+python\b",
            r"\bpython\s+keyword(s)?\b",
            r"\breserved\s+word(s)?\s+in\s+python\b",
        ],
        "responses": [
            "KEYWORDS IN PYTHON\n"
            "Keywords are reserved words that have a special meaning in Python.\n"
            "They cannot be used as identifiers.\n\n"
            "Common Python keywords:\n"
            "  if, elif, else       - conditional statements\n"
            "  for, while           - looping\n"
            "  def                  - define a function\n"
            "  class                - define a class\n"
            "  return               - return from function\n"
            "  import, from         - import modules\n"
            "  True, False, None    - boolean and null values\n"
            "  and, or, not         - logical operators\n"
            "  try, except, finally - exception handling\n"
            "  in, is               - membership and identity\n"
            "  break, continue, pass- loop control\n\n"
            "Python 3 has 35 reserved keywords.\n"
            "Use: import keyword; print(keyword.kwlist) to see all.",
        ],
    },

    # ── Literals ─────────────────────────────────────────────────
    {
        "patterns": [
            r"\bliteral(s)?\s+in\s+python\b",
            r"\bpython\s+literal(s)?\b",
            r"\btypes\s+of\s+literal(s)?\b",
        ],
        "responses": [
            "LITERALS IN PYTHON\n"
            "A literal is a fixed value directly written in the code.\n\n"
            "Types of literals:\n"
            "  Numeric Literals:\n"
            "    Integer : 10, -5, 0\n"
            "    Float   : 3.14, -2.5\n"
            "    Complex : 3+4j\n\n"
            "  String Literals:\n"
            "    Single  : 'Hello'\n"
            "    Double  : \"World\"\n"
            "    Triple  : '''multiline'''\n\n"
            "  Boolean Literals : True, False\n\n"
            "  None Literal     : None (represents no value)\n\n"
            "  Collection Literals:\n"
            "    List    : [1, 2, 3]\n"
            "    Tuple   : (1, 2, 3)\n"
            "    Dict    : {'a': 1}\n"
            "    Set     : {1, 2, 3}",
        ],
    },

    # ── Strings ───────────────────────────────────────────────────
    {
        "patterns": [
            r"\bstring(s)?\s+in\s+python\b",
            r"\bpython\s+string(s)?\b",
            r"\bstring\s+method(s)?\b",
            r"\bstring\s+operation(s)?\b",
        ],
        "responses": [
            "STRINGS IN PYTHON\n"
            "A string is a sequence of characters enclosed in quotes.\n"
            "Strings are immutable in Python.\n\n"
            "Creation:\n"
            "  s = 'Hello'  or  s = \"Hello\"  or  s = '''Hello'''\n\n"
            "Common string operations:\n"
            "  Concatenation : 'Hello' + ' World'  ->  'Hello World'\n"
            "  Repetition    : 'Hi' * 3            ->  'HiHiHi'\n"
            "  Indexing      : s[0]                ->  'H'\n"
            "  Slicing       : s[1:4]              ->  'ell'\n\n"
            "Useful string methods:\n"
            "  .upper()    .lower()    .strip()\n"
            "  .split()    .replace()  .find()\n"
            "  .len()      .startswith()  .endswith()\n\n"
            "f-strings (Python 3.6+):\n"
            "  name = 'Alice'\n"
            "  print(f'Hello {name}')  ->  Hello Alice",
        ],
    },

    # ── Operators ─────────────────────────────────────────────────
    {
        "patterns": [
            r"\boperator(s)?\s+in\s+python\b",
            r"\bpython\s+operator(s)?\b",
            r"\barithmetic\s+operator(s)?\b",
            r"\brelational\s+operator(s)?\b",
            r"\blogical\s+operator(s)?\b",
            r"\bassignment\s+operator(s)?\b",
            r"\bternary\s+operator\b",
            r"\bbitwise\s+operator(s)?\b",
            r"\bincrement\s+and\s+decrement\b",
        ],
        "responses": [
            "OPERATORS IN PYTHON\n\n"
            "1. Arithmetic Operators:\n"
            "   +  addition    -  subtraction   *  multiplication\n"
            "   /  division    //  floor div     %  modulus   **  power\n\n"
            "2. Relational (Comparison) Operators:\n"
            "   ==  !=  >  <  >=  <=\n\n"
            "3. Logical Operators:\n"
            "   and   or   not\n\n"
            "4. Assignment Operators:\n"
            "   =  +=  -=  *=  /=  //=  %=  **=\n\n"
            "5. Ternary Operator (Conditional Expression):\n"
            "   x = value_if_true if condition else value_if_false\n"
            "   Example: result = 'Even' if n % 2 == 0 else 'Odd'\n\n"
            "6. Bitwise Operators:\n"
            "   &  (AND)   |  (OR)   ^  (XOR)   ~  (NOT)\n"
            "   << (Left shift)      >> (Right shift)\n\n"
            "7. Increment / Decrement:\n"
            "   Python has no ++ or -- operators.\n"
            "   Use: x += 1  (increment)   x -= 1  (decrement)",
        ],
    },

    # ── Input and Output ──────────────────────────────────────────
    {
        "patterns": [
            r"\binput\s+(and\s+)?output\s+(statement|in\s+python)\b",
            r"\bpython\s+input\b",
            r"\bprint\s+(function|statement)\b",
            r"\boutput\s+formatting\b",
            r"\bpython\s+output\b",
        ],
        "responses": [
            "INPUT AND OUTPUT IN PYTHON\n\n"
            "Output - print() function:\n"
            "  print('Hello World')          ->  Hello World\n"
            "  print('a =', 5)               ->  a = 5\n"
            "  print('Hi', end='!')          ->  Hi! (no newline)\n"
            "  print('a', 'b', sep='-')      ->  a-b\n\n"
            "Output Formatting:\n"
            "  f-string : print(f'Name: {name}, Age: {age}')\n"
            "  format() : print('Value: {:.2f}'.format(3.14159))\n"
            "  %        : print('Value: %d' % 42)\n\n"
            "Input - input() function:\n"
            "  name = input('Enter name: ')   # always returns string\n"
            "  age  = int(input('Age: '))      # convert to int\n"
            "  gpa  = float(input('GPA: '))    # convert to float\n\n"
            "Example:\n"
            "  n = int(input('Enter a number: '))\n"
            "  print(f'Square of {n} is {n**2}')",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  UNIT 2 — CONTROL STATEMENTS AND FUNCTIONS
    # ══════════════════════════════════════════════════════════════

    # ── Branching ─────────────────────────────────────────────────
    {
        "patterns": [
            r"\bbranching\s+in\s+python\b",
            r"\bif\s+else\s+python\b",
            r"\bif\s+elif\s+else\b",
            r"\bconditional\s+statement(s)?\b",
            r"\bif\s+statement\s+in\s+python\b",
        ],
        "responses": [
            "BRANCHING / CONDITIONAL STATEMENTS IN PYTHON\n\n"
            "1. Simple if:\n"
            "   if condition:\n"
            "       statement\n\n"
            "2. if-else:\n"
            "   if condition:\n"
            "       statement1\n"
            "   else:\n"
            "       statement2\n\n"
            "3. if-elif-else (multiple conditions):\n"
            "   if marks >= 90:\n"
            "       grade = 'A'\n"
            "   elif marks >= 75:\n"
            "       grade = 'B'\n"
            "   elif marks >= 60:\n"
            "       grade = 'C'\n"
            "   else:\n"
            "       grade = 'F'\n\n"
            "4. Nested if:\n"
            "   if x > 0:\n"
            "       if x % 2 == 0:\n"
            "           print('Positive even')",
        ],
    },

    # ── Looping ───────────────────────────────────────────────────
    {
        "patterns": [
            r"\blooping\s+in\s+python\b",
            r"\bfor\s+loop\s+in\s+python\b",
            r"\bwhile\s+loop\s+in\s+python\b",
            r"\bpython\s+loop(s)?\b",
            r"\bfor\s+loop\b",
            r"\bwhile\s+loop\b",
        ],
        "responses": [
            "LOOPS IN PYTHON\n\n"
            "1. for loop:\n"
            "   Used to iterate over a sequence (list, string, range).\n"
            "   for i in range(5):\n"
            "       print(i)         # prints 0 1 2 3 4\n\n"
            "   for item in ['a', 'b', 'c']:\n"
            "       print(item)\n\n"
            "   for i in range(1, 11, 2):  # start=1, stop=11, step=2\n"
            "       print(i)         # prints 1 3 5 7 9\n\n"
            "2. while loop:\n"
            "   Runs as long as condition is True.\n"
            "   i = 0\n"
            "   while i < 5:\n"
            "       print(i)\n"
            "       i += 1\n\n"
            "3. Nested loops:\n"
            "   for i in range(3):\n"
            "       for j in range(3):\n"
            "           print(i, j)",
        ],
    },

    # ── Break Continue Pass ───────────────────────────────────────
    {
        "patterns": [
            r"\bbreak\s+(statement|in\s+python)\b",
            r"\bcontinue\s+(statement|in\s+python)\b",
            r"\bpass\s+(statement|in\s+python)\b",
            r"\bbreak\s+continue\s+pass\b",
            r"\bloop\s+control\s+statement(s)?\b",
            r"\bexit\s+function(s)?\b",
        ],
        "responses": [
            "LOOP CONTROL STATEMENTS IN PYTHON\n\n"
            "1. break:\n"
            "   Immediately exits the loop.\n"
            "   for i in range(10):\n"
            "       if i == 5:\n"
            "           break\n"
            "       print(i)    # prints 0 1 2 3 4\n\n"
            "2. continue:\n"
            "   Skips the current iteration and goes to the next.\n"
            "   for i in range(5):\n"
            "       if i == 2:\n"
            "           continue\n"
            "       print(i)    # prints 0 1 3 4  (skips 2)\n\n"
            "3. pass:\n"
            "   Does nothing. Used as a placeholder.\n"
            "   def my_function():\n"
            "       pass       # empty function, no error\n\n"
            "   if x > 0:\n"
            "       pass       # do nothing for now\n\n"
            "4. exit() / quit():\n"
            "   Terminates the entire Python program immediately.",
        ],
    },

    # ── Functions ─────────────────────────────────────────────────
    {
        "patterns": [
            r"\bdefining\s+function(s)?\b",
            r"\bdef\s+keyword\b",
            r"\bpython\s+function(s)?\b",
            r"\bwhat\s+is\s+a?\s*function\s+in\s+python\b",
            r"\bcreating\s+function(s)?\b",
            r"\buser[- ]defined\s+function(s)?\b",
        ],
        "responses": [
            "FUNCTIONS IN PYTHON\n"
            "A function is a reusable block of code that performs a specific task.\n"
            "Defined using the 'def' keyword.\n\n"
            "Syntax:\n"
            "  def function_name(parameters):\n"
            "      '''docstring (optional)'''\n"
            "      statements\n"
            "      return value   # optional\n\n"
            "Example:\n"
            "  def add(a, b):\n"
            "      '''Returns sum of a and b'''\n"
            "      return a + b\n\n"
            "  result = add(3, 5)\n"
            "  print(result)    # 8\n\n"
            "Types of functions:\n"
            "  Built-in      : print(), len(), type(), input()\n"
            "  User-defined  : defined using def\n"
            "  Anonymous     : lambda functions",
        ],
    },

    # ── Default Arguments ─────────────────────────────────────────
    {
        "patterns": [
            r"\bdefault\s+argument(s)?\b",
            r"\bdefault\s+parameter(s)?\b",
            r"\bkeyword\s+argument(s)?\b",
        ],
        "responses": [
            "DEFAULT ARGUMENTS IN PYTHON\n"
            "Default arguments provide a default value for a parameter\n"
            "if no value is passed during the function call.\n\n"
            "Syntax:\n"
            "  def greet(name, msg='Hello'):\n"
            "      print(msg, name)\n\n"
            "  greet('Alice')          # Hello Alice\n"
            "  greet('Bob', 'Hi')      # Hi Bob\n\n"
            "Rules:\n"
            "  Default parameters must come AFTER non-default ones.\n"
            "  def f(a, b=5, c=10): is valid.\n"
            "  def f(a=5, b): is INVALID.\n\n"
            "Keyword Arguments:\n"
            "  greet(msg='Hey', name='Carol')  # Hey Carol\n"
            "  Can be passed in any order when using keyword arguments.",
        ],
    },

    # ── Scope of Functions ────────────────────────────────────────
    {
        "patterns": [
            r"\bscope\s+of\s+function(s)?\b",
            r"\bscope\s+in\s+python\b",
            r"\bpython\s+scope\b",
            r"\blocal\s+(and\s+)?global\s+variable(s)?\b",
            r"\bglobal\s+variable(s)?\s+in\s+python\b",
        ],
        "responses": [
            "SCOPE OF FUNCTIONS IN PYTHON\n\n"
            "Scope defines where a variable is accessible.\n\n"
            "1. Local Scope:\n"
            "   Variable declared inside a function.\n"
            "   Only accessible within that function.\n"
            "   def f():\n"
            "       x = 10      # local variable\n"
            "       print(x)\n\n"
            "2. Global Scope:\n"
            "   Variable declared outside all functions.\n"
            "   Accessible anywhere in the program.\n"
            "   x = 10          # global variable\n"
            "   def f():\n"
            "       print(x)    # can read global x\n\n"
            "3. global keyword:\n"
            "   Used to modify a global variable inside a function.\n"
            "   def f():\n"
            "       global x\n"
            "       x = 20      # modifies global x\n\n"
            "LEGB Rule (lookup order):\n"
            "  Local -> Enclosing -> Global -> Built-in",
        ],
    },

    # ── Function Documentation ────────────────────────────────────
    {
        "patterns": [
            r"\bfunction\s+documentation\b",
            r"\bdocstring(s)?\b",
            r"\bpython\s+docstring(s)?\b",
        ],
        "responses": [
            "FUNCTION DOCUMENTATION (DOCSTRINGS) IN PYTHON\n"
            "A docstring is a string literal placed as the first statement\n"
            "in a function, class, or module to describe what it does.\n\n"
            "Syntax:\n"
            "  def add(a, b):\n"
            "      '''Returns the sum of two numbers a and b.'''\n"
            "      return a + b\n\n"
            "Multi-line docstring:\n"
            "  def divide(a, b):\n"
            "      '''\n"
            "      Divides a by b.\n"
            "      Parameters: a (int), b (int, non-zero)\n"
            "      Returns: float\n"
            "      '''\n"
            "      return a / b\n\n"
            "Access docstring:\n"
            "  print(add.__doc__)    # Returns the sum of...\n"
            "  help(add)             # formatted output",
        ],
    },

    # ── Lambda Functions ──────────────────────────────────────────
    {
        "patterns": [
            r"\blambda\s+function(s)?\b",
            r"\banonymous\s+function(s)?\b",
            r"\bpython\s+lambda\b",
            r"\bwhat\s+is\s+lambda\b",
        ],
        "responses": [
            "LAMBDA FUNCTIONS IN PYTHON\n"
            "A lambda function is a small anonymous (nameless) function.\n"
            "Defined using the 'lambda' keyword.\n\n"
            "Syntax:\n"
            "  lambda arguments: expression\n\n"
            "Examples:\n"
            "  square = lambda x: x ** 2\n"
            "  print(square(5))         # 25\n\n"
            "  add = lambda a, b: a + b\n"
            "  print(add(3, 4))         # 7\n\n"
            "  is_even = lambda n: n % 2 == 0\n"
            "  print(is_even(4))        # True\n\n"
            "Used with map(), filter(), sorted():\n"
            "  nums = [1, 2, 3, 4, 5]\n"
            "  squares = list(map(lambda x: x**2, nums))\n"
            "  # [1, 4, 9, 16, 25]\n\n"
            "  evens = list(filter(lambda x: x%2==0, nums))\n"
            "  # [2, 4]",
        ],
    },

    # ── Map and Filter ────────────────────────────────────────────
    {
        "patterns": [
            r"\bmap\s+function\b",
            r"\bfilter\s+function\b",
            r"\bmap\s+and\s+filter\b",
            r"\bpython\s+map\b",
        ],
        "responses": [
            "MAP AND FILTER FUNCTIONS IN PYTHON\n\n"
            "map(function, iterable):\n"
            "  Applies a function to every item in an iterable.\n"
            "  nums = [1, 2, 3, 4]\n"
            "  result = list(map(lambda x: x * 2, nums))\n"
            "  print(result)  # [2, 4, 6, 8]\n\n"
            "filter(function, iterable):\n"
            "  Returns items for which function returns True.\n"
            "  nums = [1, 2, 3, 4, 5, 6]\n"
            "  evens = list(filter(lambda x: x%2==0, nums))\n"
            "  print(evens)   # [2, 4, 6]\n\n"
            "Both return iterator objects.\n"
            "Wrap with list() to see all results.",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  UNIT 3 — PYTHON DATA STRUCTURES
    # ══════════════════════════════════════════════════════════════

    # ── List ──────────────────────────────────────────────────────
    {
        "patterns": [
            r"\bpython\s+list\b",
            r"\bwhat\s+is\s+a?\s*list\s+in\s+python\b",
            r"\blist\s+in\s+python\b",
            r"\bnested\s+list\b",
            r"\blist\s+as\s+matrix\b",
        ],
        "responses": [
            "LIST IN PYTHON\n"
            "An ordered, mutable (changeable) collection that can hold\n"
            "items of different data types.\n\n"
            "Creation:\n"
            "  my_list = [1, 'hello', 3.14, True]\n"
            "  empty   = []\n\n"
            "Accessing elements:\n"
            "  my_list[0]      # 1   (first element)\n"
            "  my_list[-1]     # True (last element)\n"
            "  my_list[1:3]    # ['hello', 3.14] (slicing)\n\n"
            "Common list methods:\n"
            "  .append(x)    - add x to end\n"
            "  .insert(i, x) - insert x at index i\n"
            "  .remove(x)    - remove first occurrence of x\n"
            "  .pop(i)       - remove and return item at index i\n"
            "  .sort()       - sort in ascending order\n"
            "  .reverse()    - reverse the list\n"
            "  .extend(lst)  - append all items from lst\n"
            "  len(lst)      - number of items\n\n"
            "Nested List (Matrix):\n"
            "  matrix = [[1,2,3], [4,5,6], [7,8,9]]\n"
            "  matrix[1][2]    # 6  (row 1, col 2)",
        ],
    },

    # ── Tuple ─────────────────────────────────────────────────────
    {
        "patterns": [
            r"\bpython\s+tuple\b",
            r"\bwhat\s+is\s+a?\s*tuple\b",
            r"\btuple\s+in\s+python\b",
        ],
        "responses": [
            "TUPLE IN PYTHON\n"
            "An ordered, immutable (unchangeable) sequence.\n"
            "Once created, elements cannot be added, removed, or changed.\n\n"
            "Creation:\n"
            "  t = (1, 2, 3)\n"
            "  t = (1,)        # single element tuple (comma required)\n"
            "  t = 1, 2, 3     # packing (parentheses optional)\n\n"
            "Accessing:\n"
            "  t[0]            # 1\n"
            "  t[-1]           # 3\n"
            "  t[1:3]          # (2, 3)\n\n"
            "Tuple operations:\n"
            "  len(t)          # 3\n"
            "  t.count(2)      # 1\n"
            "  t.index(3)      # 2\n"
            "  (1,2) + (3,4)   # (1, 2, 3, 4)\n\n"
            "Tuple vs List:\n"
            "  Tuples are faster than lists.\n"
            "  Use tuples for fixed/constant data.\n"
            "  Tuples can be used as dictionary keys (lists cannot).\n\n"
            "Unpacking:\n"
            "  a, b, c = (1, 2, 3)",
        ],
    },

    # ── Set ───────────────────────────────────────────────────────
    {
        "patterns": [
            r"\bpython\s+set\b",
            r"\bwhat\s+is\s+a?\s*set\s+in\s+python\b",
            r"\bset\s+in\s+python\b",
            r"\bset\s+operation(s)?\b",
        ],
        "responses": [
            "SET IN PYTHON\n"
            "An unordered collection of unique (non-duplicate) elements.\n"
            "Sets are mutable but cannot contain mutable elements.\n\n"
            "Creation:\n"
            "  s = {1, 2, 3, 4}\n"
            "  s = set([1, 2, 2, 3])  # {1, 2, 3}  (duplicates removed)\n"
            "  empty = set()           # NOT {} (that creates a dict)\n\n"
            "Common set methods:\n"
            "  .add(x)       - add element x\n"
            "  .remove(x)    - remove x (error if not found)\n"
            "  .discard(x)   - remove x (no error if not found)\n"
            "  .pop()        - remove and return an arbitrary element\n"
            "  .clear()      - remove all elements\n\n"
            "Set operations:\n"
            "  Union        : s1 | s2   or  s1.union(s2)\n"
            "  Intersection : s1 & s2   or  s1.intersection(s2)\n"
            "  Difference   : s1 - s2   or  s1.difference(s2)\n"
            "  Sym. Diff.   : s1 ^ s2   or  s1.symmetric_difference(s2)\n\n"
            "Note: Sets do not support indexing or slicing.",
        ],
    },

    # ── Dictionary ────────────────────────────────────────────────
    {
        "patterns": [
            r"\bpython\s+dict(ionary)?\b",
            r"\bwhat\s+is\s+a?\s*dict\b",
            r"\bdictionary\s+in\s+python\b",
            r"\bdict\s+method(s)?\b",
        ],
        "responses": [
            "DICTIONARY IN PYTHON\n"
            "A collection of key-value pairs, unordered (Python 3.7+ ordered).\n"
            "Keys must be unique and immutable. Values can be anything.\n\n"
            "Creation:\n"
            "  d = {'name': 'Alice', 'age': 20, 'grade': 'A'}\n"
            "  d = dict(name='Alice', age=20)\n\n"
            "Accessing:\n"
            "  d['name']         # 'Alice'\n"
            "  d.get('age')      # 20 (returns None if key not found)\n\n"
            "Modifying:\n"
            "  d['age'] = 21     # update value\n"
            "  d['city'] = 'Delhi'  # add new key-value pair\n"
            "  del d['grade']    # delete a key\n\n"
            "Common dictionary methods:\n"
            "  d.keys()          # all keys\n"
            "  d.values()        # all values\n"
            "  d.items()         # all (key, value) pairs\n"
            "  d.update(other)   # merge another dict\n"
            "  d.pop('key')      # remove and return value\n"
            "  len(d)            # number of key-value pairs\n\n"
            "Iterating:\n"
            "  for key, value in d.items():\n"
            "      print(key, '->', value)",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  UNIT 4 — EXCEPTION HANDLING
    # ══════════════════════════════════════════════════════════════

    # ── What is an Exception ──────────────────────────────────────
    {
        "patterns": [
            r"\bexception(s)?\s+in\s+python\b",
            r"\bwhat\s+is\s+(an?\s+)?exception\b",
            r"\berror(s)?\s+in\s+python\b",
            r"\bpython\s+error(s)?\b",
            r"\btypes\s+of\s+(error|exception)\b",
        ],
        "responses": [
            "ERRORS AND EXCEPTIONS IN PYTHON\n\n"
            "An exception is an error that occurs during program execution\n"
            "and disrupts the normal flow of the program.\n\n"
            "Types of errors:\n"
            "  SyntaxError      - wrong Python syntax\n"
            "                     e.g. print 'hello' (Python 2 style)\n"
            "  ZeroDivisionError- divide by zero: 10 / 0\n"
            "  NameError        - using undefined variable: print(x)\n"
            "  TypeError        - wrong data type: '5' + 5\n"
            "  IndexError       - list index out of range: a[10]\n"
            "  KeyError         - key not in dictionary: d['missing']\n"
            "  ValueError       - wrong value: int('abc')\n"
            "  FileNotFoundError- file does not exist\n"
            "  AttributeError   - wrong attribute/method used\n"
            "  ImportError      - module not found\n\n"
            "Without handling: program crashes and shows a traceback.\n"
            "With handling   : program continues gracefully.",
        ],
    },

    # ── Try Except ────────────────────────────────────────────────
    {
        "patterns": [
            r"\btry\s+except\b",
            r"\bexception\s+handling\b",
            r"\bexception\s+handling\s+with\s+try\b",
            r"\bhandling\s+exception(s)?\b",
            r"\btry\s+except\s+finally\b",
        ],
        "responses": [
            "EXCEPTION HANDLING IN PYTHON\n"
            "Use try-except to catch and handle exceptions gracefully.\n\n"
            "Basic syntax:\n"
            "  try:\n"
            "      risky code here\n"
            "  except ExceptionType:\n"
            "      handle the error here\n\n"
            "Example:\n"
            "  try:\n"
            "      n = int(input('Enter number: '))\n"
            "      result = 100 / n\n"
            "      print('Result:', result)\n"
            "  except ZeroDivisionError:\n"
            "      print('Cannot divide by zero!')\n"
            "  except ValueError:\n"
            "      print('Please enter a valid number!')\n\n"
            "Complete structure:\n"
            "  try:\n"
            "      # code that might cause exception\n"
            "  except ExceptionType:\n"
            "      # runs when exception occurs\n"
            "  else:\n"
            "      # runs only if NO exception occurred\n"
            "  finally:\n"
            "      # ALWAYS runs (cleanup code)",
        ],
    },

    # ── Multiple Exception Handling ───────────────────────────────
    {
        "patterns": [
            r"\bmultiple\s+exception\s+handling\b",
            r"\bmultiple\s+except\b",
            r"\bcatching\s+multiple\s+exception(s)?\b",
        ],
        "responses": [
            "MULTIPLE EXCEPTION HANDLING IN PYTHON\n\n"
            "Method 1: Multiple except blocks:\n"
            "  try:\n"
            "      x = int(input('Enter: '))\n"
            "      y = 10 / x\n"
            "  except ValueError:\n"
            "      print('Not a number!')\n"
            "  except ZeroDivisionError:\n"
            "      print('Cannot divide by zero!')\n"
            "  except Exception as e:\n"
            "      print('Unexpected error:', e)\n\n"
            "Method 2: Catch multiple in one line:\n"
            "  except (ValueError, TypeError):\n"
            "      print('Invalid input!')\n\n"
            "Method 3: Catch all exceptions:\n"
            "  except Exception as e:\n"
            "      print('Error occurred:', e)\n\n"
            "Best practice: always catch specific exceptions first,\n"
            "then catch the general Exception at the end.",
        ],
    },

    # ── User Defined Exception ────────────────────────────────────
    {
        "patterns": [
            r"\bwriting\s+own\s+exception\b",
            r"\buser[- ]defined\s+exception(s)?\b",
            r"\bcustom\s+exception(s)?\b",
            r"\bcreating\s+own\s+exception\b",
        ],
        "responses": [
            "WRITING YOUR OWN (USER-DEFINED) EXCEPTIONS\n"
            "Custom exceptions are created by defining a class\n"
            "that inherits from the built-in Exception class.\n\n"
            "Syntax:\n"
            "  class MyException(Exception):\n"
            "      pass\n\n"
            "Example:\n"
            "  class NegativeNumberError(Exception):\n"
            "      def __init__(self, value):\n"
            "          self.value = value\n"
            "          super().__init__(f'{value} is negative!')\n\n"
            "  def check_positive(n):\n"
            "      if n < 0:\n"
            "          raise NegativeNumberError(n)\n"
            "      return n\n\n"
            "  try:\n"
            "      check_positive(-5)\n"
            "  except NegativeNumberError as e:\n"
            "      print('Caught:', e)\n"
            "  # Output: Caught: -5 is negative!\n\n"
            "Raising exceptions manually:\n"
            "  raise ValueError('Invalid input!')\n"
            "  raise MyException('Custom message')",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  UNIT 5 — FILE HANDLING
    # ══════════════════════════════════════════════════════════════

    # ── File Handling Overview ────────────────────────────────────
    {
        "patterns": [
            r"\bfile\s+handling\s+in\s+python\b",
            r"\bpython\s+file\s+handling\b",
            r"\bfile\s+operation(s)?\s+in\s+python\b",
            r"\bopen\s+a\s+file\s+in\s+python\b",
            r"\bfile\s+modes\s+in\s+python\b",
        ],
        "responses": [
            "FILE HANDLING IN PYTHON\n"
            "Python can create, read, write, and delete files using\n"
            "built-in functions.\n\n"
            "Opening a file:\n"
            "  file = open('filename.txt', mode)\n\n"
            "File modes:\n"
            "  'r'  - read (default). Error if file not found.\n"
            "  'w'  - write. Creates file if not exists, overwrites if exists.\n"
            "  'a'  - append. Adds to end of file.\n"
            "  'x'  - create. Error if file already exists.\n"
            "  'rb' - read binary   'wb' - write binary\n\n"
            "Best practice - use with statement (auto-closes file):\n"
            "  with open('data.txt', 'r') as f:\n"
            "      content = f.read()\n\n"
            "Always close files if not using 'with':\n"
            "  f = open('data.txt', 'r')\n"
            "  # ... operations ...\n"
            "  f.close()",
        ],
    },

    # ── Read Functions ────────────────────────────────────────────
    {
        "patterns": [
            r"\bread\s+function(s)?\b",
            r"\breadline\b",
            r"\breadlines\b",
            r"\bpython\s+read\s+file\b",
            r"\bunderstanding\s+read\s+function\b",
        ],
        "responses": [
            "READ FUNCTIONS IN PYTHON FILE HANDLING\n\n"
            "1. read():\n"
            "   Reads the entire file as one string.\n"
            "   with open('data.txt', 'r') as f:\n"
            "       content = f.read()\n"
            "       print(content)\n\n"
            "2. readline():\n"
            "   Reads one line at a time (including newline).\n"
            "   with open('data.txt', 'r') as f:\n"
            "       line1 = f.readline()\n"
            "       line2 = f.readline()\n\n"
            "3. readlines():\n"
            "   Reads all lines and returns a list of strings.\n"
            "   with open('data.txt', 'r') as f:\n"
            "       lines = f.readlines()\n"
            "       for line in lines:\n"
            "           print(line.strip())\n\n"
            "4. Iterating directly:\n"
            "   with open('data.txt', 'r') as f:\n"
            "       for line in f:\n"
            "           print(line.strip())",
        ],
    },

    # ── Write Functions ───────────────────────────────────────────
    {
        "patterns": [
            r"\bwrite\s+function(s)?\b",
            r"\bwriteline(s)?\b",
            r"\bpython\s+write\s+file\b",
            r"\bwriting\s+to\s+a?\s+file\b",
            r"\bwrite\(\)\b",
            r"\bwritelines\(\)\b",
        ],
        "responses": [
            "WRITE FUNCTIONS IN PYTHON FILE HANDLING\n\n"
            "1. write(string):\n"
            "   Writes a single string to the file.\n"
            "   Does NOT add newline automatically.\n"
            "   with open('data.txt', 'w') as f:\n"
            "       f.write('Hello World\\n')\n"
            "       f.write('Second line\\n')\n\n"
            "2. writelines(list):\n"
            "   Writes a list of strings to the file.\n"
            "   Does NOT add newline between items.\n"
            "   lines = ['Line 1\\n', 'Line 2\\n', 'Line 3\\n']\n"
            "   with open('data.txt', 'w') as f:\n"
            "       f.writelines(lines)\n\n"
            "3. Append mode ('a'):\n"
            "   Adds content to end of existing file.\n"
            "   with open('log.txt', 'a') as f:\n"
            "       f.write('New log entry\\n')\n\n"
            "Note: 'w' mode overwrites; 'a' mode appends.",
        ],
    },

    # ── Reading Config / Log Files ────────────────────────────────
    {
        "patterns": [
            r"\breading\s+config\s+file(s)?\b",
            r"\bwriting\s+log\s+file(s)?\b",
            r"\bconfig\s+file\s+python\b",
            r"\bprogramming\s+using\s+file\s+operation(s)?\b",
        ],
        "responses": [
            "READING CONFIG FILES AND WRITING LOG FILES IN PYTHON\n\n"
            "Reading a simple config file:\n"
            "  with open('config.txt', 'r') as f:\n"
            "      for line in f:\n"
            "          key, value = line.strip().split('=')\n"
            "          print(key, '->', value)\n\n"
            "Using configparser module for .ini files:\n"
            "  import configparser\n"
            "  config = configparser.ConfigParser()\n"
            "  config.read('settings.ini')\n"
            "  host = config['database']['host']\n\n"
            "Writing log files:\n"
            "  import datetime\n"
            "  def write_log(message):\n"
            "      with open('app.log', 'a') as f:\n"
            "          timestamp = datetime.datetime.now()\n"
            "          f.write(f'[{timestamp}] {message}\\n')\n\n"
            "Using logging module:\n"
            "  import logging\n"
            "  logging.basicConfig(filename='app.log', level=logging.INFO)\n"
            "  logging.info('Application started')\n"
            "  logging.error('Something went wrong')",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  UNIT 6 — OOP IN PYTHON
    # ══════════════════════════════════════════════════════════════

    # ── Creating Classes ──────────────────────────────────────────
    {
        "patterns": [
            r"\bcreating\s+class(es)?\s+in\s+python\b",
            r"\bpython\s+class(es)?\b",
            r"\bclass\s+in\s+python\b",
            r"\bwhat\s+is\s+a?\s*class\s+in\s+python\b",
            r"\boop\s+in\s+python\b",
            r"\bobject[- ]oriented\s+programming\b",
            r"\bobject\s+and\s+class\b",
        ],
        "responses": [
            "CLASSES AND OBJECTS IN PYTHON\n"
            "A class is a blueprint for creating objects.\n"
            "An object is an instance of a class.\n\n"
            "Syntax:\n"
            "  class ClassName:\n"
            "      def __init__(self, param1, param2):\n"
            "          self.param1 = param1\n"
            "          self.param2 = param2\n"
            "      def method(self):\n"
            "          return self.param1\n\n"
            "Example:\n"
            "  class Student:\n"
            "      def __init__(self, name, roll):\n"
            "          self.name = name\n"
            "          self.roll = roll\n"
            "      def display(self):\n"
            "          print(f'{self.roll}: {self.name}')\n\n"
            "  s1 = Student('Alice', 101)   # creating object\n"
            "  s1.display()                  # 101: Alice\n\n"
            "__init__: constructor - called automatically when object is created.\n"
            "self     : refers to the current instance of the class.",
        ],
    },

    # ── Instance Methods ──────────────────────────────────────────
    {
        "patterns": [
            r"\binstance\s+method(s)?\b",
            r"\bstatic\s+method(s)?\b",
            r"\bclass\s+method(s)?\b",
            r"\bpython\s+method(s)?\b",
        ],
        "responses": [
            "INSTANCE METHODS IN PYTHON\n\n"
            "1. Instance Method:\n"
            "   Regular method that takes 'self' as first argument.\n"
            "   Accesses and modifies instance attributes.\n"
            "   class Circle:\n"
            "       def __init__(self, r):\n"
            "           self.r = r\n"
            "       def area(self):           # instance method\n"
            "           return 3.14 * self.r ** 2\n\n"
            "2. Class Method:\n"
            "   Takes 'cls' (class itself) as first argument.\n"
            "   Decorated with @classmethod.\n"
            "   @classmethod\n"
            "   def from_diameter(cls, d):\n"
            "       return cls(d / 2)\n\n"
            "3. Static Method:\n"
            "   No self or cls. Does not access class/instance data.\n"
            "   Decorated with @staticmethod.\n"
            "   @staticmethod\n"
            "   def info():\n"
            "       print('This is a Circle class')",
        ],
    },

    # ── Inheritance ───────────────────────────────────────────────
    {
        "patterns": [
            r"\binheritance\s+in\s+python\b",
            r"\bpython\s+inheritance\b",
            r"\bwhat\s+is\s+inheritance\b",
            r"\btypes\s+of\s+inheritance\b",
            r"\bparent\s+class\b",
            r"\bchild\s+class\b",
        ],
        "responses": [
            "INHERITANCE IN PYTHON\n"
            "Inheritance allows a child class to reuse attributes\n"
            "and methods from a parent (base) class.\n\n"
            "Syntax:\n"
            "  class ChildClass(ParentClass):\n"
            "      pass\n\n"
            "Example:\n"
            "  class Animal:\n"
            "      def __init__(self, name):\n"
            "          self.name = name\n"
            "      def speak(self):\n"
            "          return 'Some sound'\n\n"
            "  class Dog(Animal):          # Dog inherits from Animal\n"
            "      def speak(self):        # method overriding\n"
            "          return 'Woof!'\n\n"
            "  d = Dog('Rex')\n"
            "  print(d.name)    # Rex (inherited from Animal)\n"
            "  print(d.speak()) # Woof! (overridden)\n\n"
            "super() function:\n"
            "  Calls the parent class method.\n"
            "  super().__init__(name)\n\n"
            "Types of inheritance:\n"
            "  Single     - one parent, one child\n"
            "  Multiple   - class C(A, B)\n"
            "  Multilevel - A -> B -> C\n"
            "  Hierarchical - one parent, many children",
        ],
    },

    # ── Polymorphism ──────────────────────────────────────────────
    {
        "patterns": [
            r"\bpolymorphism\s+in\s+python\b",
            r"\bpython\s+polymorphism\b",
            r"\bmethod\s+overriding\b",
            r"\boperator\s+overloading\b",
        ],
        "responses": [
            "POLYMORPHISM IN PYTHON\n"
            "Polymorphism means 'many forms'. Same method name\n"
            "behaves differently in different classes.\n\n"
            "1. Method Overriding:\n"
            "   Child class provides its own version of a parent method.\n"
            "   class Shape:\n"
            "       def area(self): return 0\n\n"
            "   class Square(Shape):\n"
            "       def __init__(self, s): self.s = s\n"
            "       def area(self): return self.s ** 2\n\n"
            "   class Circle(Shape):\n"
            "       def __init__(self, r): self.r = r\n"
            "       def area(self): return 3.14 * self.r ** 2\n\n"
            "2. Duck Typing:\n"
            "   Python checks if an object has the required method,\n"
            "   not what class it belongs to.\n\n"
            "3. Operator Overloading:\n"
            "   Using special methods to redefine operator behaviour.\n"
            "   __add__(self, other)  for +\n"
            "   __str__(self)         for str() and print()\n"
            "   __len__(self)         for len()",
        ],
    },

    # ── Exception Classes and Custom Exceptions ───────────────────
    {
        "patterns": [
            r"\bexception\s+class(es)?\s+in\s+python\b",
            r"\bcustom\s+exception\s+class\b",
        ],
        "responses": [
            "EXCEPTION CLASSES AND CUSTOM EXCEPTIONS IN PYTHON\n\n"
            "Python's exception hierarchy (partial):\n"
            "  BaseException\n"
            "  └── Exception\n"
            "      ├── ValueError\n"
            "      ├── TypeError\n"
            "      ├── IndexError\n"
            "      ├── KeyError\n"
            "      ├── FileNotFoundError\n"
            "      └── ZeroDivisionError\n\n"
            "Creating custom exception classes:\n"
            "  class InsufficientFundsError(Exception):\n"
            "      def __init__(self, balance, amount):\n"
            "          self.balance = balance\n"
            "          self.amount  = amount\n"
            "          msg = f'Need {amount}, but balance is {balance}'\n"
            "          super().__init__(msg)\n\n"
            "  class BankAccount:\n"
            "      def __init__(self, bal):\n"
            "          self.bal = bal\n"
            "      def withdraw(self, amt):\n"
            "          if amt > self.bal:\n"
            "              raise InsufficientFundsError(self.bal, amt)\n"
            "          self.bal -= amt",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  UNIT 7 — INTRODUCTION TO LIBRARIES IN PYTHON
    # ══════════════════════════════════════════════════════════════

    # ── NumPy ─────────────────────────────────────────────────────
    {
        "patterns": [
            r"\bnumpy\b",
            r"\bwhat\s+is\s+numpy\b",
            r"\bnumpy\s+array(s)?\b",
            r"\bnumpy\s+in\s+python\b",
        ],
        "responses": [
            "NUMPY (Numerical Python)\n"
            "NumPy is a powerful library for numerical computing.\n"
            "Provides multi-dimensional arrays and mathematical functions.\n\n"
            "Installation: pip install numpy\n"
            "Import      : import numpy as np\n\n"
            "Creating arrays:\n"
            "  a = np.array([1, 2, 3, 4, 5])\n"
            "  b = np.zeros((3, 3))           # 3x3 array of zeros\n"
            "  c = np.ones((2, 4))            # 2x4 array of ones\n"
            "  d = np.arange(0, 10, 2)        # [0 2 4 6 8]\n"
            "  e = np.linspace(0, 1, 5)       # 5 evenly spaced values\n\n"
            "Array operations:\n"
            "  a + b, a - b, a * b            # element-wise\n"
            "  a.shape                         # dimensions\n"
            "  a.reshape(2, 3)                 # change shape\n"
            "  np.dot(A, B)                    # matrix multiplication\n"
            "  np.mean(a)  np.sum(a)  np.max(a)\n\n"
            "Why NumPy?\n"
            "  Much faster than Python lists for numerical operations.\n"
            "  Foundation for Pandas, Matplotlib, Scikit-learn.",
        ],
    },

    # ── Matplotlib ────────────────────────────────────────────────
    {
        "patterns": [
            r"\bmatplotlib\b",
            r"\bwhat\s+is\s+matplotlib\b",
            r"\bplotting\s+in\s+python\b",
            r"\bgraph\s+in\s+python\b",
            r"\bmatplotlib\s+in\s+python\b",
        ],
        "responses": [
            "MATPLOTLIB\n"
            "Matplotlib is a plotting and data visualization library.\n"
            "Used to create charts, graphs, and plots in Python.\n\n"
            "Installation: pip install matplotlib\n"
            "Import      : import matplotlib.pyplot as plt\n\n"
            "Basic line plot:\n"
            "  x = [1, 2, 3, 4, 5]\n"
            "  y = [2, 4, 6, 8, 10]\n"
            "  plt.plot(x, y)\n"
            "  plt.title('Line Graph')\n"
            "  plt.xlabel('X axis')\n"
            "  plt.ylabel('Y axis')\n"
            "  plt.show()\n\n"
            "Common chart types:\n"
            "  plt.plot()      - line chart\n"
            "  plt.bar()       - bar chart\n"
            "  plt.scatter()   - scatter plot\n"
            "  plt.hist()      - histogram\n"
            "  plt.pie()       - pie chart\n\n"
            "Subplots:\n"
            "  fig, ax = plt.subplots(1, 2)\n"
            "  ax[0].plot(x, y)\n"
            "  ax[1].bar(x, y)\n"
            "  plt.show()",
        ],
    },

    # ── OpenCV ────────────────────────────────────────────────────
    {
        "patterns": [
            r"\bopencv\b",
            r"\bwhat\s+is\s+opencv\b",
            r"\bopencv\s+in\s+python\b",
            r"\bcv2\b",
            r"\bimage\s+processing\s+python\b",
        ],
        "responses": [
            "OPENCV (Open Source Computer Vision)\n"
            "OpenCV is a library for image and video processing.\n"
            "Used in computer vision, face detection, object detection.\n\n"
            "Installation: pip install opencv-python\n"
            "Import      : import cv2\n\n"
            "Basic operations:\n"
            "  # Read and display an image\n"
            "  img = cv2.imread('photo.jpg')\n"
            "  cv2.imshow('Image', img)\n"
            "  cv2.waitKey(0)\n"
            "  cv2.destroyAllWindows()\n\n"
            "  # Convert to grayscale\n"
            "  gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)\n\n"
            "  # Resize image\n"
            "  resized = cv2.resize(img, (200, 200))\n\n"
            "  # Save image\n"
            "  cv2.imwrite('output.jpg', resized)\n\n"
            "Common uses:\n"
            "  Face detection, edge detection, image filtering,\n"
            "  video capture, object tracking.",
        ],
    },

    # ── Tkinter ───────────────────────────────────────────────────
    {
        "patterns": [
            r"\btkinter\b",
            r"\bwhat\s+is\s+tkinter\b",
            r"\bgui\s+in\s+python\b",
            r"\btkinter\s+in\s+python\b",
        ],
        "responses": [
            "TKINTER (GUI Library in Python)\n"
            "Tkinter is Python's built-in library for creating\n"
            "Graphical User Interface (GUI) applications.\n"
            "No installation needed — comes with Python.\n\n"
            "Import: import tkinter as tk\n\n"
            "Basic window:\n"
            "  root = tk.Tk()\n"
            "  root.title('My App')\n"
            "  root.geometry('400x300')\n\n"
            "  label = tk.Label(root, text='Hello!')\n"
            "  label.pack()\n\n"
            "  btn = tk.Button(root, text='Click Me',\n"
            "                  command=lambda: print('Clicked!'))\n"
            "  btn.pack()\n\n"
            "  root.mainloop()     # start event loop\n\n"
            "Common widgets:\n"
            "  Label, Button, Entry, Text,\n"
            "  Frame, Canvas, Listbox, Scrollbar,\n"
            "  Checkbutton, Radiobutton, Scale\n\n"
            "Layout managers:\n"
            "  .pack()   .grid()   .place()",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  UNIT 8 — PYTHON SQL DATABASE ACCESS
    # ══════════════════════════════════════════════════════════════

    # ── Python SQL Overview ───────────────────────────────────────
    {
        "patterns": [
            r"\bpython\s+sql\b",
            r"\bpython\s+database\b",
            r"\bdatabase\s+access\s+python\b",
            r"\bpython\s+sql\s+database\b",
            r"\bdata\s+driven\s+program\b",
        ],
        "responses": [
            "PYTHON SQL DATABASE ACCESS\n"
            "Python can connect to databases to store and retrieve data.\n"
            "This is called data-driven programming.\n\n"
            "Common databases used with Python:\n"
            "  SQLite    - built-in, no server needed (sqlite3 module)\n"
            "  MySQL     - install mysql-connector-python\n"
            "  PostgreSQL- install psycopg2\n"
            "  Oracle    - install cx_Oracle\n\n"
            "SQLite (simplest, no installation needed):\n"
            "  import sqlite3\n"
            "  conn = sqlite3.connect('students.db')\n"
            "  cursor = conn.cursor()\n\n"
            "Database operations follow the CRUD pattern:\n"
            "  C - Create (INSERT)\n"
            "  R - Read   (SELECT)\n"
            "  U - Update (UPDATE)\n"
            "  D - Delete (DELETE)\n\n"
            "Always COMMIT to save changes and CLOSE connection when done.",
        ],
    },

    # ── Database Connection ───────────────────────────────────────
    {
        "patterns": [
            r"\bdatabase\s+connection\s+python\b",
            r"\bconnect\s+to\s+database\s+python\b",
            r"\bsqlite3\s+connect\b",
        ],
        "responses": [
            "DATABASE CONNECTION IN PYTHON (SQLite)\n\n"
            "import sqlite3\n\n"
            "# Connect to database (creates file if not exists)\n"
            "conn   = sqlite3.connect('mydb.db')\n"
            "cursor = conn.cursor()\n\n"
            "# Create a table\n"
            "cursor.execute('''\n"
            "    CREATE TABLE IF NOT EXISTS students (\n"
            "        id    INTEGER PRIMARY KEY AUTOINCREMENT,\n"
            "        name  TEXT NOT NULL,\n"
            "        marks REAL\n"
            "    )\n"
            "''')\n"
            "conn.commit()\n\n"
            "# Always close the connection when done\n"
            "conn.close()\n\n"
            "Using context manager (auto-closes):\n"
            "  with sqlite3.connect('mydb.db') as conn:\n"
            "      cursor = conn.cursor()\n"
            "      # operations here",
        ],
    },

    # ── INSERT ────────────────────────────────────────────────────
    {
        "patterns": [
            r"\binsert\s+(record|data)\s+python\b",
            r"\bpython\s+insert\s+sql\b",
            r"\bsql\s+insert\s+python\b",
            r"\bdatabase\s+insert\b",
        ],
        "responses": [
            "INSERT OPERATION IN PYTHON SQL\n\n"
            "Insert one record:\n"
            "  conn   = sqlite3.connect('mydb.db')\n"
            "  cursor = conn.cursor()\n\n"
            "  cursor.execute(\n"
            "      'INSERT INTO students (name, marks) VALUES (?, ?)',\n"
            "      ('Alice', 92.5)\n"
            "  )\n"
            "  conn.commit()\n"
            "  conn.close()\n\n"
            "Insert multiple records at once:\n"
            "  data = [('Bob', 88), ('Carol', 95), ('Dave', 72)]\n"
            "  cursor.executemany(\n"
            "      'INSERT INTO students (name, marks) VALUES (?, ?)',\n"
            "      data\n"
            "  )\n"
            "  conn.commit()\n\n"
            "IMPORTANT: Always use '?' placeholders, NOT f-strings,\n"
            "to prevent SQL Injection attacks.\n"
            "BAD : f'INSERT INTO ... VALUES ({name})'  <- unsafe\n"
            "GOOD: 'INSERT INTO ... VALUES (?)', (name,)  <- safe",
        ],
    },

    # ── SELECT / READ ─────────────────────────────────────────────
    {
        "patterns": [
            r"\bselect\s+(record|data)\s+python\b",
            r"\bpython\s+select\s+sql\b",
            r"\bsql\s+select\s+python\b",
            r"\bfetchall\b",
            r"\bfetchone\b",
            r"\bread\s+(record|data)\s+from\s+database\b",
        ],
        "responses": [
            "READ (SELECT) OPERATION IN PYTHON SQL\n\n"
            "conn   = sqlite3.connect('mydb.db')\n"
            "cursor = conn.cursor()\n\n"
            "# Fetch ALL records\n"
            "cursor.execute('SELECT * FROM students')\n"
            "rows = cursor.fetchall()\n"
            "for row in rows:\n"
            "    print(row)\n\n"
            "# Fetch ONE record\n"
            "cursor.execute('SELECT * FROM students WHERE id = ?', (1,))\n"
            "row = cursor.fetchone()\n"
            "print(row)\n\n"
            "# Fetch limited records\n"
            "cursor.execute('SELECT * FROM students WHERE marks > ?', (80,))\n"
            "results = cursor.fetchmany(5)  # fetch max 5 rows\n\n"
            "# Column names\n"
            "cursor.execute('SELECT name, marks FROM students')\n"
            "for name, marks in cursor.fetchall():\n"
            "    print(f'{name}: {marks}')\n\n"
            "conn.close()",
        ],
    },

    # ── UPDATE ────────────────────────────────────────────────────
    {
        "patterns": [
            r"\bupdate\s+(record|data)\s+python\b",
            r"\bpython\s+update\s+sql\b",
            r"\bsql\s+update\s+python\b",
            r"\bdatabase\s+update\b",
        ],
        "responses": [
            "UPDATE OPERATION IN PYTHON SQL\n\n"
            "conn   = sqlite3.connect('mydb.db')\n"
            "cursor = conn.cursor()\n\n"
            "# Update a record\n"
            "cursor.execute(\n"
            "    'UPDATE students SET marks = ? WHERE name = ?',\n"
            "    (95.0, 'Alice')\n"
            ")\n"
            "conn.commit()\n\n"
            "# Check how many rows were updated\n"
            "print('Rows updated:', cursor.rowcount)\n\n"
            "# Update all records matching a condition\n"
            "cursor.execute(\n"
            "    'UPDATE students SET marks = marks + 5 WHERE marks < 50'\n"
            ")\n"
            "conn.commit()\n"
            "conn.close()\n\n"
            "Always COMMIT after UPDATE to save changes to the database.",
        ],
    },

    # ── DELETE ────────────────────────────────────────────────────
    {
        "patterns": [
            r"\bdelete\s+(record|data)\s+python\b",
            r"\bpython\s+delete\s+sql\b",
            r"\bsql\s+delete\s+python\b",
            r"\bdatabase\s+delete\b",
        ],
        "responses": [
            "DELETE OPERATION IN PYTHON SQL\n\n"
            "conn   = sqlite3.connect('mydb.db')\n"
            "cursor = conn.cursor()\n\n"
            "# Delete a specific record\n"
            "cursor.execute(\n"
            "    'DELETE FROM students WHERE id = ?',\n"
            "    (3,)\n"
            ")\n"
            "conn.commit()\n"
            "print('Rows deleted:', cursor.rowcount)\n\n"
            "# Delete all records matching a condition\n"
            "cursor.execute(\n"
            "    'DELETE FROM students WHERE marks < 35'\n"
            ")\n"
            "conn.commit()\n\n"
            "# Delete ALL records from a table\n"
            "cursor.execute('DELETE FROM students')\n"
            "conn.commit()\n\n"
            "conn.close()\n\n"
            "WARNING: DELETE without WHERE deletes ALL rows!\n"
            "Always double-check your WHERE condition before deleting.",
        ],
    },

    # ── COMMIT and ROLLBACK ───────────────────────────────────────
    {
        "patterns": [
            r"\bcommit\s+(and\s+)?rollback\b",
            r"\brollback\s+python\b",
            r"\bpython\s+commit\b",
            r"\btransaction\s+python\b",
            r"\bdatabase\s+transaction\b",
        ],
        "responses": [
            "COMMIT AND ROLLBACK IN PYTHON SQL\n\n"
            "COMMIT: Saves all changes made in the current transaction\n"
            "        permanently to the database.\n"
            "  conn.commit()\n\n"
            "ROLLBACK: Undoes all changes made since the last COMMIT.\n"
            "          Used when an error occurs and you want to cancel.\n"
            "  conn.rollback()\n\n"
            "Example with error handling:\n"
            "  conn = sqlite3.connect('mydb.db')\n"
            "  try:\n"
            "      cursor = conn.cursor()\n"
            "      cursor.execute('INSERT INTO accounts VALUES (?, ?)',\n"
            "                     ('Alice', 1000))\n"
            "      cursor.execute('UPDATE accounts SET balance = balance - 500\n"
            "                      WHERE name = ?', ('Bob',))\n"
            "      conn.commit()          # save if all OK\n"
            "      print('Transaction successful')\n"
            "  except Exception as e:\n"
            "      conn.rollback()        # undo if error\n"
            "      print('Transaction failed:', e)\n"
            "  finally:\n"
            "      conn.close()\n\n"
            "Autocommit: By default SQLite does NOT autocommit.\n"
            "You MUST call commit() to save changes.",
        ],
    },

    # ── Python general overview (catch-all for python questions) ──
    {
        "patterns": [
            r"\bpython\s+syllabus\b",
            r"\bpython\s+topics\b",
            r"\bpython\b",
        ],
        "responses": [
            "PYTHON TOPICS I KNOW\n"
            "  Unit 1 - Introduction, Interpreter, Shell, Indentation,\n"
            "           Identifiers, Keywords, Literals, Strings,\n"
            "           Operators, Input/Output\n"
            "  Unit 2 - Branching, Looping, break/continue/pass,\n"
            "           Functions, Default Arguments, Scope,\n"
            "           Docstrings, Lambda, Map & Filter\n"
            "  Unit 3 - List, Nested List, Tuple, Set, Dictionary\n"
            "  Unit 4 - Exceptions, try-except-finally,\n"
            "           Multiple Exceptions, Custom Exceptions\n"
            "  Unit 5 - File Handling, read/readline/readlines,\n"
            "           write/writelines, Config & Log files\n"
            "  Unit 6 - OOP, Classes, Instance Methods, Inheritance,\n"
            "           Polymorphism, Exception Classes\n"
            "  Unit 7 - NumPy, Matplotlib, OpenCV, Tkinter\n"
            "  Unit 8 - SQLite, INSERT, SELECT, UPDATE, DELETE,\n"
            "           COMMIT, ROLLBACK\n"
            "Ask me about any topic!",
        ],
    },
]
    {
        "patterns": [r"\bwhat\s+is\s+python\b", r"\bdefine\s+python\b", r"\babout\s+python\b"],
        "responses": [
            "PYTHON\n"
            "Python is a high-level, interpreted, general-purpose programming language\n"
            "created by Guido van Rossum in 1991. It emphasises code readability with\n"
            "clean, English-like syntax and supports procedural, object-oriented,\n"
            "and functional programming paradigms.",
        ],
    },
    {
        "patterns": [r"\bpython\s+list\b", r"\bwhat\s+is\s+a?\s*list\s+in\s+python\b"],
        "responses": [
            "PYTHON LIST\n"
            "An ordered, mutable collection that can hold mixed data types.\n"
            "Syntax  : my_list = [1, 'hello', 3.14]\n"
            "Methods : .append(), .remove(), .sort(), .pop(), .extend()",
        ],
    },
    {
        "patterns": [r"\bpython\s+tuple\b", r"\bwhat\s+is\s+a?\s*tuple\b"],
        "responses": [
            "PYTHON TUPLE\n"
            "An ordered, immutable sequence in Python.\n"
            "Syntax  : my_tuple = (1, 2, 3)\n"
            "Tuples are faster than lists and are used for fixed/constant data.",
        ],
    },
    {
        "patterns": [r"\bpython\s+dict(ionary)?\b", r"\bwhat\s+is\s+a?\s*dict\b"],
        "responses": [
            "PYTHON DICTIONARY\n"
            "Stores key-value pairs.\n"
            "Syntax  : d = {'name': 'Alice', 'age': 20}\n"
            "Keys must be unique and immutable.\n"
            "Use d.keys(), d.values(), d.items() to iterate.",
        ],
    },
    {
        "patterns": [r"\boop\b", r"\bobject[- ]oriented\b", r"\bclass(es)?\s+in\s+python\b"],
        "responses": [
            "OOP IN PYTHON\n"
            "Classes are blueprints for objects. Four pillars:\n"
            "  Encapsulation  - bundling data and methods\n"
            "  Inheritance    - child class reuses parent class\n"
            "  Polymorphism   - same interface, different behaviour\n"
            "  Abstraction    - hiding implementation details\n\n"
            "Example:\n"
            "  class Animal:\n"
            "      def __init__(self, name):\n"
            "          self.name = name\n"
            "      def speak(self):\n"
            "          return self.name + ' makes a sound'",
        ],
    },
    {
        "patterns": [r"\blambda\b", r"\banonymous\s+function\b"],
        "responses": [
            "LAMBDA FUNCTION\n"
            "A small anonymous function.\n"
            "Syntax  : lambda arguments: expression\n"
            "Example : square = lambda x: x**2\n"
            "          square(5) returns 25\n"
            "Useful with map(), filter(), and sorted().",
        ],
    },
    {
        "patterns": [r"\bdecorator\b"],
        "responses": [
            "DECORATOR\n"
            "Wraps another function to extend its behaviour without modifying it.\n"
            "Used with the @ symbol.\n"
            "Examples: @staticmethod, @property, @login_required",
        ],
    },
    {
        "patterns": [r"\bgenerator\b"],
        "responses": [
            "GENERATOR\n"
            "Uses yield to return values one at a time, saving memory.\n"
            "Example:\n"
            "  def count_up(n):\n"
            "      for i in range(n):\n"
            "          yield i\n"
            "Generators are lazy iterators - values computed on demand.",
        ],
    },
    {
        "patterns": [r"\bpython\b"],
        "responses": [
            "PYTHON TOPICS I KNOW\n"
            "Lists, tuples, dictionaries, OOP, lambda, decorators,\n"
            "generators, loops, functions, and more.\n"
            "Ask me any of these!",
        ],
    },

    # ═══════════════════════════════════════════════════════════════
    #  DBMS
    # ═══════════════════════════════════════════════════════════════
    {
        "patterns": [r"\bwhat\s+is\s+dbms\b", r"\bdefine\s+dbms\b", r"\babout\s+dbms\b"],
        "responses": [
            "DBMS (DATABASE MANAGEMENT SYSTEM)\n"
            "Software for managing databases - creating, retrieving, updating, deleting data.\n"
            "Examples: MySQL, PostgreSQL, Oracle, SQLite.\n"
            "Ensures data integrity, security, and concurrent access.",
        ],
    },
    {
        "patterns": [r"\bsql\b", r"\bstructured\s+query\b"],
        "responses": [
            "SQL (STRUCTURED QUERY LANGUAGE)\n"
            "Standard language for relational databases.\n"
            "  DDL : CREATE, ALTER, DROP\n"
            "  DML : SELECT, INSERT, UPDATE, DELETE\n"
            "  DCL : GRANT, REVOKE\n"
            "  TCL : COMMIT, ROLLBACK",
        ],
    },
    {
        "patterns": [r"\bnormalization\b"],
        "responses": [
            "NORMALIZATION\n"
            "Reduces redundancy and improves data integrity. Normal Forms:\n"
            "  1NF  - Atomic values, no repeating groups\n"
            "  2NF  - 1NF + no partial dependency\n"
            "  3NF  - 2NF + no transitive dependency\n"
            "  BCNF - Stronger version of 3NF",
        ],
    },
    {
        "patterns": [r"\bprimary\s+key\b"],
        "responses": [
            "PRIMARY KEY\n"
            "Uniquely identifies each row in a table.\n"
            "Rules: must be unique, cannot be NULL, only one per table.",
        ],
    },
    {
        "patterns": [r"\bforeign\s+key\b"],
        "responses": [
            "FOREIGN KEY\n"
            "Links two tables by referencing another table's Primary Key.\n"
            "Enforces referential integrity - related data must exist.",
        ],
    },
    {
        "patterns": [r"\bjoin\b"],
        "responses": [
            "SQL JOINS\n"
            "Combine rows from two or more tables:\n"
            "  INNER JOIN - matching rows in both tables\n"
            "  LEFT JOIN  - all rows from left + matching from right\n"
            "  RIGHT JOIN - all rows from right + matching from left\n"
            "  FULL JOIN  - all rows from both tables",
        ],
    },
    {
        "patterns": [r"\btransaction\b", r"\bacid\b"],
        "responses": [
            "ACID PROPERTIES OF TRANSACTIONS\n"
            "  Atomicity   - all or nothing\n"
            "  Consistency - DB moves between valid states\n"
            "  Isolation   - concurrent transactions do not interfere\n"
            "  Durability  - committed data survives failures",
        ],
    },
    {
        "patterns": [r"\bdbms\b", r"\bdatabase\b"],
        "responses": [
            "DBMS TOPICS I KNOW\n"
            "SQL, normalization, primary/foreign keys, JOINs,\n"
            "transactions, ACID, ER diagrams, indexing.\n"
            "Ask me any of these!",
        ],
    },

    # ═══════════════════════════════════════════════════════════════
    #  OPERATING SYSTEMS
    # ═══════════════════════════════════════════════════════════════
    {
        "patterns": [r"\bwhat\s+is\s+(an?\s+)?operating\s+system\b",
                     r"\bdefine\s+os\b", r"\bwhat\s+is\s+(an?\s+)?os\b"],
        "responses": [
            "OPERATING SYSTEM\n"
            "System software that manages hardware and software resources\n"
            "and provides services for programs.\n"
            "Examples: Windows, Linux, macOS, Android.\n"
            "Key functions: process management, memory management,\n"
            "file system management, I/O management.",
        ],
    },
    {
        "patterns": [r"\bprocess\s+scheduling\b", r"\bcpu\s+scheduling\b",
                     r"\bscheduling\s+algorithm\b"],
        "responses": [
            "CPU SCHEDULING ALGORITHMS\n"
            "  FCFS        - First Come First Served (non-preemptive)\n"
            "  SJF         - Shortest Job First (min. avg. waiting time)\n"
            "  Round Robin - Fixed time quantum per process\n"
            "  Priority    - Higher priority process runs first\n"
            "  MLQF        - Multi-Level Queue with Feedback",
        ],
    },
    {
        "patterns": [r"\bdeadlock\b"],
        "responses": [
            "DEADLOCK\n"
            "Processes wait for resources held by each other (circular wait).\n"
            "Coffman's 4 necessary conditions:\n"
            "  1. Mutual Exclusion\n"
            "  2. Hold and Wait\n"
            "  3. No Preemption\n"
            "  4. Circular Wait\n"
            "Prevention: break any one condition.\n"
            "Detection: resource allocation graphs.",
        ],
    },
    {
        "patterns": [r"\bpaging\b"],
        "responses": [
            "PAGING\n"
            "Divides physical memory into fixed-size frames and logical\n"
            "memory into pages of the same size.\n"
            "The OS maintains a page table to map logical to physical addresses.\n"
            "Eliminates external fragmentation.",
        ],
    },
    {
        "patterns": [r"\bvirtual\s+memory\b"],
        "responses": [
            "VIRTUAL MEMORY\n"
            "Lets a program use more memory than physically available\n"
            "by storing parts on disk (swap space).\n"
            "Technique: Demand Paging - pages loaded only when needed.\n"
            "Enables multiprogramming and process isolation.",
        ],
    },
    {
        "patterns": [r"\bthread\b", r"\bmultithreading\b"],
        "responses": [
            "THREADS AND MULTITHREADING\n"
            "A Thread is the smallest unit of CPU execution within a process.\n"
            "Threads share memory and resources of their parent process.\n"
            "Multithreading allows concurrent execution,\n"
            "improving performance on multi-core CPUs.",
        ],
    },
    {
        "patterns": [r"\bkernel\b"],
        "responses": [
            "KERNEL\n"
            "The core of an OS, managing hardware resources.\n"
            "Types:\n"
            "  Monolithic Kernel - all services in one block (Linux)\n"
            "  Microkernel       - minimal kernel, services in user space (Minix)\n"
            "  Hybrid Kernel     - combination (Windows NT, macOS)",
        ],
    },
    {
        "patterns": [r"\bos\b", r"\boperating\s+system\b"],
        "responses": [
            "OS TOPICS I KNOW\n"
            "Scheduling, deadlock, paging, virtual memory,\n"
            "threads, kernel, semaphores, file systems.\n"
            "Ask me any of these!",
        ],
    },

    # ═══════════════════════════════════════════════════════════════
    #  COMPUTER NETWORKS
    # ═══════════════════════════════════════════════════════════════
    {
        "patterns": [r"\bwhat\s+is\s+(a\s+)?computer\s+network\b",
                     r"\bdefine\s+(computer\s+)?network\b"],
        "responses": [
            "COMPUTER NETWORK\n"
            "A collection of interconnected devices that communicate\n"
            "and share resources.\n"
            "Types: LAN, WAN, MAN, PAN.\n"
            "Networks use protocols to standardise communication.",
        ],
    },
    {
        "patterns": [r"\bosi\s+model\b", r"\bosi\s+layer\b", r"\b7\s+layer\b"],
        "responses": [
            "OSI MODEL - 7 LAYERS\n"
            "  7. Application   - HTTP, FTP, DNS\n"
            "  6. Presentation  - encryption, compression\n"
            "  5. Session       - session management\n"
            "  4. Transport     - TCP/UDP, segments\n"
            "  3. Network       - IP routing, packets\n"
            "  2. Data Link     - MAC address, frames (Ethernet)\n"
            "  1. Physical      - bits, cables",
        ],
    },
    {
        "patterns": [r"\btcp\s*/?ip\b"],
        "responses": [
            "TCP/IP PROTOCOL SUITE\n"
            "The foundational protocol suite of the internet.\n"
            "TCP: connection-oriented, reliable, ordered delivery.\n"
            "IP : handles logical addressing and routing.\n"
            "Together they ensure data reaches the right destination reliably.",
        ],
    },
    {
        "patterns": [r"\bip\s+address\b", r"\bipv4\b", r"\bipv6\b"],
        "responses": [
            "IP ADDRESSES\n"
            "  IPv4 - 32-bit  e.g. 192.168.1.1  (~4.3 billion addresses)\n"
            "  IPv6 - 128-bit e.g. 2001:0db8::1 (virtually unlimited)\n"
            "  Private ranges: 192.168.x.x, 10.x.x.x (not routable on internet)",
        ],
    },
    {
        "patterns": [r"\bhttp\b", r"\bhttps\b"],
        "responses": [
            "HTTP / HTTPS\n"
            "HTTP: HyperText Transfer Protocol for the Web. Stateless, text-based.\n"
            "HTTPS: HTTP + TLS/SSL encryption for security.\n"
            "Methods: GET, POST, PUT, DELETE, PATCH.",
        ],
    },
    {
        "patterns": [r"\bdns\b"],
        "responses": [
            "DNS (DOMAIN NAME SYSTEM)\n"
            "Translates domain names to IP addresses.\n"
            "Flow: Browser -> Local cache -> Recursive Resolver\n"
            "   -> Root Server -> TLD Server -> Authoritative Server",
        ],
    },
    {
        "patterns": [r"\bfirewall\b"],
        "responses": [
            "FIREWALL\n"
            "Monitors and filters network traffic based on security rules.\n"
            "Types:\n"
            "  Packet Filtering    - inspect headers\n"
            "  Stateful Inspection - track connection state\n"
            "  Application-Layer   - deep packet inspection (proxy)\n"
            "  NGFW                - Next-Generation Firewall",
        ],
    },
    {
        "patterns": [r"\bsubnet(ting)?\b"],
        "responses": [
            "SUBNETTING\n"
            "Divides a network into smaller sub-networks.\n"
            "Subnet mask (e.g. 255.255.255.0 or /24) defines\n"
            "network vs. host portions.\n"
            "CIDR example: 192.168.1.0/24 -> 256 addresses, 254 usable hosts.",
        ],
    },
    {
        "patterns": [r"\bnetwork\b"],
        "responses": [
            "COMPUTER NETWORKS TOPICS I KNOW\n"
            "OSI model, TCP/IP, IP addresses, HTTP/HTTPS,\n"
            "DNS, firewalls, subnetting, routing.\n"
            "Ask me any of these!",
        ],
    },

    # ═══════════════════════════════════════════════════════════════
    #  COMPILER DESIGN
    # ═══════════════════════════════════════════════════════════════
    {
        "patterns": [r"\bwhat\s+is\s+(a\s+)?compiler\b",
                     r"\bdefine\s+compiler\b", r"\babout\s+compiler\b"],
        "responses": [
            "COMPILER\n"
            "System software that translates a high-level source program\n"
            "into low-level machine code.\n"
            "Phases: Lexical Analysis -> Syntax Analysis -> Semantic Analysis\n"
            "     -> Intermediate Code Generation -> Optimisation -> Code Generation\n"
            "Examples: GCC, Clang, javac.",
        ],
    },
    {
        "patterns": [r"\bphases\s+of\s+(a\s+)?compiler\b", r"\bcompiler\s+phases\b"],
        "responses": [
            "PHASES OF A COMPILER\n"
            "  1. Lexical Analysis         - tokenises source code\n"
            "  2. Syntax Analysis          - builds parse tree using CFG\n"
            "  3. Semantic Analysis        - type checking, scope resolution\n"
            "  4. Intermediate Code Gen    - generates 3-address code\n"
            "  5. Code Optimisation        - improves efficiency\n"
            "  6. Code Generation          - produces target machine code\n\n"
            "Supporting modules run across all phases:\n"
            "  Symbol Table  |  Error Handler",
        ],
    },
    {
        "patterns": [r"\blexical\s+analy(sis|zer)\b",
                     r"\brole\s+of\s+lexical\b", r"\bscanner\b"],
        "responses": [
            "LEXICAL ANALYSIS\n"
            "First phase of a compiler.\n"
            "The lexical analyser (scanner) reads source code character by character\n"
            "and groups them into tokens.\n"
            "It strips whitespace and comments, and reports lexical errors.\n"
            "Output: a token stream passed to the parser.",
        ],
    },
    {
        "patterns": [r"\btoken(s)?\b",
                     r"\bpattern(s)?\s+(in\s+compiler|of\s+token)\b",
                     r"\blexeme(s)?\b"],
        "responses": [
            "TOKENS, PATTERNS, AND LEXEMES\n"
            "  Token   - category/type: IDENTIFIER, NUMBER, KEYWORD\n"
            "  Pattern - regex rule describing what strings form a token\n"
            "            e.g. letter(letter|digit)* for identifiers\n"
            "  Lexeme  - actual matched string: count, 42, if\n\n"
            "Example: In  x = 5\n"
            "  'x' -> IDENTIFIER | '=' -> ASSIGN | '5' -> NUMBER",
        ],
    },
    {
        "patterns": [r"\binput\s+buffer(ing)?\b"],
        "responses": [
            "INPUT BUFFERING\n"
            "Efficient source reading using a two-buffer scheme.\n"
            "Two fixed-size buffers loaded alternately from disk.\n"
            "Two pointers:\n"
            "  lexemeBegin - start of current lexeme\n"
            "  forward     - scanning ahead\n"
            "A sentinel (eof) marks buffer end.",
        ],
    },
    {
        "patterns": [r"\bregular\s+expression(s)?\b", r"\bregex\s+in\s+compiler\b"],
        "responses": [
            "REGULAR EXPRESSIONS IN COMPILER DESIGN\n"
            "Formally specify token patterns.\n"
            "Operations on languages:\n"
            "  Union        : L union M  - strings in L or M\n"
            "  Concatenation: LM         - string from L then M\n"
            "  Kleene Star  : L*         - zero or more strings from L\n"
            "  Positive     : L+         - one or more strings from L\n\n"
            "Example: (a|b)*abb matches all strings of a/b ending in abb.",
        ],
    },
    {
        "patterns": [r"\bregular\s+definition(s)?\b"],
        "responses": [
            "REGULAR DEFINITIONS\n"
            "Give reusable names to regular expressions.\n"
            "Form: d1 -> r1,  d2 -> r2, ...\n\n"
            "Example:\n"
            "  digit  ->  0|1|...|9\n"
            "  digits ->  digit digit*\n"
            "  number ->  digits (.digits)? (E[+-]? digits)?",
        ],
    },
    {
        "patterns": [r"\bfinite\s+automata?\b", r"\bnfa\b", r"\bdfa\b",
                     r"\bdeterministic\s+finite\b", r"\bnon[- ]deterministic\b"],
        "responses": [
            "FINITE AUTOMATA\n"
            "Recognise regular languages and implement lexical analysers.\n\n"
            "NFA (Non-deterministic Finite Automaton)\n"
            "  - Multiple transitions per symbol; epsilon-moves allowed\n"
            "  - Easier to build from RE\n\n"
            "DFA (Deterministic Finite Automaton)\n"
            "  - Exactly one transition per symbol; no epsilon-moves\n"
            "  - Faster to simulate\n\n"
            "Pipeline:\n"
            "  RE -> NFA (Thompson's) -> DFA (Subset construction)\n"
            "     -> Minimised DFA -> Lexer code",
        ],
    },
    {
        "patterns": [r"\blex\b(?!\s*icon)", r"\blexical\s+analyzer\s+generator\b"],
        "responses": [
            "LEX - LEXICAL ANALYSER GENERATOR\n"
            "Automatic tool for building lexical analysers.\n"
            "Write a .l file with regex patterns + C actions.\n"
            "Lex compiles it into a DFA-based C program (lex.yy.c).\n"
            "Handles longest-match and rule-priority automatically.\n"
            "Modern version: Flex.",
        ],
    },
    {
        "patterns": [r"\bparsing\b", r"\brole\s+of\s+parser\b",
                     r"\bwhat\s+is\s+(a\s+)?parser\b"],
        "responses": [
            "PARSING (SYNTAX ANALYSIS)\n"
            "Second phase of a compiler.\n"
            "The parser checks the token stream against the CFG,\n"
            "builds a parse tree, and reports syntax errors.\n"
            "Two strategies:\n"
            "  Top-Down  - from root to leaves (LL parsers)\n"
            "  Bottom-Up - from leaves to root (LR parsers)",
        ],
    },
    {
        "patterns": [r"\bcontext[- ]free\s+grammar\b", r"\bcfg\b"],
        "responses": [
            "CONTEXT-FREE GRAMMAR (CFG)\n"
            "4-tuple G = (V, T, P, S)\n"
            "  V - Non-terminals (variables)\n"
            "  T - Terminals (tokens)\n"
            "  P - Production rules: A -> alpha\n"
            "  S - Start symbol\n\n"
            "CFGs describe most programming language syntax\n"
            "and generate strings via derivations.",
        ],
    },
    {
        "patterns": [r"\bparse\s+tree\b", r"\bderivation(s)?\b"],
        "responses": [
            "PARSE TREE AND DERIVATIONS\n"
            "Parse Tree: hierarchical structure of a derived string.\n"
            "  Interior nodes - non-terminals\n"
            "  Leaf nodes     - terminals\n\n"
            "Leftmost Derivation : always expand leftmost non-terminal\n"
            "Rightmost Derivation: always expand rightmost non-terminal\n"
            "Leaves (left-to-right) yield the original input string.",
        ],
    },
    {
        "patterns": [r"\bambiguit(y|ous)\b", r"\bdangling[- ]else\b"],
        "responses": [
            "AMBIGUITY AND DANGLING-ELSE\n"
            "Ambiguous grammar: a string has more than one parse tree.\n"
            "This gives different meanings to the same code.\n\n"
            "Dangling-Else Problem:\n"
            "  if E1 then if E2 then S1 else S2\n"
            "  The 'else' can match either 'if'.\n"
            "Resolution: associate 'else' with nearest unmatched 'then'\n"
            "using grammar rewriting.",
        ],
    },
    {
        "patterns": [r"\bleft\s+recursion\b", r"\belimination\s+of\s+left\s+recursion\b"],
        "responses": [
            "LEFT RECURSION ELIMINATION\n"
            "Left Recursion: A -> A alpha | beta\n"
            "(causes top-down parsers to loop forever)\n\n"
            "Elimination - replace with right-recursive rules:\n"
            "  A  -> beta A'\n"
            "  A' -> alpha A' | epsilon\n\n"
            "For indirect left recursion:\n"
            "Arrange non-terminals in order, substitute repeatedly.",
        ],
    },
    {
        "patterns": [r"\bleft\s+factor(ing)?\b"],
        "responses": [
            "LEFT FACTORING\n"
            "Refactors grammar to share common prefixes.\n\n"
            "Before: A -> alpha beta1 | alpha beta2\n"
            "After :\n"
            "  A  -> alpha A'\n"
            "  A' -> beta1 | beta2\n\n"
            "Required before building a predictive (LL) parser.",
        ],
    },
    {
        "patterns": [r"\brecursive\s+descent\b"],
        "responses": [
            "RECURSIVE DESCENT PARSER\n"
            "Top-down parser with one procedure per non-terminal.\n"
            "Each procedure calls others recursively to match its production.\n"
            "May backtrack if multiple alternatives exist.\n"
            "With left-factored, non-left-recursive grammar,\n"
            "it becomes a predictive parser (no backtracking needed).",
        ],
    },
    {
        "patterns": [r"\bll\s*\(?1\)?", r"\bpredictive\s+pars(er|ing)\b",
                     r"\bfirst\s+set\b", r"\bfollow\s+set\b"],
        "responses": [
            "LL(1) GRAMMAR AND PREDICTIVE PARSING\n"
            "Parsed top-down with 1 lookahead token.\n\n"
            "Key sets:\n"
            "  FIRST(alpha) - terminals beginning strings from alpha\n"
            "  FOLLOW(A)    - terminals that follow A in sentential forms\n\n"
            "Predictive Parsing Table M[A, a]:\n"
            "  If a in FIRST(alpha)            -> add A->alpha to M[A,a]\n"
            "  If epsilon in FIRST(alpha) and\n"
            "     a in FOLLOW(A)               -> add A->alpha to M[A,a]\n"
            "No cell should have multiple entries (else not LL(1)).",
        ],
    },
    {
        "patterns": [r"\bshift[- ]reduce\b", r"\bbottom[- ]up\s+pars(ing|er)\b",
                     r"\bhandle\b"],
        "responses": [
            "BOTTOM-UP PARSING / SHIFT-REDUCE\n"
            "Reduces string to start symbol using a stack.\n"
            "  Handle - substring matching RHS of a production\n"
            "  Shift  - push next input token onto stack\n"
            "  Reduce - pop handle, push LHS non-terminal\n"
            "  Conflicts: Shift-Reduce or Reduce-Reduce",
        ],
    },
    {
        "patterns": [r"\blr\s*\(?0\)?", r"\bslr\b", r"\blalr\b",
                     r"\blr\s*item(s)?\b", r"\bclosure\s+of\s+item\b",
                     r"\bgoto\s+function\b"],
        "responses": [
            "LR PARSERS\n"
            "Powerful bottom-up parsers.\n\n"
            "LR(0) Items: A -> alpha . beta  (dot shows progress)\n"
            "  Kernel items     - dot not at start (+ initial S'-> .S)\n"
            "  Non-kernel items - dot at start\n"
            "  Closure          - expand non-terminals after the dot\n"
            "  GOTO             - transition on symbol after dot\n\n"
            "Variants:\n"
            "  SLR(1)          - uses FOLLOW sets; simplest, may conflict\n"
            "  LALR(1)         - merges states with same core; practical\n"
            "  Canonical LR(1) - most powerful; many states",
        ],
    },
    {
        "patterns": [r"\byacc\b", r"\bparser\s+generator\b"],
        "responses": [
            "YACC (YET ANOTHER COMPILER COMPILER)\n"
            "Automatic LALR(1) parser generator.\n"
            "Write a .y file with grammar rules + semantic actions (C code).\n"
            "YACC generates y.tab.c.\n"
            "Used with Lex for a complete compiler front-end.\n"
            "Modern version: GNU Bison.",
        ],
    },
    {
        "patterns": [r"\bsyntax[- ]directed\s+(definition|translation|scheme)\b",
                     r"\bsdd\b", r"\bsdt\b"],
        "responses": [
            "SYNTAX-DIRECTED DEFINITION (SDD)\n"
            "Attaches semantic rules to grammar productions.\n"
            "Each symbol has attributes carrying semantic values.\n\n"
            "  Synthesized - computed from children (bottom-up)\n"
            "  Inherited   - passed from parent/siblings (top-down)\n\n"
            "S-attributed SDD: only synthesized attributes (suits LR).\n"
            "L-attributed SDD: attributes evaluated left-to-right (suits LL).",
        ],
    },
    {
        "patterns": [r"\bsynthesized\s+attribute(s)?\b",
                     r"\binherited\s+attribute(s)?\b"],
        "responses": [
            "SYNTHESIZED AND INHERITED ATTRIBUTES\n\n"
            "Synthesized Attributes\n"
            "  Computed from children nodes (bottom-up information flow).\n"
            "  Used in S-attributed SDDs.\n\n"
            "Inherited Attributes\n"
            "  Computed from parent/siblings (top-down information flow).\n"
            "  Used in L-attributed SDDs.\n\n"
            "Example: E -> E1 + T\n"
            "  E.val = E1.val + T.val   <- synthesized",
        ],
    },
    {
        "patterns": [r"\bdependency\s+graph\b", r"\bevaluation\s+order\b"],
        "responses": [
            "DEPENDENCY GRAPH AND EVALUATION ORDER\n"
            "Dependency Graph: shows flow of attribute values.\n"
            "  Each attribute instance is a node.\n"
            "  Edge b->c means c depends on b.\n\n"
            "A topological sort gives a valid evaluation order.\n"
            "Cyclic dependency graphs indicate an invalid SDD.",
        ],
    },
    {
        "patterns": [r"\bthree[- ]address\s+code\b", r"\b3[- ]address\s+code\b",
                     r"\bquadruple(s)?\b", r"\btriple(s)?\b",
                     r"\bssa\b", r"\bstatic\s+single[- ]assignment\b"],
        "responses": [
            "THREE-ADDRESS CODE (TAC)\n"
            "Each instruction: x = y op z\n\n"
            "Representation forms:\n"
            "  Quadruples       - (op, arg1, arg2, result): easy to optimise\n"
            "  Triples          - (op, arg1, arg2): result implicit by position\n"
            "  Indirect Triples - list of pointers to triples; easy to reorder\n"
            "  SSA Form         - each variable assigned exactly once",
        ],
    },
    {
        "patterns": [r"\bdag\b.*\bexpression\b", r"\bexpression\b.*\bdag\b",
                     r"\bdirected\s+acyclic\s+graph\b", r"\bvalue[- ]number\b"],
        "responses": [
            "DAG FOR EXPRESSIONS\n"
            "Shares common subexpressions as nodes with multiple parents.\n"
            "Unlike a syntax tree, avoids redundant computation.\n\n"
            "Value-Number Method:\n"
            "  Assign a number to each unique expression.\n"
            "  Before creating a node, check if equivalent exists.\n"
            "  If yes, reuse it -> Common Subexpression Elimination.",
        ],
    },
    {
        "patterns": [r"\btype\s+check(ing)?\b"],
        "responses": [
            "TYPE CHECKING\n"
            "Verifies operations are applied to compatible types.\n\n"
            "  Static  - at compile time (C, Java): catches errors early\n"
            "  Dynamic - at runtime (Python): more flexible\n\n"
            "Type coercion (implicit conversion) and overloading also handled.\n"
            "Example rule: if e1:int and e2:int then e1+e2:int",
        ],
    },
    {
        "patterns": [r"\bbackpatching\b"],
        "responses": [
            "BACKPATCHING\n"
            "Single-pass code generation technique for control flow.\n"
            "Instead of knowing jump targets upfront, maintain:\n"
            "  truelist  - incomplete jumps for true branch\n"
            "  falselist - incomplete jumps for false branch\n"
            "When target is known, patch (fill in) the addresses.\n"
            "Uses: makelist(), merge(), backpatch() operations.",
        ],
    },
    {
        "patterns": [r"\brun[- ]?time\s+environment\b",
                     r"\bstorage\s+organ(ization|isation)\b"],
        "responses": [
            "RUN-TIME STORAGE ORGANIZATION\n"
            "Memory is divided into regions:\n"
            "  Code segment - compiled instructions (fixed)\n"
            "  Static data  - global/static variables (fixed size)\n"
            "  Stack        - activation records for function calls (LIFO)\n"
            "  Heap         - dynamically allocated memory (malloc/new)\n\n"
            "Stack grows downward, heap grows upward (typical).",
        ],
    },
    {
        "patterns": [r"\bactivation\s+record\b", r"\bstack\s+alloc(ation)?\b",
                     r"\baccess\s+link\b", r"\bcontrol\s+link\b"],
        "responses": [
            "ACTIVATION RECORD (STACK FRAME)\n"
            "Created on the stack each time a function is called.\n"
            "Contains:\n"
            "  Return value    - result to send back to caller\n"
            "  Parameters      - actual argument values\n"
            "  Control link    - pointer to caller's frame\n"
            "  Access link     - for non-local variable access\n"
            "  Saved registers - caller's register state\n"
            "  Local variables - function's local data\n"
            "  Temporaries     - intermediate computed values",
        ],
    },
    {
        "patterns": [r"\bheap\s+manag(ement|er)\b",
                     r"\bgarbage\s+collect(ion|or)\b"],
        "responses": [
            "HEAP MANAGEMENT AND GARBAGE COLLECTION\n"
            "Garbage Collection: automatic reclamation of unused memory.\n\n"
            "Techniques:\n"
            "  Reference Counting  - free when count = 0\n"
            "                        Problem: circular references\n"
            "  Mark-and-Sweep      - mark reachable, sweep the rest\n"
            "  Mark-and-Compact    - mark, then compact live objects\n"
            "  Generational GC     - separate young/old generations\n"
            "                        (Java, Python use this)",
        ],
    },
    {
        "patterns": [r"\bcode\s+gen(er(ation|ator))?\b",
                     r"\btarget\s+(code|language)\b",
                     r"\bissues\s+in\s+code\s+gen\b"],
        "responses": [
            "CODE GENERATION\n"
            "Final compiler phase: IR -> machine code.\n\n"
            "Key design issues:\n"
            "  Instruction selection - map IR to machine instructions\n"
            "  Register allocation   - decide what lives in registers\n"
            "  Instruction ordering  - schedule to avoid pipeline stalls\n\n"
            "Input : 3-address code\n"
            "Output: Assembly or relocatable object code",
        ],
    },
    {
        "patterns": [r"\bbasic\s+block(s)?\b", r"\bflow\s+graph\b"],
        "responses": [
            "BASIC BLOCKS AND FLOW GRAPHS\n\n"
            "Basic Block: maximal sequence of instructions\n"
            "with no branches in or out (except at entry/exit).\n\n"
            "Flow Graph: basic blocks connected by directed edges\n"
            "representing possible control flow.\n\n"
            "Building a flow graph:\n"
            "  1. Find leaders: first instr, branch targets, post-branch instrs\n"
            "  2. Each leader starts a new basic block\n"
            "  3. Add sequential and branch edges between blocks",
        ],
    },
    {
        "patterns": [r"\bcommon\s+sub[- ]?expression\b",
                     r"\bdead\s+code\s+elim(ination)?\b",
                     r"\bconstant\s+fold(ing)?\b", r"\bstrength\s+reduction\b"],
        "responses": [
            "BASIC BLOCK OPTIMISATIONS (using DAG)\n\n"
            "  CSE - Common Subexpression Elimination\n"
            "        Reuse already-computed values\n\n"
            "  Dead Code Elimination\n"
            "        Remove assignments to never-used variables\n\n"
            "  Constant Folding\n"
            "        Evaluate constants at compile time: 2*3 -> 6\n\n"
            "  Strength Reduction\n"
            "        Replace expensive ops: x^2 -> x*x, 2*x -> x+x",
        ],
    },
    {
        "patterns": [r"\bpeephole\s+optim(ization|isation)?\b"],
        "responses": [
            "PEEPHOLE OPTIMISATION\n"
            "Slides a small window over generated instructions\n"
            "and replaces inefficient patterns. Examples:\n\n"
            "  LOAD R,a ; STORE R,a  -> remove redundant store\n"
            "  JUMP L1 ; L1:         -> remove unnecessary jump\n"
            "  x = x + 0             -> eliminate identity operation\n\n"
            "Run repeatedly until no more improvements.",
        ],
    },
    {
        "patterns": [r"\bdata[- ]flow\s+analy(sis|zer)?\b",
                     r"\bprincipal\s+source(s)?\s+of\s+optim\b"],
        "responses": [
            "DATA-FLOW ANALYSIS\n"
            "Collects information about how data flows across basic blocks.\n\n"
            "Principal Sources of Optimisation:\n"
            "  Global CSE         - common subexpressions across blocks\n"
            "  Copy Propagation   - replace y=x; use y  with  use x\n"
            "  Loop Optimisations - code motion, induction variable elim\n"
            "  Dead Code Elim     - globally unreachable code removal\n\n"
            "Key equations: gen/kill sets, IN/OUT sets solved iteratively.",
        ],
    },
    {
        "patterns": [r"\bcompiler\s+design\b", r"\bcompiler\b"],
        "responses": [
            "COMPILER DESIGN TOPICS I KNOW\n"
            "  Unit 1 - Phases, lexical analysis, tokens, RE, automata, Lex\n"
            "  Unit 2 - CFG, parse trees, LL(1), SLR, LALR, YACC\n"
            "  Unit 3 - SDD, attributes, 3-addr code, DAG, type checking\n"
            "  Unit 4 - Runtime environments, activation records, GC\n"
            "  Unit 5 - Code generation, basic blocks, peephole, data-flow\n"
            "Ask me about any topic!",
        ],
    },

    # ═══════════════════════════════════════════════════════════════
    #  ARTIFICIAL INTELLIGENCE
    # ═══════════════════════════════════════════════════════════════

    # ── Unit 1 — Introduction ──────────────────────────────────────
    {
        "patterns": [r"\bwhat\s+is\s+(artificial\s+intelligence|ai)\b",
                     r"\bdefine\s+(artificial\s+intelligence|ai)\b",
                     r"\bintroduction\s+to\s+(ai|artificial\s+intelligence)\b",
                     r"\babout\s+(artificial\s+intelligence|ai)\b"],
        "responses": [
            "ARTIFICIAL INTELLIGENCE\n"
            "AI is the science of making machines that can think, learn,\n"
            "and act intelligently like human beings.\n\n"
            "Coined by John McCarthy in 1956 at the Dartmouth Conference.\n\n"
            "Applications:\n"
            "  Natural Language Processing  - Siri, Google Translate\n"
            "  Computer Vision              - Face recognition, self-driving cars\n"
            "  Expert Systems               - Medical diagnosis, chess engines\n"
            "  Robotics                     - Industrial automation\n"
            "  Game Playing                 - AlphaGo, Deep Blue",
        ],
    },
    {
        "patterns": [r"\bturing\s+test\b"],
        "responses": [
            "TURING TEST\n"
            "Proposed by Alan Turing (1950) to measure machine intelligence.\n\n"
            "Setup:\n"
            "  A human judge chats (via text) with a human and a machine.\n"
            "  If the judge cannot reliably tell which is which,\n"
            "  the machine is said to be intelligent.\n\n"
            "Criticism: Tests only conversational ability, not true understanding.\n"
            "Alternative: Rational Agent approach - act to achieve the best outcome.",
        ],
    },
    {
        "patterns": [r"\brational\s+agent\b", r"\bagent\s+approach\b",
                     r"\bfour\s+approaches\s+to\s+ai\b"],
        "responses": [
            "RATIONAL AGENT APPROACH\n"
            "A Rational Agent acts to achieve the best expected outcome\n"
            "given its goals and available information.\n\n"
            "Four approaches to AI:\n"
            "  Think humanly    - cognitive modelling approach\n"
            "  Think rationally - laws of thought approach\n"
            "  Act humanly      - Turing test approach\n"
            "  Act rationally   - rational agent approach (most accepted today)\n\n"
            "Rational agent is preferred because it is\n"
            "more general and scientifically rigorous.",
        ],
    },
    {
        "patterns": [r"\bintelligent\s+agent\b", r"\bstructure\s+of\s+agent\b",
                     r"\bagent\s+and\s+environment\b", r"\bagent\s+type(s)?\b",
                     r"\bpeas\b"],
        "responses": [
            "INTELLIGENT AGENTS\n"
            "An agent perceives its environment via SENSORS\n"
            "and acts via ACTUATORS.\n\n"
            "PEAS Description (Task Environment):\n"
            "  P - Performance measure\n"
            "  E - Environment\n"
            "  A - Actuators\n"
            "  S - Sensors\n\n"
            "Types of Agents:\n"
            "  Simple Reflex      - acts only on current percept\n"
            "  Model-Based Reflex - maintains internal world model\n"
            "  Goal-Based         - acts to achieve goals\n"
            "  Utility-Based      - maximises a utility function\n"
            "  Learning Agent     - improves performance over time\n\n"
            "Environment properties:\n"
            "  Observable / Deterministic / Episodic / Static / Discrete",
        ],
    },

    # ── Unit 2 — Problem Solving and Search ───────────────────────
    {
        "patterns": [r"\bproblem\s+characteristic(s)?\b",
                     r"\bproduction\s+system\b",
                     r"\bcontrol\s+strateg(y|ies)\b"],
        "responses": [
            "PROBLEM CHARACTERISTICS & PRODUCTION SYSTEMS\n\n"
            "Problem Characteristics:\n"
            "  Decomposable           - can be split into subproblems\n"
            "  Ignorable/Recoverable  - steps can be ignored or undone\n"
            "  Predictable            - outcome is certain\n"
            "  Good solution defined  - absolute or relative\n\n"
            "Production System:\n"
            "  A set of IF-THEN rules + working memory + control strategy.\n\n"
            "Control Strategies:\n"
            "  Irrevocable  - no backtracking\n"
            "  Backtracking - undo and try another path",
        ],
    },
    {
        "patterns": [r"\bbreadth\s*[- ]?\s*first\s+search\b", r"\bbfs\b"],
        "responses": [
            "BREADTH FIRST SEARCH (BFS)\n"
            "Explores all nodes at depth d before depth d+1.\n"
            "Uses a QUEUE (FIFO).\n\n"
            "Properties:\n"
            "  Complete  : Yes (finds solution if one exists)\n"
            "  Optimal   : Yes (finds shallowest solution)\n"
            "  Time      : O(b^d)  b=branching factor, d=depth\n"
            "  Space     : O(b^d)  stores all frontier nodes\n\n"
            "Best when: solution is shallow, memory is not a constraint.",
        ],
    },
    {
        "patterns": [r"\bdepth\s*[- ]?\s*first\s+search\b", r"\bdfs\b"],
        "responses": [
            "DEPTH FIRST SEARCH (DFS)\n"
            "Explores as deep as possible before backtracking.\n"
            "Uses a STACK (LIFO).\n\n"
            "Properties:\n"
            "  Complete  : No (may get stuck in infinite loops)\n"
            "  Optimal   : No\n"
            "  Time      : O(b^m)  m = max depth\n"
            "  Space     : O(b*m)  only stores current path\n\n"
            "Advantage: Very memory efficient compared to BFS.",
        ],
    },
    {
        "patterns": [r"\bhill\s*[- ]?\s*climbing\b"],
        "responses": [
            "HILL CLIMBING\n"
            "A local search that always moves to the neighbour\n"
            "with the highest heuristic value (greedy).\n\n"
            "Variations:\n"
            "  Simple Hill Climbing     - first better neighbour\n"
            "  Steepest Ascent          - best among all neighbours\n"
            "  Stochastic Hill Climbing - random better neighbour\n"
            "  Simulated Annealing      - allows occasional worse moves\n\n"
            "Problems:\n"
            "  Local maxima  - stuck at non-global peak\n"
            "  Plateau       - flat region, no uphill move\n"
            "  Ridge         - narrow peak hard to navigate",
        ],
    },
    {
        "patterns": [r"\bbest\s*[- ]?\s*first\s+search\b"],
        "responses": [
            "BEST FIRST SEARCH\n"
            "Uses a heuristic h(n) to expand the most promising node first.\n"
            "Uses a PRIORITY QUEUE ordered by h(n).\n\n"
            "  Greedy Best-First - expands node closest to goal (by h(n))\n"
            "    Fast but not optimal.\n\n"
            "  A* Algorithm      - uses f(n) = g(n) + h(n)\n"
            "    g(n) = cost so far, h(n) = estimated cost to goal\n"
            "    Optimal and complete if h(n) is admissible.",
        ],
    },
    {
        "patterns": [r"\ba\*\b", r"\ba\s+star\b", r"\ba\*\s+algorithm\b"],
        "responses": [
            "A* ALGORITHM\n"
            "Most widely used informed search algorithm.\n\n"
            "Evaluation function: f(n) = g(n) + h(n)\n"
            "  g(n) - actual cost from start to node n\n"
            "  h(n) - heuristic estimate from n to goal\n"
            "  f(n) - estimated total cost through n\n\n"
            "Properties:\n"
            "  Complete : Yes\n"
            "  Optimal  : Yes, if h(n) is admissible\n"
            "             (never overestimates true cost)\n\n"
            "Admissible heuristic example:\n"
            "  Straight-line distance for route-finding.",
        ],
    },
    {
        "patterns": [r"\bheuristic(s)?\b", r"\bheuristic\s+search\b",
                     r"\badmissible\b"],
        "responses": [
            "HEURISTICS IN AI SEARCH\n"
            "A heuristic h(n) estimates the cost from node n to goal.\n\n"
            "Admissible Heuristic:\n"
            "  h(n) never overestimates the true cost.\n"
            "  Guarantees A* finds the optimal solution.\n\n"
            "Consistent (Monotone) Heuristic:\n"
            "  h(n) <= cost(n, n') + h(n') for every successor n'.\n"
            "  Stronger than admissibility.\n\n"
            "Common heuristics:\n"
            "  Manhattan distance - grid-based problems\n"
            "  Euclidean distance - route finding\n"
            "  Misplaced tiles    - 8-puzzle",
        ],
    },
    {
        "patterns": [r"\bconstraint\s+satisfaction\b", r"\bcsp\b"],
        "responses": [
            "CONSTRAINT SATISFACTION PROBLEM (CSP)\n"
            "Find values for variables that satisfy all constraints.\n\n"
            "Components:\n"
            "  Variables   - X1, X2, ..., Xn\n"
            "  Domains     - possible values for each variable\n"
            "  Constraints - restrictions on value combinations\n\n"
            "Examples: Map colouring, Sudoku, N-Queens.\n\n"
            "Techniques:\n"
            "  Backtracking search\n"
            "  Forward checking\n"
            "  Arc consistency (AC-3)",
        ],
    },
    {
        "patterns": [r"\bmeans[- ]end\s+analysis\b"],
        "responses": [
            "MEANS-END ANALYSIS\n"
            "Reduces the difference between current state and goal state.\n\n"
            "Steps:\n"
            "  1. Compare current state with goal state\n"
            "  2. Find the biggest difference\n"
            "  3. Find an operator that reduces that difference\n"
            "  4. Apply the operator (or achieve preconditions first)\n"
            "  5. Repeat until goal is reached\n\n"
            "Used in GPS (General Problem Solver) by Newell and Simon.",
        ],
    },
    {
        "patterns": [r"\bgame\s+playing\b", r"\bmin[- ]max\b", r"\bminimax\b"],
        "responses": [
            "GAME PLAYING AND MIN-MAX ALGORITHM\n"
            "Used for two-player zero-sum games (chess, tic-tac-toe).\n\n"
            "Min-Max Algorithm:\n"
            "  MAX player - tries to MAXIMISE the score (our agent)\n"
            "  MIN player - tries to MINIMISE the score (opponent)\n\n"
            "  1. Build game tree to terminal states\n"
            "  2. Assign utility values to terminal states\n"
            "  3. Back-propagate:\n"
            "       MAX nodes take the maximum child value\n"
            "       MIN nodes take the minimum child value\n"
            "  4. Root value is the best achievable score\n\n"
            "Problem: Exponential tree size O(b^d).",
        ],
    },
    {
        "patterns": [r"\balpha[- ]beta\b", r"\balpha\s+beta\s+prun(ing)?\b"],
        "responses": [
            "ALPHA-BETA PRUNING\n"
            "Optimisation of Min-Max that prunes branches that\n"
            "cannot affect the final decision.\n\n"
            "Two values maintained:\n"
            "  Alpha (α) - best value MAX can guarantee (starts -inf)\n"
            "  Beta  (β) - best value MIN can guarantee (starts +inf)\n\n"
            "Pruning rules:\n"
            "  At MIN node: if node value <= alpha -> prune (alpha cutoff)\n"
            "  At MAX node: if node value >= beta  -> prune (beta cutoff)\n\n"
            "Benefit: Reduces nodes searched from O(b^d) to O(b^(d/2)).",
        ],
    },

    # ── Unit 3 — Knowledge Representation ─────────────────────────
    {
        "patterns": [r"\bfirst\s+order\s+predicate\s+logic\b", r"\bfopl\b",
                     r"\bpredicate\s+logic\b"],
        "responses": [
            "FIRST ORDER PREDICATE LOGIC (FOPL)\n"
            "Extends propositional logic with objects and relations.\n\n"
            "Components:\n"
            "  Constants   - specific objects: John, 3\n"
            "  Variables   - x, y, z\n"
            "  Predicates  - relations: Loves(John, Mary)\n"
            "  Functions   - FatherOf(John)\n"
            "  Quantifiers - For All (for all x), There Exists (exists x)\n"
            "  Connectives - AND, OR, NOT, IMPLIES\n\n"
            "Example:\n"
            "  All humans are mortal:\n"
            "  ForAll x: Human(x) => Mortal(x)",
        ],
    },
    {
        "patterns": [r"\bresolution\s+principle\b", r"\bresolution\s+in\s+ai\b"],
        "responses": [
            "RESOLUTION PRINCIPLE\n"
            "A rule of inference for automated theorem proving.\n\n"
            "Steps:\n"
            "  1. Convert all statements to Conjunctive Normal Form (CNF)\n"
            "  2. Negate the goal (proof by contradiction)\n"
            "  3. Apply resolution rule:\n"
            "     From (P OR Q) and (NOT P OR R) derive (Q OR R)\n"
            "  4. Repeat until empty clause is derived\n"
            "     -> contradiction found -> original goal is proved\n\n"
            "Resolution is both sound and complete for FOL.",
        ],
    },
    {
        "patterns": [r"\bunification\b"],
        "responses": [
            "UNIFICATION\n"
            "Making two logical expressions identical by substituting variables.\n\n"
            "Example:\n"
            "  Loves(x, Mary) and Loves(John, y)\n"
            "  Unifier: {x/John, y/Mary}\n"
            "  Result : Loves(John, Mary)\n\n"
            "Most General Unifier (MGU): the most general substitution\n"
            "that makes two expressions identical.\n\n"
            "Used in Prolog and automated reasoning systems.",
        ],
    },
    {
        "patterns": [r"\bsemantic\s+net(work)?\b", r"\bsemantic\s+nets\b"],
        "responses": [
            "SEMANTIC NETWORKS\n"
            "A graph-based knowledge representation.\n\n"
            "  Nodes - represent objects or concepts\n"
            "  Edges - represent relationships between them\n\n"
            "Common relation types:\n"
            "  IS-A    - inheritance: Dog IS-A Animal\n"
            "  HAS-A   - composition: Dog HAS-A Tail\n"
            "  PART-OF - parthood relationship\n\n"
            "Supports property inheritance: properties of Animal\n"
            "are automatically inherited by Dog.\n\n"
            "Limitation: Difficult to represent rules and uncertainty.",
        ],
    },
    {
        "patterns": [r"\bconceptual\s+dependenc(y|ies)\b"],
        "responses": [
            "CONCEPTUAL DEPENDENCY (CD)\n"
            "Developed by Schank (1972) for representing sentence meaning.\n\n"
            "Based on primitive acts (ACTs):\n"
            "  ATRANS  - transfer of abstract object (give, take)\n"
            "  PTRANS  - physical transfer (go, move)\n"
            "  MTRANS  - transfer of mental information (tell, read)\n"
            "  MBUILD  - build new mental information (decide, imagine)\n"
            "  INGEST  - take in substance (eat, drink)\n\n"
            "Goal: language-independent meaning representation.\n"
            "Two sentences with the same meaning -> same CD structure.",
        ],
    },
    {
        "patterns": [r"\bframe(s)?\s+(in\s+ai|representation)\b",
                     r"\bscript(s)?\s+in\s+ai\b"],
        "responses": [
            "FRAMES AND SCRIPTS\n\n"
            "Frames (Minsky, 1975):\n"
            "  Data structures for stereotyped situations.\n"
            "  A frame has SLOTS (attributes) and FILLERS (values).\n"
            "  Example: Car frame\n"
            "    Make   : Toyota\n"
            "    Colour : Red\n"
            "    Wheels : 4\n"
            "  Supports default values and inheritance.\n\n"
            "Scripts (Schank and Abelson):\n"
            "  Represent a stereotyped sequence of events.\n"
            "  Example: Restaurant script\n"
            "    Enter -> Sit -> Order -> Eat -> Pay -> Leave",
        ],
    },
    {
        "patterns": [r"\bproduction\s+rule(s)?\b", r"\brule[- ]based\s+system\b"],
        "responses": [
            "PRODUCTION RULES\n"
            "Knowledge represented as IF-THEN rules.\n\n"
            "Format: IF <condition> THEN <action>\n\n"
            "Example:\n"
            "  IF temperature > 100 AND pressure > 50\n"
            "  THEN activate_alarm\n\n"
            "Components:\n"
            "  Rule base        - set of all IF-THEN rules\n"
            "  Working memory   - current facts\n"
            "  Inference engine - applies rules\n\n"
            "Chaining strategies:\n"
            "  Forward chaining  - data-driven (facts -> conclusions)\n"
            "  Backward chaining - goal-driven (goal -> required facts)\n\n"
            "Used in expert systems: MYCIN, XCON.",
        ],
    },
    {
        "patterns": [r"\bconceptual\s+graph(s)?\b"],
        "responses": [
            "CONCEPTUAL GRAPHS\n"
            "A logic-based knowledge representation by John Sowa (1976).\n\n"
            "Two types of nodes:\n"
            "  Concept nodes   - represent objects or situations\n"
            "  Relation nodes  - represent relationships\n\n"
            "Example: 'A cat is on a mat'\n"
            "  [Cat] -> (On) -> [Mat]\n\n"
            "Can be mapped to and from FOPL.\n"
            "More readable than pure logic for complex knowledge.",
        ],
    },
    {
        "patterns": [r"\bprolog\b", r"\bprogramming\s+in\s+logic\b"],
        "responses": [
            "PROLOG (Programming in Logic)\n"
            "A logic programming language based on First Order Logic.\n\n"
            "Key concepts:\n"
            "  Facts   - parent(tom, bob).\n"
            "  Rules   - grandparent(X,Z) :- parent(X,Y), parent(Y,Z).\n"
            "  Queries - ?- grandparent(tom, ann).\n\n"
            "Execution: SLD resolution with automatic backtracking.\n\n"
            "Features:\n"
            "  Pattern matching via unification\n"
            "  Automatic backtracking\n"
            "  Built-in list processing\n"
            "  Declarative programming style",
        ],
    },

    # ── Unit 4 — Uncertainty and Inconsistencies ──────────────────
    {
        "patterns": [r"\btruth\s+maintenance\b", r"\btms\b"],
        "responses": [
            "TRUTH MAINTENANCE SYSTEM (TMS)\n"
            "Manages beliefs and their justifications in a knowledge base.\n\n"
            "When new information contradicts old beliefs,\n"
            "the TMS identifies which beliefs to retract\n"
            "and maintains consistency automatically.\n\n"
            "Types:\n"
            "  JTMS - Justification-based TMS\n"
            "         tracks WHY each belief is held\n"
            "  ATMS - Assumption-based TMS\n"
            "         tracks WHICH assumptions support each belief\n\n"
            "Used in: Planning systems, diagnosis systems.",
        ],
    },
    {
        "patterns": [r"\bdefault\s+reasoning\b", r"\bnon[- ]monotonic\s+reasoning\b"],
        "responses": [
            "DEFAULT REASONING\n"
            "Reasoning with incomplete information using defaults.\n\n"
            "Default: 'In the absence of evidence to the contrary, assume X.'\n\n"
            "Example:\n"
            "  Default   : Birds fly.\n"
            "  Fact      : Tweety is a bird.\n"
            "  Conclusion: Tweety flies. (by default)\n"
            "  Exception : Tweety is a penguin -> retract conclusion.\n\n"
            "Non-monotonic reasoning:\n"
            "  Adding new facts CAN REDUCE conclusions.\n"
            "  Classical logic is monotonic (adding facts only adds conclusions).",
        ],
    },
    {
        "patterns": [r"\bprobabilistic\s+reasoning\b", r"\buncertainty\s+in\s+ai\b"],
        "responses": [
            "PROBABILISTIC REASONING\n"
            "Handles uncertainty using probability theory.\n\n"
            "Why needed?\n"
            "  Real-world knowledge is often incomplete or uncertain.\n"
            "  Example: 'It will probably rain tomorrow.'\n\n"
            "Key concepts:\n"
            "  Prior probability  P(A)   - before observing evidence\n"
            "  Posterior prob.    P(A|E) - after observing evidence E\n"
            "  Joint probability  P(A AND B)\n"
            "  Conditional prob.  P(A|B) = P(A AND B) / P(B)\n\n"
            "Tool: Bayesian networks model dependencies between variables.",
        ],
    },
    {
        "patterns": [r"\bbayes(ian)?\s*(theorem|inference|network|probability)?\b"],
        "responses": [
            "BAYESIAN PROBABILISTIC INFERENCE\n"
            "Based on Bayes' Theorem:\n\n"
            "  P(H|E) = P(E|H) * P(H) / P(E)\n\n"
            "  P(H)   - Prior: probability of hypothesis before evidence\n"
            "  P(E|H) - Likelihood: P(evidence) given hypothesis is true\n"
            "  P(H|E) - Posterior: updated probability after evidence\n"
            "  P(E)   - Normalising constant (total probability of evidence)\n\n"
            "Bayesian Network:\n"
            "  A DAG where nodes = random variables,\n"
            "  edges = conditional dependencies.\n"
            "  Used for: medical diagnosis, spam filtering, prediction.",
        ],
    },
    {
        "patterns": [r"\bpossible\s+world(s)?\b"],
        "responses": [
            "POSSIBLE WORLD REPRESENTATIONS\n"
            "Used to reason about uncertainty and modal logic.\n\n"
            "A possible world is a complete description of how\n"
            "things could be (not necessarily how they are).\n\n"
            "Applications:\n"
            "  Modal Logic  - 'It is POSSIBLE that P'\n"
            "               - 'It is NECESSARY that P'\n"
            "  Belief       - what an agent believes might be true\n"
            "  Knowledge    - what is known vs. what is merely possible\n\n"
            "Kripke Semantics: a set of worlds W with\n"
            "accessibility relations between worlds.",
        ],
    },

    # ── Unit 5 — Natural Language Processing ──────────────────────
    {
        "patterns": [r"\bnatural\s+language\s+processing\b", r"\bnlp\b",
                     r"\bunderstanding\s+natural\s+language\b"],
        "responses": [
            "NATURAL LANGUAGE PROCESSING (NLP)\n"
            "Enables computers to understand and generate human language.\n\n"
            "Levels of NLP:\n"
            "  Phonological  - sound patterns\n"
            "  Morphological - word structure (roots, affixes)\n"
            "  Syntactic     - sentence structure (parsing)\n"
            "  Semantic      - meaning of words and sentences\n"
            "  Pragmatic     - context and intent\n\n"
            "Applications:\n"
            "  Machine Translation, Chatbots, Sentiment Analysis,\n"
            "  Speech Recognition, Question Answering",
        ],
    },
    {
        "patterns": [r"\bparsing\s+technique(s)?\b",
                     r"\btop[- ]down\s+pars(ing|er)\b"],
        "responses": [
            "PARSING TECHNIQUES IN NLP\n"
            "Parsing determines the syntactic structure of a sentence.\n\n"
            "Top-Down Parsing:\n"
            "  Starts from S (start symbol), expands rules\n"
            "  until terminals match the input words.\n"
            "  Problem: may waste time on wrong expansions.\n\n"
            "Bottom-Up Parsing:\n"
            "  Starts from input words, reduces using grammar rules\n"
            "  until the start symbol S is reached.\n\n"
            "Chart Parsing:\n"
            "  Efficient dynamic programming approach.\n"
            "  Uses a chart (table) to store partial parses,\n"
            "  avoiding redundant computation.",
        ],
    },
    {
        "patterns": [r"\btransformational\s+grammar\b"],
        "responses": [
            "CONTEXT-FREE AND TRANSFORMATIONAL GRAMMARS\n\n"
            "Context-Free Grammar (CFG) in NLP:\n"
            "  Rules: S -> NP VP,  NP -> Det N,  VP -> V NP\n"
            "  Basis for most syntactic parsers.\n\n"
            "Transformational Grammar (Chomsky):\n"
            "  Two levels:\n"
            "    Deep structure    - underlying logical meaning\n"
            "    Surface structure - actual sentence form\n"
            "  Transformations map deep to surface structure.\n"
            "  Example: Active -> Passive voice transformation.\n"
            "  'The cat chased the mouse' ->\n"
            "  'The mouse was chased by the cat'",
        ],
    },
    {
        "patterns": [r"\brecursive\s+transition\s+net(work)?\b", r"\brtn\b",
                     r"\baugmented\s+transition\s+net(work)?\b", r"\batn\b"],
        "responses": [
            "TRANSITION NETWORKS IN NLP\n\n"
            "Recursive Transition Network (RTN):\n"
            "  A finite automaton extended to allow recursive calls.\n"
            "  Each arc can call another network (like a subroutine).\n"
            "  Equivalent to CFG; used for syntactic parsing.\n\n"
            "Augmented Transition Network (ATN):\n"
            "  RTN extended with REGISTERS to store grammatical info.\n"
            "  Registers hold: subject, object, tense, number, etc.\n"
            "  Can handle: passives, questions, relative clauses.\n"
            "  More powerful than simple CFG parsers.\n"
            "  Widely used in early NLP systems.",
        ],
    },

    # ── AI Overview ────────────────────────────────────────────────
    {
        "patterns": [r"\bartificial\s+intelligence\b"],
        "responses": [
            "ARTIFICIAL INTELLIGENCE TOPICS I KNOW\n"
            "  Unit 1 - Intro, Turing Test, Rational Agent,\n"
            "           Intelligent Agents, PEAS\n"
            "  Unit 2 - BFS, DFS, Hill Climbing, Best First Search,\n"
            "           A*, CSP, Means-End Analysis,\n"
            "           Min-Max, Alpha-Beta Pruning\n"
            "  Unit 3 - FOPL, Resolution, Unification,\n"
            "           Semantic Nets, CD, Frames, Scripts,\n"
            "           Production Rules, Conceptual Graphs, Prolog\n"
            "  Unit 4 - TMS, Default Reasoning, Probabilistic\n"
            "           Reasoning, Bayesian Inference, Possible Worlds\n"
            "  Unit 5 - NLP, Parsing, Transformational Grammar,\n"
            "           RTN, ATN\n"
            "Ask me about any topic!",
        ],
    },

    # ═══════════════════════════════════════════════════════════════
    #  GENERAL CS
    # ═══════════════════════════════════════════════════════════════
    {
        "patterns": [r"\balgorithm\b"],
        "responses": [
            "ALGORITHM\n"
            "A step-by-step procedure to solve a problem.\n"
            "Properties: Finiteness, Definiteness, Input, Output, Effectiveness.\n"
            "Common types:\n"
            "  Sorting   - Bubble, Merge, Quick\n"
            "  Searching - Linear, Binary\n"
            "  Graph     - BFS, DFS, Dijkstra",
        ],
    },
    {
        "patterns": [r"\bdata\s+structure\b"],
        "responses": [
            "DATA STRUCTURES\n"
            "Organise and store data efficiently.\n"
            "  Linear     - Array, Linked List, Stack, Queue\n"
            "  Non-Linear - Tree, Graph\n"
            "  Hash-based - Hash Table / Dictionary",
        ],
    },
    {
        "patterns": [r"\bwhat\s+(can|do)\s+you\s+(know|do|help)\b",
                     r"\byour\s+topic\b", r"\bhelp\b"],
        "responses": [
            "TOPICS I CAN HELP WITH\n"
            "  Python                  - syntax, OOP, data structures\n"
            "  DBMS                    - SQL, normalization, transactions\n"
            "  Operating Systems       - scheduling, memory, deadlock\n"
            "  Computer Networks       - OSI, TCP/IP, DNS, HTTP\n"
            "  Compiler Design         - phases, lexing, parsing, code gen\n"
            "  Artificial Intelligence - search, knowledge rep, NLP\n\n"
            "Just type your question!",
        ],
    },
    {
        "patterns": [r"\bwho\s+(are|made|built|created)\s+you\b",
                     r"\bwho\s+is\s+your\s+(creator|developer)\b"],
        "responses": [
            "ABOUT EDUBOT\n"
            "Designed and implemented by Group A,\n"
            "FYUGP B.Sc Computer Science (6th Semester)\n"
            "PDUAM, Dalgaon, Assam.\n\n"
            "Project Coordinator : Azgar Ali\n"
            "Group Members       : Mahmadul Hussain, Jalal Hoque\n"
            "                      Abidur Rahman, Toufiq",
        ],
    },
    {
        "patterns": [r"\byour\s+name\b", r"\bwhat\s+are\s+you\b",
                     r"\bwho\s+are\s+you\b"],
        "responses": [
            "I am EduBot - a rule-based AI chatbot built in Python\n"
            "using the 're' (regular expression) module.\n"
            "I provide academic assistance in Computer Science subjects.",
        ],
    },
]


# ═══════════════════════════════════════════════════════════════════
#  CORE ENGINE
# ═══════════════════════════════════════════════════════════════════

def get_response(user_input: str) -> str:
    """Match user input against rules; return a response string."""
    text = user_input.strip()
    if not text:
        return ""
    for rule in RULES:
        for pattern in rule["patterns"]:
            if re.search(pattern, text, re.IGNORECASE):
                return random.choice(rule["responses"])
    return (
        "I am not sure about that.\n"
        "I specialise in Python, DBMS, Operating Systems,\n"
        "Computer Networks, Compiler Design, and AI.\n"
        "Type 'help' to see what I can do!"
    )


# ═══════════════════════════════════════════════════════════════════
#  FLASK ROUTES
# ═══════════════════════════════════════════════════════════════════

@app.route("/")
def index():
    """Serve the main chat page."""
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    """Receive a message and return EduBot's response as JSON."""
    data    = request.get_json(silent=True) or {}
    message = data.get("message", "").strip()
    if not message:
        return jsonify({"response": "Please type something!"})
    response = get_response(message)
    return jsonify({"response": response})


# ═══════════════════════════════════════════════════════════════════
#  ENTRY POINT
# ═══════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)