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
from datetime import datetime

app = Flask(__name__)


# ═══════════════════════════════════════════════════════════════════
#  RULE BASE
#  Each rule has a list of regex patterns and possible responses.
#  The engine tries every pattern in order and returns a random
#  response from the first matching rule.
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
            "Ask me about Python, DBMS, OS, Computer Networks, or Compiler Design!",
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
                     r"\bdesign\s+of\s+code\s+gen\b",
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
                     r"\boptim(ization|isation)\s+of\s+basic\s+block(s)?\b",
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
            "  x = x + 0             -> eliminate identity operation\n"
            "  Replace slow ops with faster equivalents\n\n"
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
            "  Python           - syntax, OOP, data structures, functions\n"
            "  DBMS             - SQL, normalization, transactions, keys\n"
            "  Operating Systems- scheduling, memory, deadlock\n"
            "  Computer Networks- OSI, TCP/IP, DNS, HTTP\n"
            "  Compiler Design  - phases, lexing, parsing, SDT, code gen\n\n"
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
            "Group Members       : Mahmadul Hussain, Jalal Hoque,\n"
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
#  CORE ENGINE  (unchanged from original)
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
        "Computer Networks, and Compiler Design.\n"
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
    # debug=True only for local development
    # On Render / production, gunicorn calls app directly
    app.run(host="0.0.0.0", port=port, debug=True)