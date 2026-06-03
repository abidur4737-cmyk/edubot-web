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
    # ══════════════════════════════════════════════════════════════
    #  UNIT 1 — INTRODUCTION TO DATABASE MANAGEMENT SYSTEMS
    # ══════════════════════════════════════════════════════════════

    # ── Basic Definitions ─────────────────────────────────────────
    {
        "patterns": [
            r"\bwhat\s+is\s+(a\s+)?database\b",
            r"\bbasic\s+definition(s)?\s+of\s+dbms\b",
            r"\bdata\s+information\s+metadata\b",
            r"\bdata\s+dictionary\b",
            r"\bdbms\s+concepts\b",
        ],
        "responses": [
            "BASIC DEFINITIONS AND CONCEPTS\n\n"
            "Data       : Raw, unprocessed facts. e.g. 42, 'Alice', 99.5\n"
            "Information: Processed data with meaning. e.g. 'Alice scored 99.5'\n"
            "Meta Data  : Data about data. Describes structure of the database.\n"
            "             e.g. column names, data types, constraints\n"
            "Data Dictionary: Stores metadata — names, types, sizes of all\n"
            "                 fields, tables, and relationships.\n\n"
            "Database   : An organised collection of related data stored\n"
            "             electronically for easy access and management.\n\n"
            "Fields     : A single attribute/column (e.g. 'Name', 'Age')\n"
            "Records    : A complete row of related fields (one entry)\n"
            "Files      : A collection of related records",
        ],
    },

    # ── What is DBMS ──────────────────────────────────────────────
    {
        "patterns": [
            r"\bwhat\s+is\s+(a\s+)?dbms\b",
            r"\bdefinition\s+of\s+dbms\b",
            r"\bdbms\s+definition\b",
            r"\bintroduction\s+to\s+dbms\b",
            r"\bdatabase\s+management\s+system\b",
        ],
        "responses": [
            "DEFINITION OF DBMS\n\n"
            "A Database Management System (DBMS) is software that allows\n"
            "users to create, manage, and interact with a database.\n\n"
            "It acts as an interface between the user and the database.\n\n"
            "Examples of DBMS:\n"
            "  MySQL, Oracle, PostgreSQL, SQLite,\n"
            "  Microsoft SQL Server, MongoDB\n\n"
            "Primary Functions of DBMS:\n"
            "  Data Definition   - define structure (tables, fields)\n"
            "  Data Manipulation - insert, update, delete, retrieve data\n"
            "  Data Security     - control access and permissions\n"
            "  Data Integrity    - enforce constraints and rules\n"
            "  Backup & Recovery - protect against data loss\n"
            "  Concurrency Control- manage simultaneous access",
        ],
    },

    # ── Traditional File Approach vs DBMS ─────────────────────────
    {
        "patterns": [
            r"\btraditional\s+file\s+(approach|system)\b",
            r"\bfile\s+approach\s+vs\s+database\b",
            r"\bdisadvantages\s+of\s+traditional\s+file\b",
            r"\bfile\s+system\s+vs\s+dbms\b",
            r"\bneed\s+of\s+(a\s+)?dbms\b",
        ],
        "responses": [
            "TRADITIONAL FILE APPROACH VS DATABASE APPROACH\n\n"
            "Traditional File Approach:\n"
            "  Data stored in separate flat files (.txt, .csv, etc.)\n"
            "  Each application manages its own files\n\n"
            "Disadvantages of Traditional File System:\n"
            "  Data Redundancy    - same data stored multiple times\n"
            "  Data Inconsistency - copies go out of sync\n"
            "  Data Isolation     - data scattered in different files\n"
            "  Difficulty in Access - need custom programs to query\n"
            "  Integrity Problems  - hard to enforce rules\n"
            "  No Concurrent Access- multiple users cause conflicts\n"
            "  Security Issues    - no fine-grained access control\n\n"
            "Database Approach Advantages:\n"
            "  Minimal redundancy, Data consistency,\n"
            "  Shared data, Easy querying (SQL),\n"
            "  Centralised control, Security, Backup & Recovery",
        ],
    },

    # ── Components and Advantages of DBMS ────────────────────────
    {
        "patterns": [
            r"\bcomponents\s+of\s+(a\s+)?dbms\b",
            r"\badvantages\s+of\s+(a\s+)?dbms\b",
            r"\bdisadvantages\s+of\s+(a\s+)?dbms\b",
            r"\badvantages\s+of\s+database\s+system\b",
        ],
        "responses": [
            "COMPONENTS, ADVANTAGES AND DISADVANTAGES OF DBMS\n\n"
            "Components of a DBMS:\n"
            "  Hardware          - physical storage and servers\n"
            "  Software          - DBMS software and OS\n"
            "  Data              - actual stored data + metadata\n"
            "  Procedures        - rules for designing/using the DB\n"
            "  Database Users    - people who interact with the DB\n\n"
            "Advantages of DBMS:\n"
            "  Reduced data redundancy and inconsistency\n"
            "  Data sharing among multiple users\n"
            "  Data integrity and security enforcement\n"
            "  Backup and recovery support\n"
            "  Concurrent access control\n\n"
            "Disadvantages of DBMS:\n"
            "  High cost (software + hardware)\n"
            "  Complexity in setup and management\n"
            "  Large size requires more storage\n"
            "  Performance overhead vs flat files for simple tasks\n"
            "  System failure can affect all users simultaneously",
        ],
    },

    # ── Database Users ────────────────────────────────────────────
    {
        "patterns": [
            r"\bdatabase\s+user(s)?\b",
            r"\btypes\s+of\s+database\s+user(s)?\b",
            r"\bend\s+user(s)?\b",
            r"\bnaive\s+user(s)?\b",
            r"\bdba\s+responsibilities\b",
            r"\bdatabase\s+administrator\b",
            r"\bapplication\s+programmer(s)?\b",
        ],
        "responses": [
            "DATABASE USERS AND THEIR ROLES\n\n"
            "1. End Users / Naive Users:\n"
            "   Casual users who interact via menu-driven apps.\n"
            "   No knowledge of the underlying DBMS.\n"
            "   Example: bank tellers, ticket booking users\n\n"
            "2. Online Users:\n"
            "   Interact through web/online interfaces.\n"
            "   Submit queries in real-time.\n\n"
            "3. Application Programmers:\n"
            "   Write programs that access the database.\n"
            "   Use SQL embedded in languages like Python, Java.\n\n"
            "4. Database Administrator (DBA):\n"
            "   Central authority responsible for the database.\n\n"
            "Responsibilities of DBA:\n"
            "  Schema definition and modification\n"
            "  Granting access and security policies\n"
            "  Performance monitoring and tuning\n"
            "  Backup and recovery planning\n"
            "  Ensuring data integrity and availability",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  UNIT 2 — DBMS ARCHITECTURE
    # ══════════════════════════════════════════════════════════════

    # ── Schema, Sub-schema, Instance ──────────────────────────────
    {
        "patterns": [
            r"\bschema\s+(and\s+)?instance\b",
            r"\bsub[\s-]?schema\b",
            r"\bwhat\s+is\s+(a\s+)?schema\b",
            r"\bdbms\s+schema\b",
        ],
        "responses": [
            "SCHEMA, SUB-SCHEMA AND INSTANCE\n\n"
            "Schema:\n"
            "  The overall logical description of the entire database.\n"
            "  Defines tables, columns, data types, and relationships.\n"
            "  The schema does NOT change frequently.\n"
            "  Example: Student(id INT, name VARCHAR, marks FLOAT)\n\n"
            "Sub-schema:\n"
            "  A partial view of the schema visible to a specific user.\n"
            "  Also called External Schema or View.\n"
            "  Example: A student sees only name and marks,\n"
            "           not salary or admin data.\n\n"
            "Instance:\n"
            "  The actual data stored in the database at a given moment.\n"
            "  Changes frequently as data is inserted, updated, deleted.\n"
            "  Schema = blueprint, Instance = current state of the house",
        ],
    },

    # ── Data Independence ─────────────────────────────────────────
    {
        "patterns": [
            r"\bdata\s+independence\b",
            r"\bphysical\s+data\s+independence\b",
            r"\blogical\s+data\s+independence\b",
        ],
        "responses": [
            "DATA INDEPENDENCE IN DBMS\n\n"
            "Data Independence means changes to one level of the database\n"
            "do NOT affect other levels.\n\n"
            "1. Physical Data Independence:\n"
            "   Ability to modify the physical storage structure\n"
            "   WITHOUT changing the logical schema.\n"
            "   Example: Moving data from HDD to SSD, changing\n"
            "            file organisation — apps still work unchanged.\n\n"
            "2. Logical Data Independence:\n"
            "   Ability to modify the logical schema WITHOUT\n"
            "   changing the external views or application programs.\n"
            "   Example: Adding a new column to a table — existing\n"
            "            user views and queries still work.\n\n"
            "Physical independence is easier to achieve.\n"
            "Logical independence is harder to achieve.",
        ],
    },

    # ── Three-Tier Architecture ───────────────────────────────────
    {
        "patterns": [
            r"\bthree[\s-]?(tier|level)\s+architecture\b",
            r"\bdbms\s+architecture\b",
            r"\bthree[\s-]?level\s+architecture\b",
            r"\bexternal\s+(level|schema)\b",
            r"\bconceptual\s+(level|schema)\b",
            r"\binternal\s+(level|schema)\b",
        ],
        "responses": [
            "THREE-TIER / THREE-LEVEL ARCHITECTURE OF DBMS\n"
            "(ANSI/SPARC Architecture)\n\n"
            "Level 1 — External Level (View Level):\n"
            "  Closest to the user.\n"
            "  Each user sees only their relevant portion of data.\n"
            "  Multiple external views can exist.\n\n"
            "Level 2 — Conceptual Level (Logical Level):\n"
            "  Describes WHAT data is stored and relationships.\n"
            "  Hides physical storage details.\n"
            "  Managed by the DBA.\n"
            "  Defines tables, constraints, relationships.\n\n"
            "Level 3 — Internal Level (Physical Level):\n"
            "  Describes HOW data is physically stored.\n"
            "  File structures, indexes, storage paths.\n\n"
            "Advantages of Three-Level Architecture:\n"
            "  Data abstraction, Independence between levels,\n"
            "  Security through views, Multiple user perspectives",
        ],
    },

    # ── Data Models ───────────────────────────────────────────────
    {
        "patterns": [
            r"\bdata\s+model(s)?\b",
            r"\btypes\s+of\s+data\s+model(s)?\b",
            r"\brecord\s+based\s+data\s+model\b",
            r"\bobject\s+based\s+data\s+model\b",
            r"\bphysical\s+data\s+model\b",
            r"\brelational\s+data\s+model\b",
        ],
        "responses": [
            "DATA MODELS IN DBMS\n\n"
            "A data model defines how data is structured, stored, and\n"
            "manipulated in a database.\n\n"
            "Types of Data Models:\n\n"
            "1. Record-Based Data Models:\n"
            "   Data stored as records (rows).\n"
            "   Types:\n"
            "     Relational Model  - tables with rows and columns (SQL)\n"
            "     Hierarchical Model- tree structure (parent-child)\n"
            "     Network Model     - graph structure (many-to-many)\n\n"
            "2. Object-Based Data Models:\n"
            "   Data represented as objects (like OOP).\n"
            "   Types: Object-Oriented, Object-Relational\n\n"
            "3. Physical Data Models:\n"
            "   Describes how data is stored physically on disk.\n"
            "   Includes file structures, indexes.\n\n"
            "Relational Data Model (most widely used):\n"
            "  Data in tables (Relations), Rows = Tuples,\n"
            "  Columns = Attributes, SQL used to query",
        ],
    },

    # ── Types of Database Systems ─────────────────────────────────
    {
        "patterns": [
            r"\btypes\s+of\s+database\s+system(s)?\b",
            r"\bsingle[\s-]?user\s+database\b",
            r"\bmultiuser\s+database\b",
            r"\bcentralized\s+database\b",
            r"\bdistributed\s+database\b",
            r"\bclient[\s/]?server\s+database\b",
        ],
        "responses": [
            "TYPES OF DATABASE SYSTEMS\n\n"
            "1. Single-User Database Systems:\n"
            "   Only one user accesses the database at a time.\n"
            "   Example: MS Access on a personal PC\n\n"
            "2. Multiuser Database Systems:\n"
            "   Multiple users access simultaneously.\n"
            "   Example: Banking system, Hospital management\n\n"
            "3. Centralized Database Systems:\n"
            "   All data stored at a single central location.\n"
            "   Users access remotely via a network.\n\n"
            "4. Distributed Database Systems:\n"
            "   Data distributed across multiple locations/sites.\n"
            "   Appears as a single database to the user.\n"
            "   Example: Google's global databases\n\n"
            "5. Client/Server Database Systems:\n"
            "   Server holds the DBMS; clients send requests.\n"
            "   Server processes queries and returns results.\n"
            "   Example: MySQL server + application client",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  UNIT 3 — E-R MODELING
    # ══════════════════════════════════════════════════════════════

    # ── Basic ER Concepts ─────────────────────────────────────────
    {
        "patterns": [
            r"\ber[\s-]?(model|diagram|modeling)\b",
            r"\bentity[\s-]?relationship\s+model\b",
            r"\bwhat\s+is\s+(an?\s+)?entity\b",
            r"\bentity\s+set\b",
            r"\bdomain\s+in\s+er\b",
        ],
        "responses": [
            "E-R MODEL — BASIC CONCEPTS\n\n"
            "Entity:\n"
            "  A real-world object that can be distinctly identified.\n"
            "  Example: Student, Employee, Product\n\n"
            "Attribute:\n"
            "  A property or characteristic of an entity.\n"
            "  Example: Student has Name, Roll_No, Marks\n\n"
            "Entity Set:\n"
            "  A collection of similar entities.\n"
            "  Example: All students form the 'Student' entity set.\n\n"
            "Domain:\n"
            "  The set of permitted values for an attribute.\n"
            "  Example: Domain of 'Marks' = {0 to 100}\n"
            "           Domain of 'Gender' = {'Male', 'Female', 'Other'}\n\n"
            "Relationship:\n"
            "  An association between two or more entity sets.\n"
            "  Example: Student ENROLLS_IN Course",
        ],
    },

    # ── Types of Attributes ───────────────────────────────────────
    {
        "patterns": [
            r"\btypes\s+of\s+attribute(s)?\b",
            r"\bsimple\s+(and\s+)?composite\s+attribute\b",
            r"\bsingle\s+valued\s+(and\s+)?multi[\s-]?valued\s+attribute\b",
            r"\bderived\s+attribute\b",
            r"\bstored\s+attribute\b",
            r"\bcomposite\s+attribute\b",
        ],
        "responses": [
            "TYPES OF ATTRIBUTES IN E-R MODEL\n\n"
            "1. Simple (Atomic) Attribute:\n"
            "   Cannot be divided further.\n"
            "   Example: Roll_No, Age\n\n"
            "2. Composite Attribute:\n"
            "   Can be divided into sub-attributes.\n"
            "   Example: Name -> (First_Name, Last_Name)\n"
            "            Address -> (Street, City, Pincode)\n\n"
            "3. Single-Valued Attribute:\n"
            "   Holds only one value per entity.\n"
            "   Example: Date_of_Birth, Aadhar_No\n\n"
            "4. Multi-Valued Attribute:\n"
            "   Can hold multiple values per entity.\n"
            "   Shown with double ellipse in ER diagram.\n"
            "   Example: Phone_No, Email_Address\n\n"
            "5. Derived Attribute:\n"
            "   Computed from other stored attributes.\n"
            "   Shown with dashed ellipse.\n"
            "   Example: Age derived from Date_of_Birth\n\n"
            "6. Stored Attribute:\n"
            "   Physically stored in the database.\n"
            "   Example: Date_of_Birth (used to derive Age)",
        ],
    },

    # ── Entity Set Types ──────────────────────────────────────────
    {
        "patterns": [
            r"\bstrong\s+entity\s+(set|type)\b",
            r"\bweak\s+entity\s+(set|type)\b",
            r"\btypes\s+of\s+entity\s+set(s)?\b",
        ],
        "responses": [
            "TYPES OF ENTITY SETS\n\n"
            "Strong Entity Set:\n"
            "  Has its own primary key.\n"
            "  Can exist independently.\n"
            "  Represented by a SINGLE rectangle.\n"
            "  Example: Student (Roll_No is its own key)\n\n"
            "Weak Entity Set:\n"
            "  Does NOT have its own primary key.\n"
            "  Depends on a strong entity for identification.\n"
            "  Represented by a DOUBLE rectangle.\n"
            "  Uses a partial key (discriminator) + owner's key.\n"
            "  Example: Dependent (of Employee).\n"
            "           A dependent has no unique ID without Employee_ID.\n\n"
            "Identifying Relationship:\n"
            "  Links a weak entity to its strong (owner) entity.\n"
            "  Represented by a DOUBLE diamond.",
        ],
    },

    # ── Relationships and Cardinality ─────────────────────────────
    {
        "patterns": [
            r"\btypes\s+of\s+relationship(s)?\b",
            r"\bone[\s-]?to[\s-]?one\s+relationship\b",
            r"\bone[\s-]?to[\s-]?many\s+relationship\b",
            r"\bmany[\s-]?to[\s-]?many\s+relationship\b",
            r"\bmapping\s+cardinali(ty|ties)\b",
            r"\bcardinality\s+ratio(s)?\b",
            r"\bparticipation\s+constraint(s)?\b",
        ],
        "responses": [
            "RELATIONSHIPS AND MAPPING CONSTRAINTS IN E-R MODEL\n\n"
            "Types of Relationships:\n"
            "  One-to-One (1:1)  : One entity in A relates to one in B.\n"
            "    Example: Person HAS Passport\n\n"
            "  One-to-Many (1:N) : One entity in A relates to many in B.\n"
            "    Example: Teacher TEACHES many Students\n\n"
            "  Many-to-One (N:1) : Many entities in A relate to one in B.\n"
            "    Example: Many Students BELONG_TO one Department\n\n"
            "  Many-to-Many (M:N): Many in A relate to many in B.\n"
            "    Example: Students ENROLL_IN many Courses\n\n"
            "Mapping Cardinalities (Cardinality Ratios):\n"
            "  Specify how many entities participate in a relationship.\n"
            "  Expressed as 1:1, 1:N, M:N\n\n"
            "Participation Constraints:\n"
            "  Total Participation (mandatory): every entity MUST\n"
            "    participate. Shown with double line.\n"
            "  Partial Participation (optional): some entities may not\n"
            "    participate. Shown with single line.",
        ],
    },

    # ── Keys ──────────────────────────────────────────────────────
    {
        "patterns": [
            r"\btypes\s+of\s+key(s)?\b",
            r"\bsuper\s+key\b",
            r"\bcandidate\s+key\b",
            r"\bprimary\s+key\b",
            r"\balternate\s+key\b",
            r"\bforeign\s+key\b",
            r"\bkey\s+in\s+dbms\b",
        ],
        "responses": [
            "TYPES OF KEYS IN DBMS\n\n"
            "Super Key:\n"
            "  Any set of attributes that uniquely identifies a record.\n"
            "  May contain extra/unnecessary attributes.\n"
            "  Example: {Roll_No}, {Roll_No, Name}, {Roll_No, Name, Age}\n\n"
            "Candidate Key:\n"
            "  A minimal super key — no attribute can be removed.\n"
            "  Example: {Roll_No} or {Email} — each alone is sufficient.\n\n"
            "Primary Key:\n"
            "  The candidate key chosen to uniquely identify records.\n"
            "  Must be unique and NOT NULL.\n"
            "  Example: Roll_No chosen as primary key\n\n"
            "Alternate Key:\n"
            "  Candidate keys NOT chosen as the primary key.\n"
            "  Example: Email (if Roll_No is primary key)\n\n"
            "Foreign Key:\n"
            "  An attribute in one table that refers to the primary key\n"
            "  of another table.\n"
            "  Enforces referential integrity.\n"
            "  Example: Dept_ID in Employee references Department(Dept_ID)",
        ],
    },

    # ── ER Symbols and Conversion ─────────────────────────────────
    {
        "patterns": [
            r"\ber\s+diagram\s+symbol(s)?\b",
            r"\bsymbol(s)?\s+used\s+in\s+er\b",
            r"\bconversion\s+of\s+er\s+(diagram|to\s+relational)\b",
            r"\ber\s+to\s+relational\s+table\b",
            r"\bconvert\s+er\s+to\s+table(s)?\b",
        ],
        "responses": [
            "ER DIAGRAM SYMBOLS AND CONVERSION TO RELATIONAL TABLES\n\n"
            "Symbols used in ER Diagrams:\n"
            "  Rectangle        - Entity Set\n"
            "  Double Rectangle - Weak Entity Set\n"
            "  Ellipse          - Attribute\n"
            "  Double Ellipse   - Multi-valued Attribute\n"
            "  Dashed Ellipse   - Derived Attribute\n"
            "  Diamond          - Relationship Set\n"
            "  Double Diamond   - Identifying Relationship (weak entity)\n"
            "  Line             - Link between entity and relationship\n"
            "  Double Line      - Total Participation\n"
            "  Underline        - Primary Key attribute\n\n"
            "Conversion of ER Diagram to Relational Tables:\n"
            "  Strong Entity -> Table with all attributes\n"
            "  Weak Entity   -> Table with partial key + owner's PK\n"
            "  1:1 Relation  -> Add PK of one entity into the other\n"
            "  1:N Relation  -> Add PK of '1' side into 'N' side table\n"
            "  M:N Relation  -> Create a new junction table with both PKs",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  UNIT 4 — RELATIONAL MODEL AND RELATIONAL ALGEBRA
    # ══════════════════════════════════════════════════════════════

    # ── Relational Model Basics ───────────────────────────────────
    {
        "patterns": [
            r"\brelational\s+model\b",
            r"\brelation\s+in\s+dbms\b",
            r"\btuple(s)?\s+in\s+dbms\b",
            r"\battribute(s)?\s+domain\s+degree\b",
            r"\bdegree\s+and\s+cardinality\b",
            r"\bdata\s+structure\s+of\s+relational\s+database\b",
        ],
        "responses": [
            "RELATIONAL MODEL — BASIC CONCEPTS\n\n"
            "Relation:\n"
            "  A table with rows and columns.\n"
            "  Represents a real-world entity or relationship.\n\n"
            "Tuple:\n"
            "  A single row in a relation (one record).\n\n"
            "Attributes:\n"
            "  Columns of the relation (properties of the entity).\n\n"
            "Domain:\n"
            "  The set of allowed values for an attribute.\n\n"
            "Degree:\n"
            "  The number of attributes (columns) in a relation.\n"
            "  Example: Student(ID, Name, Age, Marks) -> Degree = 4\n\n"
            "Cardinality:\n"
            "  The number of tuples (rows) in a relation.\n\n"
            "Example Relation — Student:\n"
            "  ID  | Name  | Age | Marks\n"
            "  101 | Alice | 20  | 92.5\n"
            "  102 | Bob   | 21  | 85.0\n"
            "  Degree = 4,  Cardinality = 2",
        ],
    },

    # ── Integrity Constraints ─────────────────────────────────────
    {
        "patterns": [
            r"\bintegrity\s+constraint(s)?\b",
            r"\bdomain\s+constraint(s)?\b",
            r"\bkey\s+constraint(s)?\b",
            r"\breferential\s+integrity\b",
        ],
        "responses": [
            "INTEGRITY CONSTRAINTS IN RELATIONAL MODEL\n\n"
            "1. Domain Constraints:\n"
            "   Each attribute value must be from its defined domain.\n"
            "   Example: Age must be an integer between 0 and 150.\n\n"
            "2. Key Constraints:\n"
            "   Primary key must be unique and NOT NULL.\n"
            "   No two tuples can have the same primary key value.\n\n"
            "3. Entity Integrity Constraint:\n"
            "   No primary key attribute can have a NULL value.\n\n"
            "4. Referential Integrity Constraint:\n"
            "   A foreign key value must either match a primary key\n"
            "   in the referenced table, or be NULL.\n"
            "   Example: Dept_ID in Employee must exist in Department.\n\n"
            "Advantages of Relational Model:\n"
            "  Simplicity, Data independence, Easy querying via SQL,\n"
            "  Reduced redundancy, Flexible structure\n\n"
            "Disadvantages:\n"
            "  Not suitable for complex data (images, videos),\n"
            "  Performance issues with very large datasets",
        ],
    },

    # ── Relational Algebra ────────────────────────────────────────
    {
        "patterns": [
            r"\brelational\s+algebra\b",
            r"\boperations\s+in\s+relational\s+algebra\b",
            r"\bselection\s+operation\s+in\s+dbms\b",
            r"\bprojection\s+operation\s+in\s+dbms\b",
            r"\bjoin\s+operation\s+in\s+dbms\b",
            r"\bnatural\s+join\b",
            r"\bouter\s+join\b",
            r"\binner\s+join\b",
            r"\bcartesian\s+product\s+in\s+dbms\b",
            r"\bset\s+operations\s+in\s+dbms\b",
        ],
        "responses": [
            "RELATIONAL ALGEBRA OPERATIONS\n\n"
            "Relational Algebra is a procedural query language that\n"
            "operates on relations and returns a new relation.\n\n"
            "1. Selection (σ):\n"
            "   Filters rows based on a condition.\n"
            "   σ(condition)(Relation)\n"
            "   Example: σ(Marks > 80)(Student)  -> rows where marks > 80\n\n"
            "2. Projection (π):\n"
            "   Selects specific columns (removes duplicates).\n"
            "   π(col1, col2)(Relation)\n"
            "   Example: π(Name, Marks)(Student)  -> only Name and Marks\n\n"
            "3. Division (÷):\n"
            "   R ÷ S  -> tuples in R that match ALL tuples in S\n\n"
            "4. Rename (ρ):\n"
            "   Renames a relation or its attributes.\n\n"
            "5. Union (∪): Combines all tuples of two relations.\n"
            "6. Intersection (∩): Common tuples of two relations.\n"
            "7. Set Difference (-): Tuples in R but not in S.\n\n"
            "8. Cartesian Product (×):\n"
            "   Combines every tuple of R with every tuple of S.\n\n"
            "9. Natural Join (⋈):\n"
            "   Joins on common attributes automatically.\n\n"
            "10. Inner Join: Returns only matching tuples from both.\n"
            "11. Outer Join:\n"
            "    Left Outer Join  - all from left + matched from right\n"
            "    Right Outer Join - all from right + matched from left\n"
            "    Full Outer Join  - all from both, NULLs where no match\n\n"
            "12. Assignment Operation (←):\n"
            "    Assigns the result of an expression to a variable.",
        ],
    },

    # ── Aggregate Functions ───────────────────────────────────────
    {
        "patterns": [
            r"\baggregate\s+function(s)?\b",
            r"\baverage\s+maximum\s+minimum\b",
            r"\bsum\s+count\s+in\s+dbms\b",
            r"\baggregate\s+operation(s)?\b",
        ],
        "responses": [
            "AGGREGATE FUNCTIONS IN RELATIONAL ALGEBRA / SQL\n\n"
            "Aggregate functions perform calculations on a set of values\n"
            "and return a single result.\n\n"
            "Common Aggregate Functions:\n"
            "  COUNT(attr)  - counts number of tuples/non-null values\n"
            "  SUM(attr)    - sum of all values in a column\n"
            "  AVG(attr)    - average of all values\n"
            "  MAX(attr)    - maximum value\n"
            "  MIN(attr)    - minimum value\n\n"
            "SQL Examples:\n"
            "  SELECT COUNT(*) FROM Student;\n"
            "  SELECT AVG(Marks) FROM Student;\n"
            "  SELECT MAX(Salary) FROM Employee;\n"
            "  SELECT MIN(Age) FROM Employee;\n"
            "  SELECT SUM(Marks) FROM Student WHERE Dept = 'CS';\n\n"
            "With GROUP BY:\n"
            "  SELECT Dept, AVG(Marks)\n"
            "  FROM Student\n"
            "  GROUP BY Dept;",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  UNIT 5 — FUNCTIONAL DEPENDENCY AND NORMALIZATION
    # ══════════════════════════════════════════════════════════════

    # ── Functional Dependency ─────────────────────────────────────
    {
        "patterns": [
            r"\bfunctional\s+dependency\b",
            r"\barmstrong(\'?s)?\s+axiom(s)?\b",
            r"\btypes\s+of\s+functional\s+dependency\b",
            r"\bpartial\s+dependency\b",
            r"\bfull\s+functional\s+dependency\b",
            r"\btransitive\s+(and\s+)?non[\s-]?transitive\s+dependency\b",
        ],
        "responses": [
            "FUNCTIONAL DEPENDENCY\n\n"
            "If A -> B, then knowing A determines the value of B.\n"
            "A is the determinant; B is the dependent.\n\n"
            "Types of Functional Dependency:\n\n"
            "1. Full Functional Dependency:\n"
            "   B is fully dependent on the ENTIRE primary key A.\n"
            "   Removing any part of A breaks the dependency.\n"
            "   Example: {StudentID, CourseID} -> Marks\n\n"
            "2. Partial Dependency:\n"
            "   B depends on only PART of a composite primary key.\n"
            "   Example: {StudentID, CourseID} -> StudentName\n"
            "   (StudentName depends only on StudentID, not CourseID)\n\n"
            "3. Transitive Dependency:\n"
            "   A -> B and B -> C, therefore A -> C (transitively).\n"
            "   Example: StudentID -> DeptID, DeptID -> DeptName\n"
            "   So: StudentID -> DeptName (transitive)\n\n"
            "Armstrong's Axioms (inference rules):\n"
            "  Reflexivity : If B ⊆ A, then A -> B\n"
            "  Augmentation: If A -> B, then AC -> BC\n"
            "  Transitivity: If A -> B and B -> C, then A -> C\n"
            "  Union       : If A -> B and A -> C, then A -> BC\n"
            "  Decomposition: If A -> BC, then A -> B and A -> C",
        ],
    },

    # ── Closure and Canonical Cover ───────────────────────────────
    {
        "patterns": [
            r"\bclosure\s+of\s+(functional\s+dependency|attribute)\b",
            r"\bclosure\s+of\s+a\s+set\b",
            r"\bcanonical\s+cover\b",
            r"\bcanonical\s+cover\s+algorithm\b",
        ],
        "responses": [
            "CLOSURE AND CANONICAL COVER\n\n"
            "Closure of a Set of Functional Dependencies (F+):\n"
            "  The set of ALL FDs that can be derived from F using\n"
            "  Armstrong's Axioms.\n\n"
            "Closure of an Attribute (X+):\n"
            "  The set of all attributes that can be determined by X.\n"
            "  Used to check if X is a candidate key.\n\n"
            "Algorithm to find X+ (closure of attribute X):\n"
            "  1. Start with result = X\n"
            "  2. For each FD A -> B in F:\n"
            "       if A ⊆ result, add B to result\n"
            "  3. Repeat until no more attributes can be added\n\n"
            "Canonical Cover (Fc):\n"
            "  A simplified, minimal set of FDs equivalent to F.\n"
            "  No FD in Fc is redundant.\n"
            "  No extraneous attributes on left or right side.\n\n"
            "Algorithm to find Canonical Cover:\n"
            "  1. Use Union rule to simplify right-hand sides\n"
            "  2. Remove extraneous attributes from left side\n"
            "  3. Remove redundant FDs\n"
            "  4. Repeat until no changes",
        ],
    },

    # ── Normalization ─────────────────────────────────────────────
    {
        "patterns": [
            r"\bnormalization\b",
            r"\bnormal\s+form(s)?\b",
            r"\bconcepts\s+of\s+normalization\b",
            r"\bbenefits\s+of\s+normalization\b",
            r"\banomalies\s+in\s+database\b",
            r"\binsertion\s+deletion\s+update\s+anomaly\b",
        ],
        "responses": [
            "NORMALIZATION IN DBMS\n\n"
            "Normalization is the process of organising a database to\n"
            "reduce data redundancy and improve data integrity.\n\n"
            "Anomalies in Relational Databases (problems without normalization):\n"
            "  Insertion Anomaly: Cannot insert data without unrelated data\n"
            "  Deletion Anomaly : Deleting a record unintentionally loses other info\n"
            "  Update Anomaly   : Updating one record requires updating many copies\n\n"
            "Benefits of Normalization:\n"
            "  Eliminates data redundancy\n"
            "  Prevents anomalies\n"
            "  Improves data consistency\n"
            "  Easier to maintain and update\n\n"
            "Types of Normal Forms:\n"
            "  1NF  - First Normal Form\n"
            "  2NF  - Second Normal Form\n"
            "  3NF  - Third Normal Form\n"
            "  BCNF - Boyce-Codd Normal Form\n\n"
            "Each higher form builds on the previous one.\n"
            "BCNF is stricter than 3NF.",
        ],
    },

    # ── 1NF ───────────────────────────────────────────────────────
    {
        "patterns": [
            r"\bfirst\s+normal\s+form\b",
            r"\b1\s*nf\b",
        ],
        "responses": [
            "FIRST NORMAL FORM (1NF)\n\n"
            "A relation is in 1NF if:\n"
            "  All attributes contain ATOMIC (indivisible) values.\n"
            "  No repeating groups or multi-valued attributes.\n"
            "  Each column contains values of a single type.\n"
            "  Each row is unique (has a primary key).\n\n"
            "Violation Example (NOT in 1NF):\n"
            "  Student(ID, Name, Subjects)\n"
            "  101, Alice, {Maths, Science, English}   <- multi-valued\n\n"
            "1NF Fix:\n"
            "  Student(ID, Name, Subject)\n"
            "  101, Alice, Maths\n"
            "  101, Alice, Science\n"
            "  101, Alice, English",
        ],
    },

    # ── 2NF ───────────────────────────────────────────────────────
    {
        "patterns": [
            r"\bsecond\s+normal\s+form\b",
            r"\b2\s*nf\b",
        ],
        "responses": [
            "SECOND NORMAL FORM (2NF)\n\n"
            "A relation is in 2NF if:\n"
            "  It is already in 1NF, AND\n"
            "  Every non-key attribute is FULLY functionally dependent\n"
            "  on the ENTIRE primary key (no partial dependency).\n\n"
            "Applies only when the primary key is COMPOSITE.\n\n"
            "Violation Example (NOT in 2NF):\n"
            "  Enrollment(StudentID, CourseID, StudentName, Marks)\n"
            "  PK = {StudentID, CourseID}\n"
            "  StudentName depends only on StudentID  <- partial dependency\n\n"
            "2NF Fix — decompose into:\n"
            "  Student(StudentID, StudentName)          <- separate table\n"
            "  Enrollment(StudentID, CourseID, Marks)   <- full dependency",
        ],
    },

    # ── 3NF ───────────────────────────────────────────────────────
    {
        "patterns": [
            r"\bthird\s+normal\s+form\b",
            r"\b3\s*nf\b",
        ],
        "responses": [
            "THIRD NORMAL FORM (3NF)\n\n"
            "A relation is in 3NF if:\n"
            "  It is already in 2NF, AND\n"
            "  There is NO transitive dependency\n"
            "  (no non-key attribute depends on another non-key attribute).\n\n"
            "Violation Example (NOT in 3NF):\n"
            "  Student(StudentID, DeptID, DeptName)\n"
            "  StudentID -> DeptID  (OK)\n"
            "  DeptID    -> DeptName  <- transitive dependency!\n\n"
            "3NF Fix — decompose into:\n"
            "  Student(StudentID, DeptID)         <- remove transitive\n"
            "  Department(DeptID, DeptName)        <- separate table\n\n"
            "Rule: For every FD A -> B in the relation,\n"
            "  either A is a super key, OR\n"
            "  B is a prime attribute (part of some candidate key).",
        ],
    },

    # ── BCNF ──────────────────────────────────────────────────────
    {
        "patterns": [
            r"\bboyce[\s-]?codd\s+normal\s+form\b",
            r"\bbcnf\b",
        ],
        "responses": [
            "BOYCE-CODD NORMAL FORM (BCNF)\n\n"
            "A relation is in BCNF if:\n"
            "  It is already in 3NF, AND\n"
            "  For every functional dependency A -> B,\n"
            "  A must be a SUPER KEY.\n\n"
            "BCNF is stricter than 3NF.\n"
            "A relation can be in 3NF but NOT in BCNF.\n\n"
            "Violation Example:\n"
            "  Course(Student, Subject, Teacher)\n"
            "  FD1: {Student, Subject} -> Teacher\n"
            "  FD2: Teacher -> Subject\n"
            "  'Teacher' is not a super key, so NOT in BCNF.\n\n"
            "BCNF Fix — decompose into:\n"
            "  TeacherSubject(Teacher, Subject)\n"
            "  StudentTeacher(Student, Teacher)\n\n"
            "BCNF may not always preserve all functional dependencies,\n"
            "unlike 3NF which always can.",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  UNIT 6 — TRANSACTION AND CONCURRENCY CONTROL
    # ══════════════════════════════════════════════════════════════

    # ── Transaction Basics ────────────────────────────────────────
    {
        "patterns": [
            r"\bwhat\s+is\s+(a\s+)?transaction\b",
            r"\bdefinition\s+of\s+transaction\b",
            r"\btransaction\s+in\s+dbms\b",
            r"\btransaction\s+state(s)?\b",
        ],
        "responses": [
            "TRANSACTIONS IN DBMS\n\n"
            "A transaction is a logical unit of work that accesses and\n"
            "possibly modifies the contents of a database.\n"
            "It must be executed entirely or not at all.\n\n"
            "Example: Bank Transfer\n"
            "  Step 1: Debit Rs.500 from Account A\n"
            "  Step 2: Credit Rs.500 to Account B\n"
            "  Both steps must succeed together, or both must fail.\n\n"
            "Transaction States:\n"
            "  Active        - transaction is being executed\n"
            "  Partially Committed - last operation executed, not yet saved\n"
            "  Committed     - transaction completed, changes saved\n"
            "  Failed        - normal execution cannot proceed\n"
            "  Aborted       - transaction rolled back, DB restored\n"
            "  Terminated    - transaction has ended (committed or aborted)",
        ],
    },

    # ── ACID Properties ───────────────────────────────────────────
    {
        "patterns": [
            r"\bacid\s+properties\b",
            r"\bacid\s+property\b",
            r"\batomicity\b",
            r"\bconsistency\s+in\s+dbms\b",
            r"\bisolation\s+in\s+dbms\b",
            r"\bdurability\s+in\s+dbms\b",
        ],
        "responses": [
            "ACID PROPERTIES OF TRANSACTIONS\n\n"
            "ACID ensures reliable processing of database transactions.\n\n"
            "A — Atomicity:\n"
            "  A transaction is all-or-nothing.\n"
            "  Either ALL operations execute, or NONE do.\n"
            "  If it fails midway, it is rolled back completely.\n\n"
            "C — Consistency:\n"
            "  A transaction brings the database from one consistent\n"
            "  state to another.\n"
            "  All integrity constraints must hold before and after.\n\n"
            "I — Isolation:\n"
            "  Concurrent transactions execute as if they are alone.\n"
            "  Intermediate state of a transaction is NOT visible\n"
            "  to other transactions.\n\n"
            "D — Durability:\n"
            "  Once a transaction is committed, its changes are permanent.\n"
            "  Even system failure cannot undo a committed transaction.",
        ],
    },

    # ── Concurrency Control ───────────────────────────────────────
    {
        "patterns": [
            r"\bconcurrency\s+control\b",
            r"\bneed\s+of\s+concurrency\b",
            r"\blost\s+update\s+problem\b",
            r"\buncommitted\s+dependency\s+problem\b",
            r"\binconsistent\s+analysis\s+problem\b",
            r"\bdirty\s+read\b",
        ],
        "responses": [
            "CONCURRENCY CONTROL IN DBMS\n\n"
            "Concurrency Control manages simultaneous access to the\n"
            "database to ensure correctness and consistency.\n\n"
            "Need of Concurrency Control:\n"
            "  When multiple transactions execute simultaneously,\n"
            "  problems can arise:\n\n"
            "1. Lost Update Problem:\n"
            "   Two transactions read the same value and update it.\n"
            "   One update overwrites the other, causing data loss.\n"
            "   T1 reads X=100, T2 reads X=100,\n"
            "   T1 writes X=150, T2 writes X=90 (T1's update is lost)\n\n"
            "2. Uncommitted Dependency Problem (Dirty Read):\n"
            "   T2 reads data written by T1 before T1 commits.\n"
            "   If T1 is rolled back, T2 has read invalid (dirty) data.\n\n"
            "3. Inconsistent Analysis Problem (Unrepeatable Read):\n"
            "   T1 reads the same data twice; T2 modifies it in between.\n"
            "   T1 gets different values for the same data in one transaction.",
        ],
    },

    # ── Serializability ───────────────────────────────────────────
    {
        "patterns": [
            r"\bserializability\b",
            r"\bview\s+serializability\b",
            r"\bconflict\s+serializability\b",
            r"\bschedule\s+in\s+dbms\b",
        ],
        "responses": [
            "SERIALIZABILITY IN DBMS\n\n"
            "Serializability ensures that a concurrent schedule produces\n"
            "the same result as some serial (sequential) schedule.\n\n"
            "Schedule:\n"
            "  A sequence of operations from multiple transactions.\n"
            "  Serial Schedule: transactions execute one after another.\n"
            "  Concurrent Schedule: operations interleave.\n\n"
            "Conflict Serializability:\n"
            "  Two operations conflict if they:\n"
            "    - Belong to different transactions\n"
            "    - Access the same data item\n"
            "    - At least one is a write\n"
            "  A schedule is conflict serializable if it can be converted\n"
            "  to a serial schedule by swapping non-conflicting operations.\n"
            "  Checked using Precedence Graph (no cycles = serializable).\n\n"
            "View Serializability:\n"
            "  A schedule is view serializable if it is view equivalent\n"
            "  to some serial schedule.\n"
            "  It is broader than conflict serializability.\n"
            "  Every conflict serializable schedule is view serializable,\n"
            "  but not vice versa.",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  UNIT 7 — SQL QUERIES
    # ══════════════════════════════════════════════════════════════

    # ── SQL Overview ──────────────────────────────────────────────
    {
        "patterns": [
            r"\bwhat\s+is\s+sql\b",
            r"\bsql\s+overview\b",
            r"\bintroduction\s+to\s+sql\b",
            r"\bsql\s+in\s+dbms\b",
            r"\bsql\s+commands\b",
            r"\btypes\s+of\s+sql\s+commands\b",
        ],
        "responses": [
            "SQL — STRUCTURED QUERY LANGUAGE\n\n"
            "SQL is a standard language for creating, managing, and\n"
            "querying relational databases.\n\n"
            "Categories of SQL Commands:\n\n"
            "DDL (Data Definition Language):\n"
            "  CREATE, ALTER, DROP, TRUNCATE\n"
            "  Defines/modifies database structure.\n\n"
            "DML (Data Manipulation Language):\n"
            "  INSERT, UPDATE, DELETE, SELECT\n"
            "  Manages data within tables.\n\n"
            "DCL (Data Control Language):\n"
            "  GRANT, REVOKE\n"
            "  Controls access and permissions.\n\n"
            "TCL (Transaction Control Language):\n"
            "  COMMIT, ROLLBACK, SAVEPOINT\n"
            "  Manages transactions.\n\n"
            "DQL (Data Query Language):\n"
            "  SELECT — retrieves data from the database.",
        ],
    },

    # ── DDL Commands ──────────────────────────────────────────────
    {
        "patterns": [
            r"\bddl\s+command(s)?\b",
            r"\bcreate\s+table\s+sql\b",
            r"\balter\s+table\s+sql\b",
            r"\bdrop\s+table\s+sql\b",
            r"\bdata\s+definition\s+language\b",
        ],
        "responses": [
            "DDL — DATA DEFINITION LANGUAGE\n\n"
            "CREATE TABLE:\n"
            "  CREATE TABLE Student (\n"
            "      ID     INT PRIMARY KEY,\n"
            "      Name   VARCHAR(50) NOT NULL,\n"
            "      Age    INT,\n"
            "      Marks  FLOAT DEFAULT 0.0\n"
            "  );\n\n"
            "ALTER TABLE:\n"
            "  -- Add a column\n"
            "  ALTER TABLE Student ADD Email VARCHAR(100);\n\n"
            "  -- Modify a column\n"
            "  ALTER TABLE Student MODIFY Age SMALLINT;\n\n"
            "  -- Drop a column\n"
            "  ALTER TABLE Student DROP COLUMN Email;\n\n"
            "DROP TABLE:\n"
            "  DROP TABLE Student;   -- deletes table and all its data\n\n"
            "TRUNCATE TABLE:\n"
            "  TRUNCATE TABLE Student;  -- deletes all rows, keeps structure",
        ],
    },

    # ── DML Commands ──────────────────────────────────────────────
    {
        "patterns": [
            r"\bdml\s+command(s)?\b",
            r"\binsert\s+into\s+sql\b",
            r"\bupdate\s+sql\b",
            r"\bdelete\s+sql\b",
            r"\bdata\s+manipulation\s+language\b",
        ],
        "responses": [
            "DML — DATA MANIPULATION LANGUAGE\n\n"
            "INSERT:\n"
            "  INSERT INTO Student (ID, Name, Age, Marks)\n"
            "  VALUES (101, 'Alice', 20, 92.5);\n\n"
            "  -- Insert multiple rows\n"
            "  INSERT INTO Student VALUES\n"
            "      (102, 'Bob', 21, 85.0),\n"
            "      (103, 'Carol', 19, 90.0);\n\n"
            "UPDATE:\n"
            "  UPDATE Student\n"
            "  SET Marks = 95.0\n"
            "  WHERE ID = 101;\n\n"
            "  -- Update multiple columns\n"
            "  UPDATE Student\n"
            "  SET Age = 22, Marks = 88.0\n"
            "  WHERE Name = 'Bob';\n\n"
            "DELETE:\n"
            "  DELETE FROM Student WHERE ID = 103;\n\n"
            "  -- Delete all rows\n"
            "  DELETE FROM Student;",
        ],
    },

    # ── SELECT Queries ────────────────────────────────────────────
    {
        "patterns": [
            r"\bselect\s+query\b",
            r"\bsql\s+select\b",
            r"\bwhere\s+clause\b",
            r"\bgroup\s+by\s+clause\b",
            r"\bhaving\s+clause\b",
            r"\border\s+by\s+clause\b",
            r"\bsql\s+clauses\b",
        ],
        "responses": [
            "SELECT QUERIES IN SQL\n\n"
            "Basic SELECT:\n"
            "  SELECT * FROM Student;\n"
            "  SELECT Name, Marks FROM Student;\n\n"
            "WHERE clause — filter rows:\n"
            "  SELECT * FROM Student WHERE Marks > 80;\n"
            "  SELECT * FROM Student WHERE Age BETWEEN 18 AND 22;\n"
            "  SELECT * FROM Student WHERE Name LIKE 'A%';\n\n"
            "ORDER BY — sort results:\n"
            "  SELECT * FROM Student ORDER BY Marks DESC;\n"
            "  SELECT * FROM Student ORDER BY Name ASC;\n\n"
            "GROUP BY — group rows:\n"
            "  SELECT Dept, COUNT(*) FROM Student GROUP BY Dept;\n\n"
            "HAVING — filter groups (used with GROUP BY):\n"
            "  SELECT Dept, AVG(Marks)\n"
            "  FROM Student\n"
            "  GROUP BY Dept\n"
            "  HAVING AVG(Marks) > 75;\n\n"
            "DISTINCT — remove duplicates:\n"
            "  SELECT DISTINCT Dept FROM Student;",
        ],
    },

    # ── SQL Joins ─────────────────────────────────────────────────
    {
        "patterns": [
            r"\bsql\s+join(s)?\b",
            r"\bjoin\s+in\s+sql\b",
            r"\binner\s+join\s+sql\b",
            r"\bleft\s+(outer\s+)?join\s+sql\b",
            r"\bright\s+(outer\s+)?join\s+sql\b",
            r"\bfull\s+(outer\s+)?join\s+sql\b",
        ],
        "responses": [
            "SQL JOINS\n\n"
            "Joins combine rows from two or more tables.\n\n"
            "INNER JOIN (most common):\n"
            "  Returns rows with matching values in both tables.\n"
            "  SELECT S.Name, E.CourseID\n"
            "  FROM Student S\n"
            "  INNER JOIN Enrollment E ON S.ID = E.StudentID;\n\n"
            "LEFT OUTER JOIN:\n"
            "  Returns all rows from LEFT table + matched from right.\n"
            "  Unmatched right rows are NULL.\n"
            "  SELECT S.Name, E.CourseID\n"
            "  FROM Student S LEFT JOIN Enrollment E ON S.ID = E.StudentID;\n\n"
            "RIGHT OUTER JOIN:\n"
            "  Returns all rows from RIGHT table + matched from left.\n\n"
            "FULL OUTER JOIN:\n"
            "  Returns all rows from BOTH tables.\n"
            "  NULLs where no match exists.\n\n"
            "NATURAL JOIN:\n"
            "  Automatically joins on columns with same name and type.\n"
            "  SELECT * FROM Student NATURAL JOIN Enrollment;",
        ],
    },

    # ── SQL Constraints ───────────────────────────────────────────
    {
        "patterns": [
            r"\bsql\s+constraint(s)?\b",
            r"\bnot\s+null\s+constraint\b",
            r"\bunique\s+constraint\b",
            r"\bcheck\s+constraint\b",
            r"\bprimary\s+key\s+constraint\b",
            r"\bforeign\s+key\s+constraint\b",
        ],
        "responses": [
            "SQL CONSTRAINTS\n\n"
            "Constraints enforce rules on data in a table.\n\n"
            "NOT NULL:\n"
            "  Name VARCHAR(50) NOT NULL   -- cannot be empty\n\n"
            "UNIQUE:\n"
            "  Email VARCHAR(100) UNIQUE   -- no duplicates allowed\n\n"
            "PRIMARY KEY:\n"
            "  ID INT PRIMARY KEY          -- unique + not null\n\n"
            "FOREIGN KEY:\n"
            "  DeptID INT,\n"
            "  FOREIGN KEY (DeptID) REFERENCES Department(DeptID)\n\n"
            "CHECK:\n"
            "  Age INT CHECK (Age >= 18)   -- custom condition\n\n"
            "DEFAULT:\n"
            "  Marks FLOAT DEFAULT 0.0     -- default value if not given\n\n"
            "Full Example:\n"
            "  CREATE TABLE Student (\n"
            "      ID     INT PRIMARY KEY,\n"
            "      Name   VARCHAR(50) NOT NULL,\n"
            "      Age    INT CHECK(Age >= 0),\n"
            "      Email  VARCHAR(100) UNIQUE,\n"
            "      DeptID INT DEFAULT 1,\n"
            "      FOREIGN KEY (DeptID) REFERENCES Dept(DeptID)\n"
            "  );",
        ],
    },

    # ── General DBMS catch-all ─────────────────────────────────────
    {
        "patterns": [
            r"\bdbms\s+syllabus\b",
            r"\bdbms\s+topics\b",
            r"\bdbms\b",
        ],
        "responses": [
            "DBMS TOPICS I KNOW\n"
            "  Unit 1 - Introduction: Data, Information, Metadata,\n"
            "           Data Dictionary, DBMS Definition, Functions,\n"
            "           Traditional File vs DBMS, Components,\n"
            "           Advantages, Disadvantages, Database Users, DBA\n"
            "  Unit 2 - Architecture: Schema, Sub-schema, Instance,\n"
            "           Physical & Logical Data Independence,\n"
            "           Three-Level Architecture, Data Models,\n"
            "           Types of Database Systems\n"
            "  Unit 3 - E-R Modeling: Entity, Attributes, Entity Sets,\n"
            "           Domain, Types of Attributes, Strong & Weak Entity,\n"
            "           Relationships, Cardinality, Keys,\n"
            "           ER Symbols, ER to Relational Conversion\n"
            "  Unit 4 - Relational Model: Relation, Tuple, Attribute,\n"
            "           Degree, Cardinality, Integrity Constraints,\n"
            "           Relational Algebra, Joins, Aggregate Functions\n"
            "  Unit 5 - Functional Dependency & Normalization:\n"
            "           Armstrong's Axioms, Types of FD, Closure,\n"
            "           Canonical Cover, Anomalies, 1NF, 2NF, 3NF, BCNF\n"
            "  Unit 6 - Transaction & Concurrency Control:\n"
            "           ACID Properties, Transaction States,\n"
            "           Lost Update, Dirty Read, Inconsistent Analysis,\n"
            "           View & Conflict Serializability\n"
            "  Unit 7 - SQL: DDL, DML, DCL, TCL, SELECT, WHERE,\n"
            "           GROUP BY, HAVING, ORDER BY, Joins, Constraints\n"
            "Ask me about any topic!",
        ],
    },
    # ══════════════════════════════════════════════════════════════
    #  UNIT 1 — INTRODUCTION TO OPERATING SYSTEMS
    # ══════════════════════════════════════════════════════════════

    # ── What is an Operating System ───────────────────────────────
    {
        "patterns": [
            r"\bwhat\s+is\s+(an?\s+)?operating\s+system\b",
            r"\bintroduction\s+to\s+operating\s+system\b",
            r"\bdefine\s+operating\s+system\b",
            r"\babout\s+operating\s+system\b",
            r"\bos\s+as\s+system\s+software\b",
        ],
        "responses": [
            "INTRODUCTION TO OPERATING SYSTEMS\n"
            "An Operating System (OS) is system software that manages\n"
            "computer hardware and software resources, and provides\n"
            "common services for computer programs.\n\n"
            "Application vs System Software:\n"
            "  Application Software: Word, Chrome, games (end-user tasks)\n"
            "  System Software     : OS, compilers, device drivers\n\n"
            "Operating System as System Software:\n"
            "  Acts as an interface between user and hardware.\n"
            "  Manages all system resources (CPU, memory, I/O devices).\n\n"
            "Operating Structure:\n"
            "  User -> Applications -> OS -> Hardware\n\n"
            "Major Functions of an OS:\n"
            "  Process Management      Memory Management\n"
            "  Process Synchronization CPU Scheduling\n"
            "  File Management         I/O Management\n"
            "  Security                Virtualization\n"
            "  Cloud Computing         Shell & System Calls",
        ],
    },

    # ── Types of Operating Systems ────────────────────────────────
    {
        "patterns": [
            r"\btypes\s+of\s+operating\s+system(s)?\b",
            r"\bbatch\s+operating\s+system\b",
            r"\bmultiprogramming\s+operating\s+system\b",
            r"\bmulti\s*tasking\s+operating\s+system\b",
            r"\bdistributed\s+operating\s+system\b",
            r"\breal\s+time\s+operating\s+system\b",
            r"\bmulti\s*user\s+operating\s+system\b",
        ],
        "responses": [
            "TYPES OF OPERATING SYSTEMS\n\n"
            "1. Batch Operating System:\n"
            "   Jobs grouped into batches and processed without user\n"
            "   interaction. No direct communication between user and job.\n"
            "   Example: payroll systems, bank statements.\n\n"
            "2. Multiprogramming Operating System:\n"
            "   Multiple programs loaded in memory at the same time.\n"
            "   CPU switches between programs to maximise utilisation.\n\n"
            "3. Multi-Tasking Operating System:\n"
            "   Extension of multiprogramming. Users can run multiple\n"
            "   tasks simultaneously (time-sharing). Example: Unix.\n\n"
            "4. Distributed Operating System:\n"
            "   Multiple computers connected via a network act as one.\n"
            "   Resources shared across systems. Example: LOCUS.\n\n"
            "5. Real-Time Operating System (RTOS):\n"
            "   Processes data as it comes in, within strict time limits.\n"
            "   Hard RTOS: strict deadlines (missile systems).\n"
            "   Soft RTOS: flexible deadlines (multimedia).\n\n"
            "6. Multi-User Operating System:\n"
            "   Multiple users can access the system simultaneously.\n"
            "   Example: Linux, Windows Server.",
        ],
    },

    # ── OS Structure and Shell ────────────────────────────────────
    {
        "patterns": [
            r"\boperating\s+system\s+structure\b",
            r"\bthe\s+shell\s+os\b",
            r"\bsystem\s+call\b",
            r"\bsystem\s+boot\b",
            r"\bhistory\s+of\s+operating\s+system\b",
            r"\bopen\s+source\s+operating\s+system\b",
            r"\bvirtualization\s+os\b",
            r"\bcloud\s+computing\s+os\b",
        ],
        "responses": [
            "OS STRUCTURE, SHELL, SYSTEM CALLS AND BOOT\n\n"
            "The Shell:\n"
            "  Interface between user and OS kernel.\n"
            "  Accepts and interprets user commands.\n"
            "  Types: Command-line shell (bash, sh), GUI shell.\n\n"
            "System Call:\n"
            "  Mechanism for user programs to request OS services.\n"
            "  Examples: open(), read(), write(), fork(), exit()\n"
            "  Categories: Process control, File management,\n"
            "               Device management, Communication.\n\n"
            "System Boot:\n"
            "  Process of loading the OS into memory at startup.\n"
            "  Bootstrap loader (BIOS/UEFI) -> loads OS kernel.\n\n"
            "Virtualization:\n"
            "  Running multiple OS instances on a single machine\n"
            "  using a hypervisor (VMware, VirtualBox).\n\n"
            "Cloud Computing:\n"
            "  Delivery of computing services over the internet.\n"
            "  IaaS, PaaS, SaaS models.\n\n"
            "Open Source OS: Linux, FreeBSD, Android.",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  UNIT 2 — PROCESS AND THREADS
    # ══════════════════════════════════════════════════════════════

    # ── Process and Process States ────────────────────────────────
    {
        "patterns": [
            r"\bwhat\s+is\s+a?\s*process\b",
            r"\bprocess\s+in\s+os\b",
            r"\bprocess\s+state(s)?\b",
            r"\bprocess\s+and\s+thread(s)?\b",
        ],
        "responses": [
            "PROCESS IN OPERATING SYSTEMS\n"
            "A process is a program in execution. It is an active entity\n"
            "that includes the program code, data, and resources.\n\n"
            "Process States:\n"
            "  New       - process is being created\n"
            "  Running   - instructions are being executed by CPU\n"
            "  Waiting   - process waiting for an event (I/O completion)\n"
            "  Ready     - process ready, waiting to be assigned to CPU\n"
            "  Terminated- process has finished execution\n\n"
            "State Transitions:\n"
            "  New -> Ready -> Running -> Terminated\n"
            "  Running -> Waiting (I/O request)\n"
            "  Waiting -> Ready  (I/O complete)\n"
            "  Running -> Ready  (preempted / time slice expired)\n\n"
            "Degree of Multiprogramming:\n"
            "  Number of processes in memory at the same time.\n"
            "  Higher degree = better CPU utilisation.",
        ],
    },

    # ── Process Control Block ─────────────────────────────────────
    {
        "patterns": [
            r"\bprocess\s+control\s+block\b",
            r"\bpcb\b",
            r"\binformation\s+stored\s+in\s+pcb\b",
        ],
        "responses": [
            "PROCESS CONTROL BLOCK (PCB)\n"
            "The PCB is a data structure maintained by the OS for every\n"
            "process. It stores all information about the process.\n\n"
            "Information stored in PCB:\n"
            "  Process ID (PID)         - unique identifier\n"
            "  Process State            - new/ready/running/waiting/terminated\n"
            "  Program Counter          - address of next instruction\n"
            "  CPU Registers            - register contents (saved on context switch)\n"
            "  CPU Scheduling Info      - priority, queue pointers\n"
            "  Memory Management Info   - base/limit registers, page tables\n"
            "  Accounting Info          - CPU time used, start time\n"
            "  I/O Status Info          - list of open files, I/O devices\n\n"
            "Role of PCB:\n"
            "  When CPU switches from one process to another\n"
            "  (context switch), the current state is saved in the PCB\n"
            "  so execution can be resumed correctly later.",
        ],
    },

    # ── Scheduling Queues and Schedulers ──────────────────────────
    {
        "patterns": [
            r"\bscheduling\s+queue(s)?\b",
            r"\bjob\s+queue\b",
            r"\bready\s+queue\b",
            r"\bdevice\s+queue\b",
            r"\blong\s+term\s+scheduler\b",
            r"\bmedium\s+term\s+scheduler\b",
            r"\bshort\s+term\s+scheduler\b",
            r"\bswapping\s+in\s+os\b",
        ],
        "responses": [
            "SCHEDULING QUEUES AND SCHEDULERS IN OS\n\n"
            "Scheduling Queues:\n"
            "  Job Queue    - all processes in the system\n"
            "  Ready Queue  - processes in memory, ready to execute\n"
            "  Device Queue - processes waiting for a specific I/O device\n\n"
            "Types of Schedulers:\n\n"
            "1. Long-Term Scheduler (Job Scheduler):\n"
            "   Selects which processes from job queue enter ready queue.\n"
            "   Controls degree of multiprogramming.\n"
            "   Runs infrequently (slower).\n\n"
            "2. Short-Term Scheduler (CPU Scheduler):\n"
            "   Selects which ready process gets CPU next.\n"
            "   Runs very frequently (every ~100ms).\n"
            "   Must be very fast.\n\n"
            "3. Medium-Term Scheduler:\n"
            "   Temporarily removes processes from memory (swapping).\n"
            "   Reduces degree of multiprogramming if needed.\n\n"
            "Swapping:\n"
            "  Moving a process from memory to disk (swap out)\n"
            "  and back again (swap in) to free memory.",
        ],
    },

    # ── Context Switching ─────────────────────────────────────────
    {
        "patterns": [
            r"\bcontext\s+switch(ing)?\b",
            r"\bi/o[- ]bound\s+(and\s+)?cpu[- ]bound\b",
            r"\bcpu[- ]bound\s+process\b",
            r"\bi/o[- ]bound\s+process\b",
        ],
        "responses": [
            "CONTEXT SWITCHING AND PROCESS TYPES\n\n"
            "Context Switching:\n"
            "  The process of saving the state of a currently running\n"
            "  process and loading the state of another process.\n\n"
            "Steps:\n"
            "  1. Save state of Process A in its PCB\n"
            "  2. Load state of Process B from its PCB\n"
            "  3. Resume execution of Process B\n\n"
            "  Context switch is pure overhead — no useful work done.\n"
            "  Faster hardware = less overhead.\n\n"
            "I/O-Bound Processes:\n"
            "  Spend more time doing I/O than computation.\n"
            "  Many short CPU bursts.\n"
            "  Example: file reading, user interaction.\n\n"
            "CPU-Bound Processes:\n"
            "  Spend more time doing computations.\n"
            "  Few very long CPU bursts.\n"
            "  Example: video rendering, scientific calculations.",
        ],
    },

    # ── Inter-Process Communication ───────────────────────────────
    {
        "patterns": [
            r"\binter[- ]process\s+communication\b",
            r"\bipc\b",
            r"\bshared\s+memory\s+system(s)?\b",
            r"\bmessage\s+passing\s+system(s)?\b",
            r"\bsocket\s+in\s+os\b",
            r"\bremote\s+procedure\s+call\b",
            r"\brpc\b",
        ],
        "responses": [
            "INTER-PROCESS COMMUNICATION (IPC)\n"
            "IPC allows processes to communicate and synchronise their\n"
            "actions with each other.\n\n"
            "1. Shared Memory Systems:\n"
            "   A region of memory shared between communicating processes.\n"
            "   Processes read/write to this shared region.\n"
            "   Fast — no kernel intervention after setup.\n"
            "   Example: Producer-Consumer problem.\n\n"
            "2. Message Passing Systems:\n"
            "   Processes communicate by sending/receiving messages.\n"
            "   send(message) and receive(message) primitives.\n"
            "   Works well for distributed systems.\n"
            "   Slower than shared memory (kernel involved).\n\n"
            "3. Socket:\n"
            "   Endpoint for communication between processes over a network.\n"
            "   Identified by IP address + port number.\n"
            "   Used in client-server architecture.\n\n"
            "4. Remote Procedure Call (RPC):\n"
            "   Allows a program to execute a procedure on another machine.\n"
            "   Abstracts the network communication.\n"
            "   Stubs handle marshalling and unmarshalling of data.",
        ],
    },

    # ── Threads ───────────────────────────────────────────────────
    {
        "patterns": [
            r"\bthread(s)?\s+in\s+os\b",
            r"\bwhat\s+is\s+a?\s*thread\b",
            r"\buser\s+thread(s)?\b",
            r"\bkernel\s+thread(s)?\b",
            r"\bmulti\s*threading\s+model(s)?\b",
            r"\bmany[- ]to[- ]one\s+model\b",
            r"\bone[- ]to[- ]one\s+model\b",
            r"\bmany[- ]to[- ]many\s+model\b",
        ],
        "responses": [
            "THREADS IN OPERATING SYSTEMS\n"
            "A thread is the smallest unit of execution within a process.\n"
            "A process can have multiple threads (multi-threading).\n\n"
            "User Threads:\n"
            "  Managed by user-level thread library, not the kernel.\n"
            "  Fast to create and manage, but kernel sees one thread.\n"
            "  Example: POSIX Pthreads, Java threads.\n\n"
            "Kernel Threads:\n"
            "  Managed directly by the operating system kernel.\n"
            "  Slower to create but true parallelism possible.\n"
            "  Example: Windows threads, Linux threads.\n\n"
            "Multi-threading Models:\n\n"
            "1. Many-to-One Model:\n"
            "   Many user threads -> one kernel thread.\n"
            "   One blocking call blocks all threads.\n\n"
            "2. One-to-One Model:\n"
            "   Each user thread -> one kernel thread.\n"
            "   True parallelism. Windows, Linux use this.\n\n"
            "3. Many-to-Many Model:\n"
            "   Many user threads -> many kernel threads.\n"
            "   Best of both. OS can schedule accordingly.",
        ],
    },

    # ── CPU Scheduling ────────────────────────────────────────────
    {
        "patterns": [
            r"\bcpu\s+scheduling\b",
            r"\bscheduling\s+criteria\b",
            r"\bscheduling\s+algorithm(s)?\b",
            r"\bpreemptive\s+(and\s+)?non[- ]preemptive\b",
            r"\bnon[- ]preemptive\s+scheduling\b",
        ],
        "responses": [
            "CPU SCHEDULING\n"
            "CPU Scheduling decides which process gets the CPU and for\n"
            "how long, maximising CPU utilisation.\n\n"
            "Scheduling Criteria:\n"
            "  CPU Utilisation  - keep CPU as busy as possible (maximise)\n"
            "  Throughput       - processes completed per unit time (max)\n"
            "  Turnaround Time  - total time from submission to completion (min)\n"
            "  Waiting Time     - time spent in ready queue (minimise)\n"
            "  Response Time    - time from request to first response (min)\n\n"
            "Preemptive vs Non-Preemptive:\n"
            "  Preemptive    : CPU can be taken away from a running process.\n"
            "                  Example: Round Robin, Priority (preemptive).\n"
            "  Non-Preemptive: Process runs until it finishes or does I/O.\n"
            "                  Example: FCFS, SJF (non-preemptive).\n\n"
            "Preventing No Preemption:\n"
            "  Allow preemption — OS can forcefully reclaim CPU.",
        ],
    },

    # ── Scheduling Algorithms ─────────────────────────────────────
    {
        "patterns": [
            r"\bfirst[- ]come\s+first[- ]served\b",
            r"\bfcfs\s+scheduling\b",
            r"\bshortest[- ]job[- ]first\b",
            r"\bsjf\s+scheduling\b",
            r"\bpriority\s+scheduling\b",
            r"\bround[- ]robin\s+scheduling\b",
            r"\bmultilevel\s+queue\s+scheduling\b",
            r"\bmultilevel\s+feedback\s+queue\b",
        ],
        "responses": [
            "CPU SCHEDULING ALGORITHMS\n\n"
            "1. First-Come First-Served (FCFS):\n"
            "   Process that arrives first is served first.\n"
            "   Non-preemptive. Simple but convoy effect problem.\n\n"
            "2. Shortest-Job-First (SJF):\n"
            "   Process with shortest next CPU burst is served first.\n"
            "   Optimal average waiting time, but needs burst time upfront.\n"
            "   Can be preemptive (SRTF - Shortest Remaining Time First).\n\n"
            "3. Priority Scheduling:\n"
            "   Process with highest priority gets CPU.\n"
            "   Can be preemptive or non-preemptive.\n"
            "   Problem: Starvation -> Solution: Aging (increase priority\n"
            "   over time).\n\n"
            "4. Round-Robin (RR):\n"
            "   Each process gets a fixed time quantum (e.g. 10ms).\n"
            "   Preemptive. Fair for time-sharing systems.\n"
            "   Performance depends on time quantum size.\n\n"
            "5. Multilevel Queue Scheduling:\n"
            "   Ready queue split into multiple queues (e.g. foreground,\n"
            "   background). Each queue has its own algorithm.\n\n"
            "6. Multilevel Feedback Queue:\n"
            "   Processes can move between queues based on behaviour.\n"
            "   Most flexible and complex scheduling algorithm.",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  UNIT 3 — PROCESS SYNCHRONIZATION
    # ══════════════════════════════════════════════════════════════

    # ── Race Condition and Critical Section ───────────────────────
    {
        "patterns": [
            r"\brace\s+condition\b",
            r"\bcritical\s+section\s+problem\b",
            r"\bcritical\s+section\b",
            r"\bprocess\s+synchronization\b",
        ],
        "responses": [
            "PROCESS SYNCHRONIZATION — RACE CONDITION AND CRITICAL SECTION\n\n"
            "Race Condition:\n"
            "  When multiple processes access shared data concurrently and\n"
            "  the outcome depends on the order of access.\n"
            "  Leads to inconsistent/incorrect results.\n\n"
            "Critical Section Problem:\n"
            "  A segment of code where a process accesses shared resources.\n"
            "  Only ONE process should execute in its critical section at a time.\n\n"
            "Requirements for a solution:\n"
            "  1. Mutual Exclusion - only one process in CS at a time\n"
            "  2. Progress          - if no process in CS, others can enter\n"
            "  3. Bounded Waiting   - no process waits indefinitely\n\n"
            "Structure of a process:\n"
            "  do {\n"
            "    entry section\n"
            "      critical section\n"
            "    exit section\n"
            "      remainder section\n"
            "  } while(true);",
        ],
    },

    # ── Peterson's and Bakery Algorithm ───────────────────────────
    {
        "patterns": [
            r"\bpeterson('?s)?\s+algorithm\b",
            r"\bbakery\s+algorithm\b",
            r"\bsoftware\s+solution\s+critical\s+section\b",
        ],
        "responses": [
            "PETERSON'S ALGORITHM AND BAKERY ALGORITHM\n\n"
            "Peterson's Algorithm (for 2 processes):\n"
            "  Uses two shared variables: flag[] and turn.\n"
            "  flag[i] = true means process i wants to enter CS.\n"
            "  turn = j means it is process j's turn.\n\n"
            "  Process i:\n"
            "    flag[i] = true;\n"
            "    turn = j;\n"
            "    while (flag[j] && turn == j);  // busy wait\n"
            "    // critical section\n"
            "    flag[i] = false;\n\n"
            "  Satisfies all three requirements but uses busy waiting.\n\n"
            "Bakery Algorithm (for n processes):\n"
            "  Generalisation of Peterson's for n processes.\n"
            "  Each process gets a 'ticket number' (like a bakery).\n"
            "  Process with lowest ticket number enters CS first.\n"
            "  If two processes have same number, lower PID goes first.\n\n"
            "  Satisfies mutual exclusion, progress, and bounded waiting.\n"
            "  Works for any number of processes.",
        ],
    },

    # ── Synchronization Hardware ──────────────────────────────────
    {
        "patterns": [
            r"\bsynchronization\s+hardware\b",
            r"\blocking\s+in\s+os\b",
            r"\bmutex\s+lock\b",
            r"\bmutex\b",
        ],
        "responses": [
            "SYNCHRONIZATION HARDWARE AND MUTEX LOCK\n\n"
            "Hardware Solutions (Locking):\n"
            "  Disable interrupts while in critical section.\n"
            "  Prevents context switches but impractical on multi-CPU systems.\n\n"
            "TestAndSet() instruction:\n"
            "  Atomic hardware instruction.\n"
            "  Tests a lock variable and sets it in one uninterruptible step.\n"
            "  while (TestAndSet(&lock));  // acquire\n"
            "  // critical section\n"
            "  lock = false;               // release\n\n"
            "Mutex Lock (Mutual Exclusion Lock):\n"
            "  High-level software tool for process synchronisation.\n"
            "  Two operations: acquire() and release().\n"
            "  acquire():\n"
            "    while (!available);  // busy wait (spinlock)\n"
            "    available = false;\n"
            "  release():\n"
            "    available = true;\n\n"
            "  Disadvantage: Busy waiting wastes CPU cycles (spinlock).\n"
            "  Better: Block the process instead of busy waiting.",
        ],
    },

    # ── Semaphore ─────────────────────────────────────────────────
    {
        "patterns": [
            r"\bsemaphore\b",
            r"\bcounting\s+semaphore\b",
            r"\bbinary\s+semaphore\b",
            r"\bsemaphore\s+implementation\b",
        ],
        "responses": [
            "SEMAPHORE\n"
            "A semaphore is a synchronisation tool that uses an integer\n"
            "variable accessed only through two atomic operations:\n"
            "  wait(S)  [also called P or down]: \n"
            "    while (S <= 0);  // busy wait\n"
            "    S--;\n"
            "  signal(S) [also called V or up]:\n"
            "    S++;\n\n"
            "Types of Semaphore:\n\n"
            "1. Counting Semaphore:\n"
            "   Integer value can range over an unrestricted domain.\n"
            "   Used to control access to a resource with multiple instances.\n"
            "   Example: managing a pool of 5 printers.\n\n"
            "2. Binary Semaphore (Mutex):\n"
            "   Value can only be 0 or 1.\n"
            "   Used for mutual exclusion (same as mutex lock).\n\n"
            "Semaphore Implementation (with blocking):\n"
            "  Instead of busy waiting, block the process:\n"
            "  wait(S):\n"
            "    S.value--;\n"
            "    if (S.value < 0) { add to waiting list; block(); }\n"
            "  signal(S):\n"
            "    S.value++;\n"
            "    if (S.value <= 0) { remove from list; wakeup(P); }",
        ],
    },

    # ── Classic Synchronization Problems ──────────────────────────
    {
        "patterns": [
            r"\bbounded\s+buffer\s+problem\b",
            r"\breader(s)?[- ]writer(s)?\s+problem\b",
            r"\bdining[- ]philosopher(s)?\s+problem\b",
            r"\bclassic\s+synchronization\s+problem(s)?\b",
        ],
        "responses": [
            "CLASSIC SYNCHRONIZATION PROBLEMS\n\n"
            "1. Bounded Buffer Problem (Producer-Consumer):\n"
            "   Producer creates items, consumer consumes them.\n"
            "   Shared buffer of fixed size N.\n"
            "   Semaphores: mutex=1, empty=N, full=0\n"
            "   Producer: wait(empty) -> wait(mutex) -> add item\n"
            "             -> signal(mutex) -> signal(full)\n"
            "   Consumer: wait(full) -> wait(mutex) -> remove item\n"
            "             -> signal(mutex) -> signal(empty)\n\n"
            "2. Readers-Writers Problem:\n"
            "   Multiple readers can read simultaneously.\n"
            "   Only one writer can write at a time (exclusive access).\n"
            "   Problem: Writers may starve if readers keep arriving.\n\n"
            "3. Dining Philosophers Problem:\n"
            "   5 philosophers sit at a round table with 5 chopsticks.\n"
            "   Each needs 2 chopsticks to eat.\n"
            "   Problem: Deadlock if all pick up left chopstick simultaneously.\n"
            "   Solutions: Pick both or none, asymmetric solution,\n"
            "              allow at most 4 philosophers to sit.\n\n"
            "4. Monitor:\n"
            "   High-level abstraction for synchronisation.\n"
            "   Only one process active inside a monitor at a time.\n"
            "   Uses condition variables: wait() and signal().",
        ],
    },

    # ── Synchronization in OS ─────────────────────────────────────
    {
        "patterns": [
            r"\bsynchronization\s+in\s+windows\b",
            r"\bsynchronization\s+in\s+linux\b",
            r"\bmonitor\s+in\s+os\b",
        ],
        "responses": [
            "SYNCHRONIZATION IN WINDOWS AND LINUX\n\n"
            "Synchronization in Windows:\n"
            "  Dispatcher Objects: mutexes, semaphores, events, timers.\n"
            "  Signalled state    - object available.\n"
            "  Non-signalled state- object not available, thread blocks.\n"
            "  Critical Section Objects: user-mode mutex, faster than kernel.\n\n"
            "Synchronization in Linux:\n"
            "  Kernel version < 2.6: non-preemptive kernel (simple).\n"
            "  Kernel version >= 2.6: fully preemptive kernel.\n"
            "  Synchronization tools in Linux:\n"
            "    Atomic integers  : atomic_t; atomic_set(), atomic_get()\n"
            "    Mutex locks      : mutex_lock(), mutex_unlock()\n"
            "    Semaphores       : sem_wait(), sem_post()\n"
            "    Spinlocks        : spin_lock(), spin_unlock()\n"
            "    Reader-writer locks: read_lock(), write_lock()\n\n"
            "Monitor:\n"
            "  High-level language construct.\n"
            "  Encapsulates shared data and procedures.\n"
            "  Condition variables: x.wait() and x.signal()\n"
            "  Ensures mutual exclusion automatically.",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  UNIT 4 — DEADLOCK
    # ══════════════════════════════════════════════════════════════

    # ── What is Deadlock ──────────────────────────────────────────
    {
        "patterns": [
            r"\bwhat\s+is\s+(a\s+)?deadlock\b",
            r"\bdeadlock\s+in\s+os\b",
            r"\bdeadlock\s+definition\b",
            r"\bphysical\s+(and\s+)?logical\s+resource(s)?\b",
            r"\brequest\s+use\s+(and\s+)?release\b",
        ],
        "responses": [
            "DEADLOCK IN OPERATING SYSTEMS\n"
            "A deadlock is a situation where a set of processes are blocked\n"
            "because each process is holding a resource and waiting to\n"
            "acquire a resource held by another process.\n\n"
            "Operations a process performs on a resource:\n"
            "  Request  - process requests the resource\n"
            "  Use      - process operates on the resource\n"
            "  Release  - process releases the resource\n\n"
            "Physical vs Logical Resources:\n"
            "  Physical  : printers, tape drives, memory space\n"
            "  Logical   : files, semaphores, mutex locks\n\n"
            "Necessary Conditions for Deadlock (all four must hold):\n"
            "  1. Mutual Exclusion - at least one resource is non-sharable\n"
            "  2. Hold and Wait    - process holds resources and waits for more\n"
            "  3. No Preemption    - resources cannot be forcefully taken away\n"
            "  4. Circular Wait    - circular chain of processes waiting",
        ],
    },

    # ── Resource Allocation Graph ─────────────────────────────────
    {
        "patterns": [
            r"\bresource\s+allocation\s+graph\b",
            r"\brag\s+deadlock\b",
        ],
        "responses": [
            "RESOURCE ALLOCATION GRAPH (RAG)\n"
            "A directed graph used to describe deadlocks.\n\n"
            "Components:\n"
            "  Vertices: Processes (circles P1, P2...) and\n"
            "            Resources (rectangles R1, R2...)\n"
            "  Edges:\n"
            "    Request Edge : Pi -> Rj  (process Pi requests resource Rj)\n"
            "    Assignment Edge: Rj -> Pi (resource Rj assigned to Pi)\n\n"
            "Detecting Deadlock from RAG:\n"
            "  No cycle in graph  -> NO deadlock\n"
            "  Cycle exists:\n"
            "    One instance per resource -> DEADLOCK\n"
            "    Multiple instances        -> MAY or MAY NOT be deadlock\n\n"
            "Example:\n"
            "  P1 -> R1 -> P2 -> R2 -> P1  (cycle = deadlock)\n\n"
            "RAG is used as the basis for deadlock detection and\n"
            "avoidance algorithms.",
        ],
    },

    # ── Deadlock Prevention ───────────────────────────────────────
    {
        "patterns": [
            r"\bdeadlock\s+prevention\b",
            r"\bpreventing\s+mutual\s+exclusion\b",
            r"\bpreventing\s+hold\s+(and\s+)?\s*wait\b",
            r"\bpreventing\s+no\s+preemption\b",
            r"\bpreventing\s+circular\s+wait\b",
        ],
        "responses": [
            "DEADLOCK PREVENTION\n"
            "Prevent deadlock by ensuring at least one of the four\n"
            "necessary conditions cannot hold.\n\n"
            "1. Prevent Mutual Exclusion:\n"
            "   Make resources sharable where possible.\n"
            "   Not always feasible (e.g. printers are non-sharable).\n\n"
            "2. Prevent Hold and Wait:\n"
            "   Method 1: Process must request ALL resources at start.\n"
            "   Method 2: Process can request only when holding nothing.\n"
            "   Problem: Low resource utilisation, possible starvation.\n\n"
            "3. Prevent No Preemption:\n"
            "   If a process holding resources requests a resource that\n"
            "   cannot be immediately allocated, all its resources are\n"
            "   preempted (released) and added back to the available pool.\n\n"
            "4. Prevent Circular Wait:\n"
            "   Impose a total ordering on all resource types.\n"
            "   Processes must request resources in increasing order.\n"
            "   Example: R1 before R2 before R3 always.\n"
            "   No circular chain can form.",
        ],
    },

    # ── Deadlock Avoidance ────────────────────────────────────────
    {
        "patterns": [
            r"\bdeadlock\s+avoidance\b",
            r"\bsafe\s+state\b",
            r"\bsafe\s+sequence\b",
            r"\bbanker('?s)?\s+algorithm\b",
        ],
        "responses": [
            "DEADLOCK AVOIDANCE\n"
            "The OS dynamically checks resource-allocation state to ensure\n"
            "no circular-wait condition ever exists.\n\n"
            "Safe State:\n"
            "  A state is safe if the system can allocate resources to each\n"
            "  process in some order and avoid deadlock.\n"
            "  Safe state -> NO deadlock, but deadlock state is unsafe.\n\n"
            "Safe Sequence:\n"
            "  An ordering of all processes such that each process can\n"
            "  finish using currently available + resources held by\n"
            "  earlier processes in the sequence.\n\n"
            "Resource Allocation Graph Based Algorithm:\n"
            "  Uses claim edges (dashed) in addition to request/assignment.\n"
            "  Only grant a request if doing so does not create a cycle.\n\n"
            "Banker's Algorithm (for multiple resource instances):\n"
            "  Data structures: Available, Max, Allocation, Need.\n"
            "  Need[i][j] = Max[i][j] - Allocation[i][j]\n"
            "  Safety Algorithm: find a safe sequence.\n"
            "  Resource-Request Algorithm: check if granting a request\n"
            "  leaves the system in a safe state; if yes, grant it.",
        ],
    },

    # ── Deadlock Detection and Recovery ───────────────────────────
    {
        "patterns": [
            r"\bdeadlock\s+detection\b",
            r"\bwait[- ]for\s+graph\b",
            r"\bdeadlock\s+recovery\b",
            r"\bprocess\s+termination\s+deadlock\b",
            r"\bresource\s+preemption\s+deadlock\b",
        ],
        "responses": [
            "DEADLOCK DETECTION AND RECOVERY\n\n"
            "Deadlock Detection — Single Instance Resources:\n"
            "  Use a Wait-For Graph.\n"
            "  Derived from RAG by removing resource nodes.\n"
            "  Pi -> Pj means Pi is waiting for a resource held by Pj.\n"
            "  Deadlock exists if and only if there is a CYCLE in the\n"
            "  wait-for graph.\n\n"
            "Deadlock Detection — Multiple Instance Resources:\n"
            "  Algorithm similar to Banker's safety algorithm.\n"
            "  Uses Available, Allocation, and Request matrices.\n"
            "  If all processes can complete, no deadlock; else deadlock.\n\n"
            "Deadlock Recovery:\n\n"
            "1. Process Termination:\n"
            "   Option A: Abort ALL deadlocked processes (costly).\n"
            "   Option B: Abort ONE process at a time until cycle broken.\n"
            "   Choose victim based on: priority, runtime, resources held.\n\n"
            "2. Resource Preemption:\n"
            "   Select a victim process, preempt its resources.\n"
            "   Rollback: return victim to safe state (checkpoint).\n"
            "   Avoid starvation: ensure same process not always victim.",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  UNIT 5 — MEMORY MANAGEMENT
    # ══════════════════════════════════════════════════════════════

    # ── Memory Hierarchy and Basics ───────────────────────────────
    {
        "patterns": [
            r"\bmemory\s+hierarchy\b",
            r"\bmemory\s+management\s+in\s+os\b",
            r"\bbase\s+register\b",
            r"\blimit\s+register\b",
            r"\baddress\s+binding\b",
            r"\blogical\s+(and\s+)?physical\s+address\b",
            r"\brelocation\s+register\b",
            r"\bmemory\s+management\s+unit\b",
            r"\bmmu\b",
        ],
        "responses": [
            "MEMORY MANAGEMENT — BASICS\n\n"
            "Memory Hierarchy (fastest to slowest):\n"
            "  Registers -> Cache -> Main Memory (RAM) -> Secondary Storage\n\n"
            "Base and Limit Registers:\n"
            "  Base  register: starting physical address of a process.\n"
            "  Limit register: size of the process's memory range.\n"
            "  Hardware checks: base <= address < base + limit.\n\n"
            "Address Binding:\n"
            "  Compile time : absolute addresses in code.\n"
            "  Load time    : relocatable addresses bound when loaded.\n"
            "  Execution time: addresses bound at runtime (needs MMU).\n\n"
            "Logical vs Physical Address Space:\n"
            "  Logical (Virtual) address: generated by CPU.\n"
            "  Physical address          : actual address in memory.\n"
            "  Logical address space may differ from physical.\n\n"
            "Memory Management Unit (MMU):\n"
            "  Hardware device that maps logical to physical addresses.\n\n"
            "Relocation Register:\n"
            "  Physical address = logical address + relocation register value.",
        ],
    },

    # ── Swapping and Contiguous Allocation ────────────────────────
    {
        "patterns": [
            r"\bswapping\s+memory\b",
            r"\bcontiguous\s+memory\s+allocation\b",
            r"\bmemory\s+protection\b",
            r"\bfixed\s+partition\s+scheme\b",
            r"\bvariable\s+partition\s+scheme\b",
            r"\bfirst[- ]fit\b",
            r"\bbest[- ]fit\b",
            r"\bworst[- ]fit\b",
        ],
        "responses": [
            "SWAPPING AND CONTIGUOUS MEMORY ALLOCATION\n\n"
            "Swapping:\n"
            "  Temporarily move a process from memory to disk to free RAM.\n"
            "  Swap out -> move to backing store; Swap in -> bring back.\n\n"
            "Contiguous Memory Allocation:\n"
            "  Each process occupies a single contiguous memory block.\n\n"
            "Memory Protection:\n"
            "  Using base and limit registers; hardware checks every access.\n\n"
            "Fixed Partition Scheme:\n"
            "  Memory divided into fixed-size partitions.\n"
            "  Each partition holds exactly one process.\n"
            "  Simple but causes internal fragmentation.\n\n"
            "Variable Partition Scheme:\n"
            "  Partitions created dynamically based on process size.\n"
            "  Causes external fragmentation.\n\n"
            "Allocation Strategies (Holes in memory):\n"
            "  First-Fit  : allocate first hole that is big enough. Fastest.\n"
            "  Best-Fit   : allocate smallest hole that fits. Less waste.\n"
            "  Worst-Fit  : allocate largest hole. Leaves big leftover holes.\n\n"
            "First-fit and best-fit are generally better than worst-fit.",
        ],
    },

    # ── Fragmentation, Paging and Segmentation ────────────────────
    {
        "patterns": [
            r"\binternal\s+fragmentation\b",
            r"\bexternal\s+fragmentation\b",
            r"\bsimple\s+paging\b",
            r"\bsimple\s+segmentation\b",
            r"\bnon[- ]contiguous\s+memory\s+allocation\b",
            r"\btlb\b",
            r"\btranslation\s+lookaside\s+buffer\b",
        ],
        "responses": [
            "FRAGMENTATION, PAGING AND SEGMENTATION\n\n"
            "Fragmentation:\n"
            "  Internal Fragmentation: wasted space INSIDE an allocated block.\n"
            "                          (block bigger than needed)\n"
            "  External Fragmentation: total free space is enough but NOT\n"
            "                          contiguous. Solution: Compaction.\n\n"
            "Simple Paging (Non-contiguous allocation):\n"
            "  Physical memory divided into fixed-size frames.\n"
            "  Logical memory divided into same-size pages.\n"
            "  Page table maps pages to frames.\n"
            "  Eliminates external fragmentation.\n"
            "  May have internal fragmentation (last page).\n\n"
            "Simple Segmentation:\n"
            "  Program divided into logical segments (code, stack, data).\n"
            "  Each segment can be different size.\n"
            "  Segment table: base address + limit for each segment.\n\n"
            "Translation Lookaside Buffer (TLB):\n"
            "  High-speed cache for page table entries.\n"
            "  TLB hit  -> direct frame access (fast).\n"
            "  TLB miss -> access page table in memory (slow).\n"
            "  Effective Access Time (EAT) depends on TLB hit ratio.",
        ],
    },

    # ── Virtual Memory and Demand Paging ──────────────────────────
    {
        "patterns": [
            r"\bvirtual\s+memory\b",
            r"\bdemand\s+paging\b",
            r"\bpage\s+fault\b",
            r"\blocality\s+of\s+reference\b",
            r"\bperformance\s+of\s+demand\s+paging\b",
        ],
        "responses": [
            "VIRTUAL MEMORY AND DEMAND PAGING\n\n"
            "Virtual Memory:\n"
            "  Technique that allows execution of processes that are not\n"
            "  completely in memory.\n"
            "  Logical address space can be larger than physical memory.\n"
            "  Allows more processes to run concurrently.\n\n"
            "Demand Paging:\n"
            "  Pages brought into memory only when needed (on demand).\n"
            "  Uses valid-invalid bit in page table.\n"
            "  Valid (v): page in memory.\n"
            "  Invalid (i): page not in memory (on disk).\n\n"
            "Page Fault:\n"
            "  Occurs when a referenced page is not in memory.\n"
            "  Steps: trap to OS -> find page on disk -> find free frame\n"
            "         -> load page -> update page table -> restart instruction.\n\n"
            "Locality of Reference:\n"
            "  Programs tend to access the same set of pages repeatedly\n"
            "  (temporal locality) or nearby pages (spatial locality).\n\n"
            "Effective Access Time (EAT):\n"
            "  EAT = (1-p) * memory_time + p * page_fault_time\n"
            "  p = page fault rate. Keep p very low for good performance.",
        ],
    },

    # ── Page Replacement Algorithms ───────────────────────────────
    {
        "patterns": [
            r"\bpage\s+replacement\s+algorithm(s)?\b",
            r"\bfifo\s+page\s+replacement\b",
            r"\boptimal\s+page\s+replacement\b",
            r"\blru\s+page\s+replacement\b",
            r"\bleast\s+recently\s+used\b",
        ],
        "responses": [
            "PAGE REPLACEMENT ALGORITHMS\n"
            "When a page fault occurs and no free frame is available,\n"
            "a victim page must be replaced.\n\n"
            "1. FIFO (First-In First-Out):\n"
            "   Replace the page that has been in memory the longest.\n"
            "   Simple but may replace frequently used pages.\n"
            "   Belady's Anomaly: more frames -> more page faults (FIFO only).\n\n"
            "2. Optimal (OPT):\n"
            "   Replace the page that will not be used for the longest time.\n"
            "   Gives lowest page fault rate but requires future knowledge.\n"
            "   Used as benchmark, not implementable in practice.\n\n"
            "3. LRU (Least Recently Used):\n"
            "   Replace the page that has not been used for the longest time.\n"
            "   Good approximation of Optimal.\n"
            "   Implementation: counters or stack.\n"
            "   No Belady's Anomaly.\n\n"
            "Allocation of Frames:\n"
            "  Equal allocation      : divide frames equally among processes.\n"
            "  Proportional allocation: allocate based on process size.\n\n"
            "Global vs Local Replacement:\n"
            "  Global: can take frames from other processes.\n"
            "  Local : can only replace own frames.\n\n"
            "Thrashing:\n"
            "  Process spends more time paging than executing.\n"
            "  Occurs when too few frames are allocated.\n"
            "  Solution: Working-Set Model, reduce multiprogramming degree.",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  PRACTICALS — LINUX COMMANDS
    # ══════════════════════════════════════════════════════════════

    # ── Basic Linux Commands ──────────────────────────────────────
    {
        "patterns": [
            r"\bbasic\s+linux\s+command(s)?\b",
            r"\blinux\s+command(s)?\b",
            r"\bpwd\s+command\b",
            r"\bls\s+command\b",
            r"\bmkdir\s+command\b",
            r"\bcd\s+command\b",
            r"\bcp\s+command\b",
            r"\bmv\s+command\b",
        ],
        "responses": [
            "BASIC LINUX COMMANDS\n\n"
            "pwd     - print current working directory\n"
            "ls      - list files and directories\n"
            "  ls -l   long listing   ls -a  show hidden files\n"
            "cd      - change directory\n"
            "  cd ..   go up   cd ~  go home   cd /path  absolute\n"
            "mkdir   - create a new directory\n"
            "  mkdir dirname   mkdir -p a/b/c  (create parents)\n"
            "rmdir   - remove an empty directory\n"
            "rm      - remove files or directories\n"
            "  rm file.txt   rm -r dir  (recursive)   rm -f (force)\n"
            "touch   - create an empty file / update timestamp\n"
            "  touch newfile.txt\n"
            "man     - display manual page for a command\n"
            "  man ls\n"
            "cp      - copy files or directories\n"
            "  cp src dest   cp -r srcdir destdir\n"
            "mv      - move or rename files\n"
            "  mv old.txt new.txt   mv file /path/\n"
            "locate  - find files by name in database\n"
            "head    - display first N lines of a file (default 10)\n"
            "  head -5 file.txt\n"
            "tail    - display last N lines of a file (default 10)\n"
            "  tail -5 file.txt",
        ],
    },

    # ── Advanced Linux Commands ───────────────────────────────────
    {
        "patterns": [
            r"\badvanced\s+linux\s+command(s)?\b",
            r"\bchmod\s+command\b",
            r"\bgrep\s+command\b",
            r"\bsed\s+command\b",
            r"\btop\s+command\b",
            r"\bps\s+command\b",
            r"\bkill\s+command\b",
            r"\bgzip\s+command\b",
            r"\btar\s+command\b",
        ],
        "responses": [
            "ADVANCED LINUX COMMANDS\n\n"
            "echo    - print text to terminal\n"
            "  echo 'Hello World'\n"
            "cat     - display file content / concatenate files\n"
            "  cat file.txt   cat file1 file2 > combined.txt\n"
            "sudo    - execute command as superuser\n"
            "  sudo apt-get install package\n"
            "df      - display disk space usage\n"
            "  df -h  (human readable)\n"
            "tar     - archive files\n"
            "  tar -cvf archive.tar dir/   tar -xvf archive.tar\n"
            "apt-get - package manager (Debian/Ubuntu)\n"
            "  sudo apt-get install pkg   sudo apt-get update\n"
            "chmod   - change file permissions\n"
            "  chmod 755 file   chmod +x script.sh\n"
            "hostname- display or set system hostname\n"
            "useradd - create a new user    passwd  - set password\n"
            "groupadd- create a new group\n"
            "grep    - search pattern in files\n"
            "  grep 'word' file.txt   grep -r 'word' dir/\n"
            "sed     - stream editor (find and replace)\n"
            "  sed 's/old/new/g' file.txt\n"
            "uniq    - remove duplicate lines    wc - word count\n"
            "od      - octal dump   gzip/gunzip - compress/decompress\n"
            "find    - search for files   date/cal - date and calendar\n"
            "clear   - clear terminal   top  - real-time process viewer\n"
            "ps      - display running processes\n"
            "  ps aux   ps -ef\n"
            "kill    - send signal to a process\n"
            "  kill PID   kill -9 PID  (force kill)",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  PRACTICALS — SHELL SCRIPTING
    # ══════════════════════════════════════════════════════════════

    # ── Shell and Shell Scripting Basics ──────────────────────────
    {
        "patterns": [
            r"\bshell\s+scripting\b",
            r"\bwhat\s+is\s+(a\s+)?shell\b",
            r"\btypes\s+of\s+shell\b",
            r"\bshell\s+script\b",
            r"\bshell\s+variable(s)?\b",
            r"\bspecial\s+variable(s)?\s+shell\b",
        ],
        "responses": [
            "SHELL AND SHELL SCRIPTING\n\n"
            "Shell:\n"
            "  Command-line interpreter that accepts and executes commands.\n"
            "  Acts as interface between user and OS kernel.\n\n"
            "Types of Shell:\n"
            "  sh   - Bourne Shell (original)\n"
            "  bash - Bourne Again Shell (most common on Linux)\n"
            "  csh  - C Shell    ksh - Korn Shell    zsh - Z Shell\n\n"
            "Shell Script:\n"
            "  A text file containing a sequence of shell commands.\n"
            "  First line: #!/bin/bash  (shebang — specifies interpreter)\n"
            "  Make executable: chmod +x script.sh\n"
            "  Run: ./script.sh or bash script.sh\n\n"
            "Shell Variables:\n"
            "  name='Alice'    # assignment (no spaces around =)\n"
            "  echo $name      # access variable with $\n\n"
            "Special Variables:\n"
            "  $$   - PID of current shell\n"
            "  $0   - name of the script\n"
            "  $n   - nth command-line argument ($1, $2 ...)\n"
            "  $#   - number of arguments\n"
            "  $?   - exit status of last command (0 = success)\n"
            "  $!   - PID of last background process",
        ],
    },

    # ── Shell Operators ───────────────────────────────────────────
    {
        "patterns": [
            r"\bshell\s+operator(s)?\b",
            r"\barithmetic\s+operator(s)?\s+shell\b",
            r"\bcomparison\s+operator(s)?\s+shell\b",
            r"\blogical\s+operator(s)?\s+shell\b",
            r"\barray\s+in\s+shell\b",
        ],
        "responses": [
            "SHELL SCRIPTING — OPERATORS AND ARRAYS\n\n"
            "Arrays:\n"
            "  arr=(10 20 30 40)\n"
            "  echo ${arr[0]}     # 10\n"
            "  echo ${arr[@]}     # all elements\n"
            "  echo ${#arr[@]}    # length of array\n\n"
            "Assignment Operator (=):\n"
            "  x=5    name='Alice'\n\n"
            "Arithmetic Operators (use with $(( )) or expr):\n"
            "  + - * / %  (addition, subtraction, multiply, divide, modulus)\n"
            "  echo $((5 + 3))   # 8\n\n"
            "Equality and Inequality:\n"
            "  ==  (equal, for strings)\n"
            "  !=  (not equal)\n\n"
            "Comparison Operators (for integers in [ ] or test):\n"
            "  -eq  equal           -ne  not equal\n"
            "  -gt  greater than    -lt  less than\n"
            "  -ge  greater or eq   -le  less or equal\n\n"
            "Logical Operators:\n"
            "  !   NOT\n"
            "  -o  OR   (inside [ ])\n"
            "  -a  AND  (inside [ ])\n"
            "  ||  OR   (between commands)\n"
            "  &&  AND  (between commands)",
        ],
    },

    # ── Shell Control Statements ──────────────────────────────────
    {
        "patterns": [
            r"\bif\s+else\s+shell\b",
            r"\bcase\s+esac\b",
            r"\bwhile\s+loop\s+shell\b",
            r"\bfor\s+loop\s+shell\b",
            r"\bbreak\s+continue\s+shell\b",
            r"\bshell\s+function(s)?\b",
            r"\bshell\s+control\s+statement(s)?\b",
        ],
        "responses": [
            "SHELL SCRIPTING — CONTROL STATEMENTS\n\n"
            "if...else:\n"
            "  if [ $x -gt 10 ]; then\n"
            "      echo 'Greater'\n"
            "  elif [ $x -eq 10 ]; then\n"
            "      echo 'Equal'\n"
            "  else\n"
            "      echo 'Less'\n"
            "  fi\n\n"
            "case...esac:\n"
            "  case $day in\n"
            "      Mon) echo 'Monday' ;;\n"
            "      Fri) echo 'Friday' ;;\n"
            "      *)   echo 'Other'  ;;\n"
            "  esac\n\n"
            "while loop:\n"
            "  i=1\n"
            "  while [ $i -le 5 ]; do\n"
            "      echo $i\n"
            "      i=$((i+1))\n"
            "  done\n\n"
            "for loop:\n"
            "  for i in 1 2 3 4 5; do\n"
            "      echo $i\n"
            "  done\n\n"
            "break and continue work the same as in other languages.\n\n"
            "Shell Functions:\n"
            "  greet() {\n"
            "      echo \"Hello, $1!\"\n"
            "  }\n"
            "  greet Alice    # Hello, Alice!",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  PRACTICALS — SYSTEM CALLS IN C
    # ══════════════════════════════════════════════════════════════

    # ── System Calls in C ─────────────────────────────────────────
    {
        "patterns": [
            r"\bsystem\s+call(s)?\s+in\s+c\b",
            r"\bfork\(\)\b",
            r"\bexec\(\)\b",
            r"\bexit\(\)\b",
            r"\bgetpid\(\)\b",
            r"\bmkdir\(\)\s+system\s+call\b",
            r"\busing\s+system\s+calls\b",
        ],
        "responses": [
            "SYSTEM CALLS IN C (Linux)\n"
            "System calls allow C programs to request OS services directly.\n\n"
            "fork():\n"
            "  Creates a new child process (copy of parent).\n"
            "  Returns: 0 to child, child's PID to parent, -1 on error.\n"
            "  pid_t pid = fork();\n"
            "  if (pid == 0) { /* child */ } else { /* parent */ }\n\n"
            "exec() family (execl, execp, execv ...):\n"
            "  Replaces current process image with a new program.\n"
            "  execl('/bin/ls', 'ls', '-l', NULL);\n\n"
            "exit():\n"
            "  Terminates the current process.\n"
            "  exit(0);   // 0 = success, non-zero = error\n\n"
            "getpid():\n"
            "  Returns PID of the calling process.\n"
            "  printf('PID: %d', getpid());\n\n"
            "mkdir() / rmdir():\n"
            "  Create / remove a directory.\n"
            "  mkdir('newdir', 0755);\n"
            "  rmdir('newdir');\n\n"
            "Headers needed:\n"
            "  #include <unistd.h>   // fork, exec, getpid\n"
            "  #include <sys/types.h>\n"
            "  #include <sys/stat.h> // mkdir\n"
            "  #include <stdlib.h>   // exit",
        ],
    },

    # ── OS General Overview (catch-all) ───────────────────────────
    {
        "patterns": [
            r"\bos\s+syllabus\b",
            r"\bos\s+topics\b",
            r"\boperating\s+system\s+topics\b",
            r"\boperating\s+system\b",
        ],
        "responses": [
            "OPERATING SYSTEM TOPICS I KNOW\n"
            "  Unit 1 - Introduction: OS types, structure, shell,\n"
            "           system calls, boot, virtualisation, cloud\n"
            "  Unit 2 - Process & Threads: process states, PCB,\n"
            "           scheduling queues, schedulers, context switch,\n"
            "           IPC, threads, CPU scheduling algorithms\n"
            "           (FCFS, SJF, Priority, Round-Robin, Multilevel)\n"
            "  Unit 3 - Process Synchronization: race condition,\n"
            "           critical section, Peterson's, Bakery algorithm,\n"
            "           mutex, semaphore, classic problems,\n"
            "           monitor, Windows & Linux synchronization\n"
            "  Unit 4 - Deadlock: necessary conditions, RAG,\n"
            "           prevention, avoidance (Banker's algorithm),\n"
            "           detection, recovery\n"
            "  Unit 5 - Memory Management: hierarchy, paging,\n"
            "           segmentation, TLB, virtual memory, demand paging,\n"
            "           page replacement (FIFO, Optimal, LRU), thrashing\n"
            "  Practicals - Basic & Advanced Linux commands,\n"
            "               Shell scripting, System calls in C\n"
            "Ask me about any topic!",
        ],
    },
    # ══════════════════════════════════════════════════════════════
    #  UNIT 1 — INTRODUCTION TO COMPUTER NETWORKS
    # ══════════════════════════════════════════════════════════════

    # ── Data Communication System ─────────────────────────────────
    {
        "patterns": [
            r"\bdata\s+communication\s+system\b",
            r"\bcomponents\s+of\s+data\s+communication\b",
            r"\bdata\s+communication\s+and\s+its\s+components\b",
        ],
        "responses": [
            "DATA COMMUNICATION SYSTEM AND ITS COMPONENTS\n"
            "Data communication is the exchange of data between two devices\n"
            "via a transmission medium (wire or wireless).\n\n"
            "Five components of a data communication system:\n"
            "  1. Message      - the data/information to be communicated\n"
            "                    (text, numbers, images, audio, video)\n"
            "  2. Sender       - device that sends the message (computer,\n"
            "                    phone, camera)\n"
            "  3. Receiver     - device that receives the message\n"
            "  4. Transmission - the physical path a message travels\n"
            "     Medium         (twisted pair, coaxial, fiber, air)\n"
            "  5. Protocol     - set of rules that govern data communication\n"
            "                    (TCP/IP, HTTP, FTP)\n\n"
            "Data flow directions:\n"
            "  Simplex    - one direction only (e.g. keyboard to CPU)\n"
            "  Half-Duplex- both directions, but not simultaneously (walkie-talkie)\n"
            "  Full-Duplex- both directions simultaneously (telephone)",
        ],
    },

    # ── Definition of Network ─────────────────────────────────────
    {
        "patterns": [
            r"\bdefinition\s+of\s+network\b",
            r"\bwhat\s+is\s+a?\s*network\b",
            r"\bcomputer\s+network\s+definition\b",
            r"\bwhat\s+is\s+computer\s+network\b",
            r"\bintroduction\s+to\s+computer\s+network\b",
        ],
        "responses": [
            "DEFINITION OF NETWORK\n"
            "A computer network is a set of interconnected computing devices\n"
            "that can exchange data and share resources with each other.\n\n"
            "Key purposes of a network:\n"
            "  Resource sharing  - share files, printers, internet\n"
            "  Communication     - email, messaging, video calls\n"
            "  Data storage      - centralized and distributed storage\n"
            "  Reliability       - data backup across multiple machines\n\n"
            "Basic network criteria:\n"
            "  Performance  - measured by throughput and delay\n"
            "  Reliability  - accuracy of delivery and fault tolerance\n"
            "  Security     - protecting data from unauthorized access",
        ],
    },

    # ── Types of Network ──────────────────────────────────────────
    {
        "patterns": [
            r"\btypes\s+of\s+network\b",
            r"\blan\b",
            r"\bwan\b",
            r"\bman\b",
            r"\bpan\b",
            r"\bwhat\s+is\s+lan\b",
            r"\bwhat\s+is\s+wan\b",
        ],
        "responses": [
            "TYPES OF NETWORK\n\n"
            "1. PAN (Personal Area Network):\n"
            "   Range: ~10 metres. Personal devices.\n"
            "   e.g. Bluetooth between phone and laptop.\n\n"
            "2. LAN (Local Area Network):\n"
            "   Range: building or campus (~1 km).\n"
            "   High speed, privately owned.\n"
            "   e.g. School lab network, office network.\n\n"
            "3. MAN (Metropolitan Area Network):\n"
            "   Range: city or town (~100 km).\n"
            "   e.g. Cable TV networks, city-wide Wi-Fi.\n\n"
            "4. WAN (Wide Area Network):\n"
            "   Range: countries/continents (unlimited).\n"
            "   Uses public/private communication links.\n"
            "   e.g. The Internet, bank ATM networks.\n\n"
            "Comparison:\n"
            "  Type  | Scope      | Speed   | Ownership\n"
            "  LAN   | Building   | High    | Private\n"
            "  MAN   | City       | Medium  | Private/Public\n"
            "  WAN   | Global     | Lower   | Public",
        ],
    },

    # ── Network Topologies ────────────────────────────────────────
    {
        "patterns": [
            r"\bnetwork\s+topolog(y|ies)\b",
            r"\btypes\s+of\s+topolog(y|ies)\b",
            r"\bbus\s+topolog(y)?\b",
            r"\bstar\s+topolog(y)?\b",
            r"\bring\s+topolog(y)?\b",
            r"\bmesh\s+topolog(y)?\b",
        ],
        "responses": [
            "NETWORK TOPOLOGIES\n"
            "A network topology is the physical or logical arrangement\n"
            "of nodes and connections in a network.\n\n"
            "1. Bus Topology:\n"
            "   All devices share a single common cable (backbone).\n"
            "   Simple and cheap. Failure of backbone breaks network.\n\n"
            "2. Star Topology:\n"
            "   All devices connect to a central hub/switch.\n"
            "   Easy to add/remove nodes. Hub failure = total failure.\n\n"
            "3. Ring Topology:\n"
            "   Each device connects to exactly two neighbours.\n"
            "   Data travels in one direction. Single break can fail network.\n\n"
            "4. Mesh Topology:\n"
            "   Every device connects to every other device.\n"
            "   Highly reliable, but expensive and complex.\n\n"
            "5. Tree (Hierarchical) Topology:\n"
            "   Combination of star and bus. Root node at top.\n\n"
            "6. Hybrid Topology:\n"
            "   Combination of two or more topologies.",
        ],
    },

    # ── Network Protocol ──────────────────────────────────────────
    {
        "patterns": [
            r"\bnetwork\s+protocol\b",
            r"\bwhat\s+is\s+a?\s*protocol\b",
            r"\bprotocol\s+in\s+network\b",
        ],
        "responses": [
            "NETWORK PROTOCOL\n"
            "A protocol is a set of rules that governs how data is\n"
            "transmitted and received over a network.\n\n"
            "Key elements of a protocol:\n"
            "  Syntax    - format/structure of data\n"
            "  Semantics - meaning of each section of bits\n"
            "  Timing    - when and how fast data is sent\n\n"
            "Common protocols:\n"
            "  TCP/IP    - core internet protocol suite\n"
            "  HTTP/HTTPS- web browsing\n"
            "  FTP       - file transfer\n"
            "  SMTP      - email sending\n"
            "  DNS       - domain name resolution\n"
            "  ARP       - IP to MAC address mapping\n\n"
            "Protocols are organised into layers following the\n"
            "OSI or TCP/IP model for structured communication.",
        ],
    },

    # ── Layered Network Architecture ─────────────────────────────
    {
        "patterns": [
            r"\blayered\s+network\s+architecture\b",
            r"\bnetwork\s+layer(s|ed)?\s+architecture\b",
            r"\bwhy\s+layered\s+architecture\b",
        ],
        "responses": [
            "LAYERED NETWORK ARCHITECTURE\n"
            "Layered architecture breaks network communication into\n"
            "separate, manageable layers, each with a specific role.\n\n"
            "Advantages of layering:\n"
            "  Divides complex problem into smaller sub-problems\n"
            "  Each layer can be developed and tested independently\n"
            "  Changes in one layer do not affect others\n"
            "  Provides standardisation between vendors\n\n"
            "Key concepts:\n"
            "  Service    - what a layer offers to the layer above it\n"
            "  Interface  - how adjacent layers communicate\n"
            "  Protocol   - rules a layer follows internally\n\n"
            "Two main models:\n"
            "  OSI Model   - 7 layers (theoretical reference model)\n"
            "  TCP/IP Model- 4 layers (practical implementation)\n\n"
            "Each layer adds a header (encapsulation) when sending\n"
            "and removes it (decapsulation) when receiving.",
        ],
    },

    # ── OSI Reference Model ───────────────────────────────────────
    {
        "patterns": [
            r"\bosi\s+model\b",
            r"\bosi\s+reference\s+model\b",
            r"\bopen\s+system(s)?\s+interconnection\b",
            r"\blayers\s+of\s+osi\b",
            r"\bosi\s+layer(s)?\b",
        ],
        "responses": [
            "OSI REFERENCE MODEL\n"
            "The OSI (Open Systems Interconnection) model is a 7-layer\n"
            "conceptual framework for network communication.\n\n"
            "Layers (top to bottom):\n"
            "  7. Application   - user interface; HTTP, FTP, SMTP\n"
            "  6. Presentation  - encryption, compression, translation\n"
            "  5. Session       - manages sessions and connections\n"
            "  4. Transport     - end-to-end delivery; TCP, UDP\n"
            "  3. Network       - routing, IP addressing; IP, ICMP\n"
            "  2. Data Link     - framing, MAC addressing; Ethernet\n"
            "  1. Physical      - bits over medium; cables, signals\n\n"
            "Mnemonic (top to bottom): All People Seem To Need Data Processing\n"
            "Mnemonic (bottom to top): Please Do Not Throw Sausage Pizza Away\n\n"
            "Data units per layer:\n"
            "  Application/Presentation/Session -> Data\n"
            "  Transport  -> Segment\n"
            "  Network    -> Packet\n"
            "  Data Link  -> Frame\n"
            "  Physical   -> Bits",
        ],
    },

    # ── TCP/IP Protocol Suite ─────────────────────────────────────
    {
        "patterns": [
            r"\btcp[/\s]?ip\s+(protocol\s+)?suite\b",
            r"\btcp[/\s]?ip\s+model\b",
            r"\binternet\s+protocol\s+suite\b",
            r"\boverview\s+of\s+tcp[/\s]?ip\b",
        ],
        "responses": [
            "TCP/IP PROTOCOL SUITE\n"
            "TCP/IP (Transmission Control Protocol / Internet Protocol)\n"
            "is the practical model used on the Internet. It has 4 layers.\n\n"
            "Layers:\n"
            "  4. Application   - HTTP, FTP, SMTP, DNS, Telnet\n"
            "  3. Transport     - TCP (reliable), UDP (unreliable)\n"
            "  2. Internet      - IP, ARP, RARP, ICMP\n"
            "  1. Network Access- Ethernet, Wi-Fi, physical medium\n\n"
            "OSI vs TCP/IP:\n"
            "  OSI: 7 layers (theoretical)  |  TCP/IP: 4 layers (practical)\n"
            "  OSI layers 5+6+7 map to TCP/IP Application layer.\n\n"
            "Key protocols:\n"
            "  TCP  - connection-oriented, reliable, ordered delivery\n"
            "  UDP  - connectionless, faster, no guarantee\n"
            "  IP   - addressing and routing packets\n"
            "  ARP  - resolves IP to MAC address",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  UNIT 2 — PHYSICAL LAYER COMMUNICATION
    # ══════════════════════════════════════════════════════════════

    # ── Analog and Digital Signals ────────────────────────────────
    {
        "patterns": [
            r"\banalog\s+(and\s+)?digital\s+signal(s)?\b",
            r"\bdifference\s+between\s+analog\s+and\s+digital\b",
            r"\bwhat\s+is\s+analog\s+signal\b",
            r"\bwhat\s+is\s+digital\s+signal\b",
        ],
        "responses": [
            "ANALOG AND DIGITAL SIGNALS\n\n"
            "Analog Signal:\n"
            "  Continuous signal that varies smoothly over time.\n"
            "  Has infinite values between any two points.\n"
            "  Described by: Amplitude, Frequency, Phase\n"
            "  Examples: sound waves, AM/FM radio\n"
            "  Susceptible to noise and distortion.\n\n"
            "Digital Signal:\n"
            "  Discrete signal with only two states: 0 and 1 (bits).\n"
            "  More noise resistant than analog.\n"
            "  Used in modern computers and networks.\n"
            "  Examples: computer data, digital telephony.\n\n"
            "Key analog signal properties:\n"
            "  Amplitude  - peak strength of the signal (volts)\n"
            "  Frequency  - cycles per second (Hz)\n"
            "  Period     - time for one complete cycle (1/frequency)\n"
            "  Phase      - position of waveform relative to time zero\n"
            "  Wavelength - distance a signal travels in one period",
        ],
    },

    # ── Bandwidth ─────────────────────────────────────────────────
    {
        "patterns": [
            r"\bdefinition\s+of\s+bandwidth\b",
            r"\bwhat\s+is\s+bandwidth\b",
            r"\bbandwidth\s+in\s+network\b",
        ],
        "responses": [
            "DEFINITION OF BANDWIDTH\n\n"
            "Bandwidth (Analog):\n"
            "  The range of frequencies a channel can carry.\n"
            "  Measured in Hertz (Hz).\n"
            "  Bandwidth = f_max - f_min\n"
            "  Example: telephone line carries 300 Hz to 3300 Hz\n"
            "           => Bandwidth = 3000 Hz\n\n"
            "Bandwidth (Digital):\n"
            "  Maximum number of bits that can be transmitted\n"
            "  per second through a channel.\n"
            "  Measured in bps (bits per second): Kbps, Mbps, Gbps.\n\n"
            "Related concepts:\n"
            "  Throughput  - actual data rate achieved (always <= bandwidth)\n"
            "  Latency     - delay from sender to receiver\n"
            "  Jitter      - variation in packet arrival time",
        ],
    },

    # ── Maximum Data Rate ─────────────────────────────────────────
    {
        "patterns": [
            r"\bmaximum\s+data\s+rate\b",
            r"\bnyquist\s+(theorem|rate)\b",
            r"\bshannon(\'s)?\s+(theorem|capacity)\b",
            r"\bchannel\s+capacity\b",
        ],
        "responses": [
            "MAXIMUM DATA RATE OF A CHANNEL\n\n"
            "Nyquist's Theorem (Noiseless channel):\n"
            "  For a noiseless channel with bandwidth B and\n"
            "  signal levels L:\n"
            "  Max data rate = 2 x B x log2(L)  bps\n\n"
            "  Example: B = 3000 Hz, L = 2 (binary)\n"
            "  Max rate = 2 x 3000 x log2(2) = 6000 bps\n\n"
            "Shannon's Theorem (Noisy channel):\n"
            "  For a channel with bandwidth B and\n"
            "  signal-to-noise ratio (SNR):\n"
            "  Max data rate = B x log2(1 + SNR)  bps\n\n"
            "  Example: B = 3000 Hz, SNR = 30 dB (SNR = 1000)\n"
            "  Max rate = 3000 x log2(1001) ≈ 30,000 bps\n\n"
            "Shannon's limit is a theoretical upper bound;\n"
            "actual throughput is always lower due to noise and error.",
        ],
    },

    # ── Line Encoding Schemes ─────────────────────────────────────
    {
        "patterns": [
            r"\bline\s+encoding\s+(scheme(s)?)?\b",
            r"\bnrz\b",
            r"\bmanchester\s+encoding\b",
            r"\bdigital\s+to\s+digital\s+encoding\b",
        ],
        "responses": [
            "LINE ENCODING SCHEMES\n"
            "Line encoding converts digital data (bits) into digital signals\n"
            "for transmission over a medium.\n\n"
            "1. Unipolar (NRZ):\n"
            "   Uses only positive voltage levels.\n"
            "   0 = 0V, 1 = +V\n\n"
            "2. Polar NRZ (Non-Return to Zero):\n"
            "   NRZ-L  : 1 = high voltage, 0 = low voltage\n"
            "   NRZ-I  : 1 = voltage change, 0 = no change\n\n"
            "3. Polar RZ (Return to Zero):\n"
            "   Signal returns to 0V between each bit.\n\n"
            "4. Biphase:\n"
            "   Manchester  : 0 = high-to-low, 1 = low-to-high transition\n"
            "   Diff. Manchester: transition at middle of every bit\n\n"
            "5. Bipolar (AMI):\n"
            "   0 = 0V, 1 alternates between +V and -V\n\n"
            "Manchester encoding is self-clocking and immune to\n"
            "polarity reversal; widely used in Ethernet (10Base-T).",
        ],
    },

    # ── Transmission Modes ────────────────────────────────────────
    {
        "patterns": [
            r"\btransmission\s+mode(s)?\b",
            r"\bserial\s+transmission\b",
            r"\bparallel\s+transmission\b",
            r"\bsynchronous\s+transmission\b",
            r"\basynchronous\s+transmission\b",
        ],
        "responses": [
            "TRANSMISSION MODES\n\n"
            "1. Parallel Transmission:\n"
            "   Multiple bits sent simultaneously over multiple wires.\n"
            "   Fast but expensive and limited to short distances.\n"
            "   e.g. internal computer buses.\n\n"
            "2. Serial Transmission:\n"
            "   One bit at a time over a single wire. Slower but cheaper\n"
            "   and suitable for long distances.\n\n"
            "   Serial is divided into:\n\n"
            "   Asynchronous:\n"
            "     Each byte framed with start and stop bits.\n"
            "     No synchronisation needed between sender/receiver.\n"
            "     Suitable for irregular, low-speed data (keyboard).\n\n"
            "   Synchronous:\n"
            "     Continuous stream of bits with shared clock.\n"
            "     No start/stop bits; faster and more efficient.\n"
            "     Used in high-speed links (SONET, HDLC).\n\n"
            "   Isochronous:\n"
            "     Guarantees constant bit rate (real-time audio/video).",
        ],
    },

    # ── Modulation Techniques ─────────────────────────────────────
    {
        "patterns": [
            r"\bmodulation\s+technique(s)?\b",
            r"\bask\b",
            r"\bfsk\b",
            r"\bpsk\b",
            r"\bqam\b",
            r"\bwhat\s+is\s+modulation\b",
            r"\banalog\s+to\s+analog\s+modulation\b",
        ],
        "responses": [
            "MODULATION TECHNIQUES\n"
            "Modulation converts a digital/analog signal into a form\n"
            "suitable for transmission over a medium.\n\n"
            "Digital-to-Analog Modulation:\n"
            "  ASK (Amplitude Shift Keying):\n"
            "    Bit 1 = carrier with high amplitude\n"
            "    Bit 0 = carrier with low/no amplitude\n"
            "    Simple but susceptible to noise.\n\n"
            "  FSK (Frequency Shift Keying):\n"
            "    Bit 1 = higher frequency carrier\n"
            "    Bit 0 = lower frequency carrier\n"
            "    Less noise-sensitive than ASK.\n\n"
            "  PSK (Phase Shift Keying):\n"
            "    Phase of carrier changes to represent bits.\n"
            "    BPSK (binary), QPSK (quadrature).\n\n"
            "  QAM (Quadrature Amplitude Modulation):\n"
            "    Combines ASK + PSK for higher data rates.\n"
            "    Used in modern broadband and cable systems.",
        ],
    },

    # ── Multiplexing ──────────────────────────────────────────────
    {
        "patterns": [
            r"\bmultiplexing\s+technique(s)?\b",
            r"\bfdm\b",
            r"\btdm\b",
            r"\bwdm\b",
            r"\bwhat\s+is\s+multiplexing\b",
            r"\bfrequency\s+division\s+multiplexing\b",
            r"\btime\s+division\s+multiplexing\b",
        ],
        "responses": [
            "MULTIPLEXING TECHNIQUES\n"
            "Multiplexing allows multiple signals to share a single\n"
            "transmission medium simultaneously.\n\n"
            "1. FDM (Frequency Division Multiplexing):\n"
            "   Each channel gets a unique frequency band.\n"
            "   Channels are separated by guard bands.\n"
            "   Used in: radio broadcasting, cable TV, ADSL.\n\n"
            "2. TDM (Time Division Multiplexing):\n"
            "   Channel is divided into time slots.\n"
            "   Each sender gets a dedicated time slot in rotation.\n"
            "   Synchronous TDM: fixed slots (may waste if sender idle).\n"
            "   Statistical TDM: slots allocated on demand (efficient).\n"
            "   Used in: telephony (T1/E1 lines), SONET.\n\n"
            "3. WDM (Wavelength Division Multiplexing):\n"
            "   Multiple light wavelengths over a single fiber.\n"
            "   DWDM supports 100s of channels.\n"
            "   Used in: optical fiber networks.",
        ],
    },

    # ── Transmission Media ────────────────────────────────────────
    {
        "patterns": [
            r"\btransmission\s+media\b",
            r"\bguided\s+(and\s+)?unguided\s+media\b",
            r"\btwisted\s+pair\s+(cable)?\b",
            r"\bcoaxial\s+(cable)?\b",
            r"\bfiber\s+optic\b",
            r"\bwireless\s+transmission\b",
        ],
        "responses": [
            "TRANSMISSION MEDIA — GUIDED AND UNGUIDED\n\n"
            "GUIDED (Wired) Media:\n\n"
            "1. Twisted Pair Cable:\n"
            "   Two insulated copper wires twisted together.\n"
            "   UTP (Unshielded) - cheap, common (telephone, Ethernet)\n"
            "   STP (Shielded) - less noise, higher cost.\n"
            "   Max bandwidth ~100 Mbps (Cat5), 10 Gbps (Cat6).\n\n"
            "2. Coaxial Cable:\n"
            "   Central conductor + insulator + metallic shield.\n"
            "   Higher bandwidth than twisted pair.\n"
            "   Used in cable TV, earlier Ethernet.\n\n"
            "3. Fiber Optic Cable:\n"
            "   Transmits light signals through glass/plastic core.\n"
            "   Very high bandwidth, immune to electromagnetic noise.\n"
            "   Long-distance, backbone networks.\n\n"
            "UNGUIDED (Wireless) Media:\n"
            "  Radio waves     - AM/FM, Wi-Fi, Bluetooth\n"
            "  Microwaves      - satellite, point-to-point links\n"
            "  Infrared        - TV remote, short-range (LOS required)",
        ],
    },

    # ── Switching Techniques ──────────────────────────────────────
    {
        "patterns": [
            r"\bswitching\s+technique(s)?\b",
            r"\bcircuit\s+switching\b",
            r"\bpacket\s+switching\b",
            r"\bdatagram\s+switching\b",
            r"\bvirtual\s+circuit\s+switching\b",
            r"\bconnectionless\s+datagram\b",
            r"\bconnection[- ]oriented\s+virtual\s+circuit\b",
        ],
        "responses": [
            "SWITCHING TECHNIQUES\n"
            "Switching is how data is routed from source to destination.\n\n"
            "1. Circuit Switching:\n"
            "   A dedicated physical path is established before communication.\n"
            "   Resources reserved for entire session duration.\n"
            "   Phases: connection setup -> data transfer -> teardown.\n"
            "   Pros: guaranteed bandwidth, low delay once connected.\n"
            "   Cons: wasteful if idle, long setup time.\n"
            "   Example: Traditional telephone network (PSTN).\n\n"
            "2. Packet Switching:\n"
            "   Data is broken into packets; each routed independently.\n\n"
            "   a) Connectionless (Datagram Switching):\n"
            "      Each packet has source/destination address.\n"
            "      Packets may take different routes, arrive out of order.\n"
            "      Example: IP (Internet Protocol).\n\n"
            "   b) Connection-Oriented (Virtual Circuit Switching):\n"
            "      A logical path is set up before transmission.\n"
            "      All packets follow the same path; arrive in order.\n"
            "      Example: ATM networks, MPLS.",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  UNIT 3 — DATA LINK LAYER FUNCTIONS AND PROTOCOL
    # ══════════════════════════════════════════════════════════════

    # ── Framing ───────────────────────────────────────────────────
    {
        "patterns": [
            r"\bframing\s+(in\s+data\s+link|methods)?\b",
            r"\bdefinition\s+of\s+framing\b",
            r"\bframing\s+methods\b",
            r"\bwhat\s+is\s+framing\b",
        ],
        "responses": [
            "FRAMING IN DATA LINK LAYER\n"
            "Framing is the process of dividing a stream of bits from the\n"
            "Network layer into manageable units called frames.\n\n"
            "Why framing?\n"
            "  Defines boundaries of each message.\n"
            "  Allows error detection and flow control per frame.\n\n"
            "Framing methods:\n\n"
            "1. Fixed-size framing:\n"
            "   All frames have the same size.\n"
            "   No delimiters needed. Simple but inflexible.\n"
            "   Example: ATM cells (53 bytes).\n\n"
            "2. Variable-size framing:\n"
            "   a) Character count:\n"
            "      First field of frame specifies number of characters.\n"
            "      Problem: count error corrupts framing.\n\n"
            "   b) Flag bytes with byte stuffing:\n"
            "      Special flag byte (e.g. 01111110) marks frame boundary.\n"
            "      Escape character inserted before any flag in data.\n\n"
            "   c) Bit stuffing:\n"
            "      After five consecutive 1s, a 0 is inserted.\n"
            "      Receiver removes stuffed 0 after five 1s.\n"
            "      Used in HDLC protocol.",
        ],
    },

    # ── Error Detection ───────────────────────────────────────────
    {
        "patterns": [
            r"\berror\s+detection\s+technique(s)?\b",
            r"\bparity\s+(bit|check)\b",
            r"\bcrc\b",
            r"\bchecksum\b",
            r"\bcyclic\s+redundancy\s+check\b",
            r"\bvrc\b",
            r"\blrc\b",
        ],
        "responses": [
            "ERROR DETECTION TECHNIQUES\n"
            "Error detection finds whether data was corrupted in transit.\n\n"
            "1. Parity Check:\n"
            "   VRC (Vertical Redundancy Check) - single parity bit.\n"
            "   Even parity: total 1s (including parity bit) is even.\n"
            "   Odd  parity: total 1s is odd.\n"
            "   Detects single-bit errors only.\n\n"
            "   LRC (Longitudinal Redundancy Check) - 2D parity.\n"
            "   Parity computed for each column of a block.\n\n"
            "2. Checksum:\n"
            "   Sender sums all data segments, sends total (checksum).\n"
            "   Receiver sums all received data + checksum; result = 0 -> OK.\n"
            "   Used in IP, TCP, UDP headers.\n\n"
            "3. CRC (Cyclic Redundancy Check):\n"
            "   Most powerful. Uses polynomial division.\n"
            "   Sender appends remainder (FCS) to data.\n"
            "   Receiver divides; remainder = 0 means no error.\n"
            "   Detects all burst errors up to the degree of divisor.\n"
            "   Used in Ethernet, Wi-Fi (802.11).",
        ],
    },

    # ── Error Correction ──────────────────────────────────────────
    {
        "patterns": [
            r"\berror\s+correction\s+technique(s)?\b",
            r"\bhamming\s+(code|distance)\b",
            r"\bforward\s+error\s+correction\b",
            r"\bfec\b",
        ],
        "responses": [
            "ERROR CORRECTION TECHNIQUES\n\n"
            "Two approaches to error correction:\n\n"
            "1. FEC (Forward Error Correction):\n"
            "   Receiver corrects errors without retransmission.\n"
            "   Extra redundant bits allow reconstruction of data.\n\n"
            "   Hamming Code:\n"
            "     Inserts parity bits at positions that are powers of 2\n"
            "     (1, 2, 4, 8, ...).\n"
            "     For m data bits, r parity bits needed: 2^r >= m + r + 1.\n"
            "     Example: 4 data bits -> 3 parity bits (total 7 bits).\n"
            "     Can detect and correct single-bit errors.\n\n"
            "2. ARQ (Automatic Repeat Request):\n"
            "   Receiver detects error and requests retransmission.\n"
            "   Types:\n"
            "     Stop-and-Wait ARQ\n"
            "     Go-Back-N ARQ\n"
            "     Selective Repeat ARQ\n\n"
            "Hamming Distance:\n"
            "  Number of bit positions in which two codewords differ.\n"
            "  To detect d errors: minimum Hamming distance = d + 1.\n"
            "  To correct d errors: minimum Hamming distance = 2d + 1.",
        ],
    },

    # ── Flow Control ──────────────────────────────────────────────
    {
        "patterns": [
            r"\bflow\s+control\s+(mechanism(s)?)?\b",
            r"\bstop\s+and\s+wait\s+(arq|protocol)\b",
            r"\bgo[- ]back[- ]n\s+(arq|protocol)\b",
            r"\bpoint\s+to\s+point\s+protocol\b",
            r"\bppp\b",
        ],
        "responses": [
            "FLOW CONTROL MECHANISMS\n"
            "Flow control ensures sender does not overwhelm the receiver.\n\n"
            "1. Stop-and-Wait (Simplex Protocol):\n"
            "   Sender sends one frame, waits for ACK before sending next.\n"
            "   Simple but inefficient (low utilisation).\n"
            "   Utilisation = T_t / (T_t + 2 x T_p)\n\n"
            "2. Stop-and-Wait ARQ:\n"
            "   Adds error control: if ACK not received in timeout,\n"
            "   retransmit the frame.\n"
            "   Handles lost frames and lost ACKs.\n\n"
            "3. Go-Back-N ARQ:\n"
            "   Sender can send up to N frames without waiting for ACK.\n"
            "   Uses a sliding window of size N.\n"
            "   On error: retransmit errored frame AND all subsequent frames.\n"
            "   Efficient but may retransmit correct frames.\n\n"
            "4. Point-to-Point Protocol (PPP):\n"
            "   Used for direct connection between two nodes (e.g. dial-up).\n"
            "   Provides framing, error detection, and authentication.\n"
            "   Supports multiple network layer protocols.",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  UNIT 4 — MULTIPLE ACCESS PROTOCOL AND NETWORKS
    # ══════════════════════════════════════════════════════════════

    # ── ALOHA Protocols ───────────────────────────────────────────
    {
        "patterns": [
            r"\baloha\s+protocol(s)?\b",
            r"\bpure\s+aloha\b",
            r"\bslotted\s+aloha\b",
            r"\bwhat\s+is\s+aloha\b",
        ],
        "responses": [
            "ALOHA PROTOCOLS\n"
            "ALOHA is a random access protocol where nodes transmit\n"
            "whenever they have data (no coordination).\n\n"
            "1. Pure ALOHA:\n"
            "   Station transmits whenever data is ready.\n"
            "   If collision occurs, wait a random time and retransmit.\n"
            "   Maximum throughput = 18.4% (1 / 2e)\n"
            "   Simple but inefficient.\n\n"
            "2. Slotted ALOHA:\n"
            "   Time is divided into equal-sized slots.\n"
            "   Stations may only transmit at the beginning of a slot.\n"
            "   Reduces collision window by half.\n"
            "   Maximum throughput = 36.8% (1 / e)\n\n"
            "Collision in ALOHA:\n"
            "  Occurs when two or more stations transmit simultaneously.\n"
            "  Collided frames are discarded; stations retransmit after\n"
            "  a random back-off delay.",
        ],
    },

    # ── CSMA/CD ───────────────────────────────────────────────────
    {
        "patterns": [
            r"\bcsma[/\s]?cd\b",
            r"\bcsma\s+protocol(s)?\b",
            r"\bcarrier\s+sense\s+multiple\s+access\b",
            r"\bcollision\s+detection\b",
        ],
        "responses": [
            "CSMA/CD (Carrier Sense Multiple Access / Collision Detection)\n\n"
            "CSMA:\n"
            "  Stations listen to the channel before transmitting.\n"
            "  If channel idle -> transmit. If busy -> wait.\n\n"
            "CSMA variants:\n"
            "  1-persistent: if channel idle, transmit immediately.\n"
            "  Non-persistent: if busy, wait random time, then sense again.\n"
            "  p-persistent: if idle, transmit with probability p.\n\n"
            "CSMA/CD (Collision Detection):\n"
            "  Stations also monitor the channel during transmission.\n"
            "  If collision detected: stop, send jam signal, wait random\n"
            "  back-off time (Binary Exponential Back-off), then retry.\n"
            "  Used in: Traditional Ethernet (IEEE 802.3).\n\n"
            "CSMA/CA (Collision Avoidance):\n"
            "  Used in wireless (Wi-Fi, IEEE 802.11) where collision\n"
            "  detection is impractical.\n"
            "  Uses RTS/CTS frames to reserve the channel.",
        ],
    },

    # ── Ethernet LANs ─────────────────────────────────────────────
    {
        "patterns": [
            r"\bethernet\s+(lan|lans)\b",
            r"\bwhat\s+is\s+ethernet\b",
            r"\bethernet\s+standard(s)?\b",
            r"\bieee\s+802\.3\b",
        ],
        "responses": [
            "ETHERNET LANs\n"
            "Ethernet (IEEE 802.3) is the most widely used LAN technology.\n\n"
            "Characteristics:\n"
            "  Uses CSMA/CD for media access control.\n"
            "  Frame size: 64 to 1518 bytes.\n"
            "  MAC addressing: 48-bit (6-byte) hardware address.\n\n"
            "Ethernet frame structure:\n"
            "  Preamble | Dest. MAC | Src. MAC | Type | Data | FCS\n"
            "  7 bytes  | 6 bytes   | 6 bytes  |2 byte|46-1500|4 bytes\n\n"
            "Common Ethernet standards:\n"
            "  10Base-T   - 10 Mbps, twisted pair\n"
            "  100Base-TX - 100 Mbps (Fast Ethernet), twisted pair\n"
            "  1000Base-T - 1 Gbps (Gigabit Ethernet), twisted pair\n"
            "  10GBase-SR - 10 Gbps, fiber optic\n\n"
            "Modern Ethernet:\n"
            "  Switched Ethernet uses switches (not hubs).\n"
            "  Full-duplex mode eliminates collisions entirely.",
        ],
    },

    # ── Connecting LAN Devices ────────────────────────────────────
    {
        "patterns": [
            r"\bconnecting\s+lan\b",
            r"\bback[- ]bone\s+network(s)?\b",
            r"\brepeater(s)?\b",
            r"\bhub(s)?\b",
            r"\bswitch(es)?\s+in\s+network\b",
            r"\bbridge(s)?\s+in\s+network\b",
            r"\brouter(s)?\s+in\s+network\b",
            r"\bgateway(s)?\s+in\s+network\b",
            r"\bnetwork\s+device(s)?\b",
        ],
        "responses": [
            "CONNECTING LAN AND BACK-BONE NETWORKS\n"
            "Network devices connect individual devices and segments.\n\n"
            "1. Repeater (Layer 1):\n"
            "   Regenerates and amplifies weak signals.\n"
            "   Extends network range. No filtering.\n\n"
            "2. Hub (Layer 1):\n"
            "   Multi-port repeater. Broadcasts to all ports.\n"
            "   All devices share bandwidth. Half-duplex only.\n\n"
            "3. Bridge (Layer 2):\n"
            "   Connects two LAN segments. Filters traffic using MAC.\n"
            "   Reduces collision domain.\n\n"
            "4. Switch (Layer 2):\n"
            "   Multi-port bridge. Learns MAC-to-port mapping.\n"
            "   Forwards frames only to destination port.\n"
            "   Each port is its own collision domain.\n\n"
            "5. Router (Layer 3):\n"
            "   Connects different networks. Uses IP addresses.\n"
            "   Finds best path using routing algorithms.\n"
            "   Separates broadcast domains.\n\n"
            "6. Gateway (Layer 4+):\n"
            "   Protocol converter. Connects networks with different\n"
            "   protocols (e.g. LAN to WAN, email gateway).",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  UNIT 5 — NETWORK LAYER FUNCTIONS AND PROTOCOLS
    # ══════════════════════════════════════════════════════════════

    # ── Connection-oriented vs Connectionless ─────────────────────
    {
        "patterns": [
            r"\bconnection[- ]oriented\s+(vs|versus)\s+connectionless\b",
            r"\bconnectionless\s+service(s)?\b",
            r"\bconnection[- ]oriented\s+service(s)?\b",
        ],
        "responses": [
            "CONNECTION-ORIENTED vs CONNECTIONLESS SERVICES\n\n"
            "Connection-Oriented Service:\n"
            "  A logical connection (virtual circuit) is established\n"
            "  before data transfer.\n"
            "  Phases: setup -> data transfer -> teardown.\n"
            "  Packets follow the same path; arrive in order.\n"
            "  Reliable, but adds overhead.\n"
            "  Examples: TCP, ATM virtual circuits.\n\n"
            "Connectionless Service:\n"
            "  No prior connection setup. Each packet routed independently.\n"
            "  Packets may arrive out of order or be lost.\n"
            "  Flexible and fast, but no delivery guarantee.\n"
            "  Examples: IP (Internet Protocol), UDP.\n\n"
            "Comparison:\n"
            "  Feature           | Connection-Oriented | Connectionless\n"
            "  Setup required    | Yes                 | No\n"
            "  Ordered delivery  | Yes                 | No\n"
            "  Reliability       | High                | Low\n"
            "  Overhead          | High                | Low\n"
            "  Example protocol  | TCP                 | IP / UDP",
        ],
    },

    # ── Routing ───────────────────────────────────────────────────
    {
        "patterns": [
            r"\bdefinition\s+of\s+routing\b",
            r"\bwhat\s+is\s+routing\b",
            r"\brouting\s+algorithm(s)?\b",
            r"\blink\s+state\s+routing\b",
            r"\bdistance\s+vector\s+routing\b",
            r"\bdjikstra\b",
            r"\bdijkstra\b",
            r"\bbellman[- ]ford\b",
        ],
        "responses": [
            "ROUTING\n"
            "Routing is the process of finding the best path for data\n"
            "packets from source to destination across networks.\n\n"
            "Routing Algorithms:\n\n"
            "1. Distance Vector Routing (Bellman-Ford):\n"
            "   Each router knows only the distance to its neighbours.\n"
            "   Routers exchange routing tables periodically.\n"
            "   Slow convergence; suffers from count-to-infinity problem.\n"
            "   Example protocols: RIP (Routing Information Protocol).\n\n"
            "2. Link State Routing (Dijkstra's Algorithm):\n"
            "   Each router builds a complete map of the network.\n"
            "   Broadcasts link state info to all routers (flooding).\n"
            "   Computes shortest path tree using Dijkstra's algorithm.\n"
            "   Faster convergence, more accurate.\n"
            "   Example protocols: OSPF.\n\n"
            "3. Path Vector Routing:\n"
            "   Used between autonomous systems (inter-domain).\n"
            "   Example: BGP (Border Gateway Protocol).",
        ],
    },

    # ── IP Protocol and Addressing ────────────────────────────────
    {
        "patterns": [
            r"\bip\s+protocol\b",
            r"\bip\s+address(es|ing)?\b",
            r"\binternet\s+protocol\b",
            r"\bipv4\b",
            r"\bipv6\b",
            r"\bip\s+address\s+classes\b",
            r"\bsubnetting\b",
        ],
        "responses": [
            "IP PROTOCOL AND IP ADDRESSES\n\n"
            "IP (Internet Protocol):\n"
            "  Connectionless, best-effort delivery protocol.\n"
            "  Handles addressing and routing of packets.\n"
            "  No guarantee of delivery, ordering, or error correction.\n\n"
            "IPv4 Address:\n"
            "  32-bit address written in dotted-decimal notation.\n"
            "  Example: 192.168.1.10\n"
            "  About 4.3 billion unique addresses.\n\n"
            "IP Address Classes (Classful):\n"
            "  Class A: 1.0.0.0  - 127.255.255.255  (large networks)\n"
            "  Class B: 128.0.0.0- 191.255.255.255  (medium networks)\n"
            "  Class C: 192.0.0.0- 223.255.255.255  (small networks)\n"
            "  Class D: multicast  Class E: experimental\n\n"
            "IPv6 Address:\n"
            "  128-bit address written in hexadecimal.\n"
            "  Example: 2001:0db8:85a3::8a2e:0370:7334\n"
            "  Virtually unlimited addresses.\n\n"
            "Special addresses:\n"
            "  127.0.0.1       - loopback (localhost)\n"
            "  255.255.255.255 - broadcast",
        ],
    },

    # ── ARP and RARP ──────────────────────────────────────────────
    {
        "patterns": [
            r"\barp\b",
            r"\brarp\b",
            r"\baddress\s+resolution\s+protocol\b",
            r"\barp\s+and\s+rarp\b",
        ],
        "responses": [
            "ARP AND RARP\n\n"
            "ARP (Address Resolution Protocol):\n"
            "  Resolves a known IP address to a MAC (hardware) address.\n"
            "  When a device wants to communicate on a LAN, it broadcasts\n"
            "  an ARP request: 'Who has IP 192.168.1.5?'\n"
            "  The device with that IP replies with its MAC address.\n"
            "  ARP cache stores learned IP-to-MAC mappings.\n\n"
            "ARP process:\n"
            "  1. Host A wants to send to 192.168.1.5\n"
            "  2. A broadcasts ARP request to all (FF:FF:FF:FF:FF:FF)\n"
            "  3. Host B (with that IP) replies with its MAC\n"
            "  4. Host A stores the mapping, sends the frame\n\n"
            "RARP (Reverse ARP):\n"
            "  Resolves a known MAC address to an IP address.\n"
            "  Used by diskless workstations to find their own IP.\n"
            "  Largely replaced by DHCP (Dynamic Host Configuration Protocol).",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  UNIT 6 — TRANSPORT LAYER FUNCTIONS AND PROTOCOLS
    # ══════════════════════════════════════════════════════════════

    # ── Transport Services ────────────────────────────────────────
    {
        "patterns": [
            r"\btransport\s+service(s)?\b",
            r"\btransport\s+layer\s+function(s)?\b",
            r"\bwhat\s+does\s+transport\s+layer\s+do\b",
        ],
        "responses": [
            "TRANSPORT LAYER FUNCTIONS AND SERVICES\n\n"
            "The Transport Layer provides end-to-end communication\n"
            "between application processes on different hosts.\n\n"
            "Key services:\n"
            "  Process-to-process delivery - uses port numbers\n"
            "  Segmentation and reassembly  - breaks data into segments\n"
            "  Connection control           - connection-oriented (TCP)\n"
            "                                 or connectionless (UDP)\n"
            "  Flow control                 - prevents sender from\n"
            "                                 overwhelming receiver\n"
            "  Error control                - ensures correct delivery\n"
            "  Multiplexing/Demultiplexing  - multiple apps share network\n\n"
            "Port Numbers:\n"
            "  Well-known ports: 0-1023     (HTTP=80, FTP=21, SMTP=25)\n"
            "  Registered ports: 1024-49151\n"
            "  Dynamic ports   : 49152-65535\n\n"
            "Main protocols: TCP and UDP.",
        ],
    },

    # ── TCP vs UDP ────────────────────────────────────────────────
    {
        "patterns": [
            r"\btcp\s+(vs|versus)\s+udp\b",
            r"\bwhat\s+is\s+tcp\b",
            r"\bwhat\s+is\s+udp\b",
            r"\btcp\s+protocol\b",
            r"\budp\s+protocol\b",
            r"\bdifference\s+between\s+tcp\s+and\s+udp\b",
        ],
        "responses": [
            "TCP vs UDP\n\n"
            "TCP (Transmission Control Protocol):\n"
            "  Connection-oriented: establishes connection before data.\n"
            "  Reliable: guarantees delivery, ordering, and no duplicates.\n"
            "  Uses acknowledgements, sequence numbers, and retransmission.\n"
            "  Flow control (sliding window) and congestion control.\n"
            "  Slower but trustworthy.\n"
            "  Uses: HTTP/HTTPS, FTP, SMTP, SSH.\n\n"
            "UDP (User Datagram Protocol):\n"
            "  Connectionless: no handshake needed.\n"
            "  Unreliable: no guarantee of delivery or ordering.\n"
            "  No flow or congestion control.\n"
            "  Very fast with minimal overhead.\n"
            "  Uses: DNS, DHCP, video streaming, online gaming, VoIP.\n\n"
            "Comparison:\n"
            "  Feature        | TCP         | UDP\n"
            "  Connection     | Yes         | No\n"
            "  Reliability    | Yes         | No\n"
            "  Speed          | Slower      | Faster\n"
            "  Header size    | 20 bytes    | 8 bytes\n"
            "  Use case       | File xfer   | Streaming",
        ],
    },

    # ── TCP Three-Way Handshake ───────────────────────────────────
    {
        "patterns": [
            r"\btcp\s+connection\s+establishment\b",
            r"\bthree[- ]way\s+handshake\b",
            r"\b3[- ]way\s+handshake\b",
            r"\bsyn\s+ack\b",
        ],
        "responses": [
            "TCP CONNECTION ESTABLISHMENT — THREE-WAY HANDSHAKE\n\n"
            "Before data transfer, TCP establishes a connection using\n"
            "the three-way handshake:\n\n"
            "Step 1 — SYN:\n"
            "  Client sends a TCP segment with SYN flag set.\n"
            "  Contains client's initial sequence number (ISN).\n"
            "  e.g. SYN, Seq=x\n\n"
            "Step 2 — SYN-ACK:\n"
            "  Server responds with SYN and ACK flags set.\n"
            "  Acknowledges client's SYN: ACK = x+1.\n"
            "  Sends server's own ISN: Seq=y.\n"
            "  e.g. SYN-ACK, Seq=y, ACK=x+1\n\n"
            "Step 3 — ACK:\n"
            "  Client sends ACK: ACK = y+1.\n"
            "  Connection is now ESTABLISHED.\n\n"
            "After the handshake, data transfer begins.\n\n"
            "TCP Connection Release (Four-way):\n"
            "  Client -> FIN\n"
            "  Server -> ACK\n"
            "  Server -> FIN\n"
            "  Client -> ACK  (connection closed)",
        ],
    },

    # ══════════════════════════════════════════════════════════════
    #  UNIT 7 — OVERVIEW OF APPLICATION LAYER PROTOCOLS
    # ══════════════════════════════════════════════════════════════

    # ── DNS ───────────────────────────────────────────────────────
    {
        "patterns": [
            r"\bdns\b",
            r"\bdomain\s+name\s+system\b",
            r"\bwhat\s+is\s+dns\b",
            r"\bname\s+resolution\b",
        ],
        "responses": [
            "DNS (Domain Name System)\n"
            "DNS translates human-readable domain names into IP addresses.\n"
            "It is a distributed hierarchical naming system.\n\n"
            "Why DNS?\n"
            "  Humans remember names (google.com) not IPs (142.250.192.14).\n\n"
            "DNS Hierarchy:\n"
            "  Root -> Top-Level Domain (TLD) -> Domain -> Subdomain\n"
            "  .        .com / .org / .in       google     www\n\n"
            "DNS Resolution process:\n"
            "  1. Browser checks local cache.\n"
            "  2. Query sent to Recursive Resolver (ISP's DNS server).\n"
            "  3. Resolver queries Root Server.\n"
            "  4. Root refers to TLD server (.com).\n"
            "  5. TLD server refers to Authoritative Name Server.\n"
            "  6. Authoritative server returns IP address.\n"
            "  7. Browser connects to that IP.\n\n"
            "DNS records:\n"
            "  A     - hostname to IPv4 address\n"
            "  AAAA  - hostname to IPv6 address\n"
            "  MX    - mail server\n"
            "  CNAME - alias to another domain",
        ],
    },

    # ── WWW and URL ───────────────────────────────────────────────
    {
        "patterns": [
            r"\bwww\b",
            r"\bworld\s+wide\s+web\b",
            r"\burl\b",
            r"\buniform\s+resource\s+locator\b",
            r"\bwhat\s+is\s+url\b",
            r"\boverview\s+of\s+www\b",
        ],
        "responses": [
            "OVERVIEW OF WWW AND URL\n\n"
            "WWW (World Wide Web):\n"
            "  A system of interlinked hypertext documents accessed\n"
            "  via the Internet using a web browser.\n"
            "  Created by Tim Berners-Lee in 1989.\n"
            "  Based on three technologies:\n"
            "    HTML - content and structure\n"
            "    URL  - address of each resource\n"
            "    HTTP - protocol to retrieve resources\n\n"
            "URL (Uniform Resource Locator):\n"
            "  The address of a resource on the Web.\n\n"
            "  Structure:\n"
            "  scheme://host:port/path?query#fragment\n\n"
            "  Example: https://www.example.com:443/page?id=5#section\n"
            "    scheme  = https\n"
            "    host    = www.example.com\n"
            "    port    = 443 (default for HTTPS)\n"
            "    path    = /page\n"
            "    query   = id=5\n"
            "    fragment= section (anchor in page)\n\n"
            "URN = Uniform Resource Name (name only, not location).\n"
            "URI = Uniform Resource Identifier (umbrella term: URL+URN).",
        ],
    },

    # ── Email Architecture ────────────────────────────────────────
    {
        "patterns": [
            r"\bemail\s+architecture\b",
            r"\bemail\s+protocol(s)?\b",
            r"\bsmtp\b",
            r"\bimap\b",
            r"\bpop3?\b",
            r"\bwhat\s+is\s+smtp\b",
        ],
        "responses": [
            "EMAIL ARCHITECTURE\n\n"
            "Components of an email system:\n"
            "  MUA (Mail User Agent)    - email client (Outlook, Gmail)\n"
            "  MTA (Mail Transfer Agent)- email server (sends/receives mail)\n"
            "  MAA (Mail Access Agent)  - retrieves mail from server\n\n"
            "Email sending (SMTP):\n"
            "  SMTP (Simple Mail Transfer Protocol):\n"
            "    Port 25 (server-to-server), 587 (client-to-server).\n"
            "    Used to send emails from client to mail server,\n"
            "    and between mail servers.\n\n"
            "Email receiving:\n"
            "  POP3 (Post Office Protocol v3):\n"
            "    Port 110. Downloads emails to local device.\n"
            "    Deletes from server by default. Offline access.\n\n"
            "  IMAP (Internet Message Access Protocol):\n"
            "    Port 143. Emails remain on the server.\n"
            "    Sync across multiple devices.\n"
            "    Better for modern multi-device usage.\n\n"
            "Email journey:\n"
            "  Sender -> SMTP -> Sender's server -> SMTP ->\n"
            "  Receiver's server -> POP3/IMAP -> Receiver",
        ],
    },

    # ── HTTP Protocol ─────────────────────────────────────────────
    {
        "patterns": [
            r"\bhttp\s+protocol\b",
            r"\bwhat\s+is\s+http\b",
            r"\bhypertext\s+transfer\s+protocol\b",
            r"\bhttp\s+vs\s+https\b",
            r"\bhttp\s+method(s)?\b",
            r"\bhttp\s+request\s+(and\s+)?response\b",
        ],
        "responses": [
            "HTTP (HyperText Transfer Protocol)\n"
            "HTTP is the foundation of data communication on the Web.\n"
            "It defines how messages are formatted and transmitted.\n\n"
            "Characteristics:\n"
            "  Stateless: each request is independent.\n"
            "  Client-server model: browser (client) requests,\n"
            "  web server responds.\n"
            "  Uses TCP (port 80) as underlying transport.\n\n"
            "HTTP Methods:\n"
            "  GET     - retrieve a resource\n"
            "  POST    - submit data to server\n"
            "  PUT     - update a resource\n"
            "  DELETE  - delete a resource\n"
            "  HEAD    - get headers only\n\n"
            "HTTP Response Codes:\n"
            "  2xx - Success (200 OK, 201 Created)\n"
            "  3xx - Redirection (301 Moved, 304 Not Modified)\n"
            "  4xx - Client Error (400 Bad Request, 404 Not Found)\n"
            "  5xx - Server Error (500 Internal Server Error)\n\n"
            "HTTPS:\n"
            "  HTTP + SSL/TLS encryption.\n"
            "  Port 443. Ensures privacy and integrity.",
        ],
    },

    # ── Computer Networks general catch-all ───────────────────────
    {
        "patterns": [
            r"\bcomputer\s+network(s)?\s+syllabus\b",
            r"\bcomputer\s+network(s)?\s+topics\b",
            r"\bcomputer\s+network(s)?\b",
        ],
        "responses": [
            "COMPUTER NETWORK TOPICS I KNOW\n"
            "  Unit 1 - Introduction: Data Communication, Definition of\n"
            "           Network, Types (LAN/MAN/WAN), Topologies,\n"
            "           Network Protocol, Layered Architecture,\n"
            "           OSI Model, TCP/IP Suite\n"
            "  Unit 2 - Physical Layer: Analog & Digital Signals,\n"
            "           Bandwidth, Max Data Rate, Line Encoding,\n"
            "           Transmission Modes, Modulation (ASK/FSK/PSK/QAM),\n"
            "           Multiplexing (FDM/TDM), Guided & Unguided Media,\n"
            "           Switching (Circuit/Packet/Datagram/Virtual Circuit)\n"
            "  Unit 3 - Data Link Layer: Framing, Error Detection (CRC,\n"
            "           Parity, Checksum), Error Correction (Hamming),\n"
            "           Flow Control (Stop-and-Wait, Go-Back-N, PPP)\n"
            "  Unit 4 - Multiple Access: ALOHA, CSMA/CD, Ethernet,\n"
            "           Repeaters, Hubs, Switches, Bridges, Routers\n"
            "  Unit 5 - Network Layer: Connection-oriented vs\n"
            "           Connectionless, Routing Algorithms, IP Protocol,\n"
            "           IP Addresses, ARP, RARP\n"
            "  Unit 6 - Transport Layer: TCP vs UDP, Three-way Handshake,\n"
            "           TCP Connection Release\n"
            "  Unit 7 - Application Layer: DNS, WWW, URL,\n"
            "           Email Architecture (SMTP/POP3/IMAP), HTTP\n"
            "Ask me about any topic!",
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