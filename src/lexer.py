from dataclasses import dataclass
from enum import Enum, auto
from typing import Any
import re

class TokenType(Enum):
      #Literals
    NUMBER = auto()
    IDENT  = auto()
      #Operators
    PLUS   = auto()
    MINUS  = auto()
    RPAREN = auto()
    LPAREN = auto()
    TILDE  = auto()
    PIPE   = auto()
    STAR   = auto()
    COMMA  = auto()
    COLON  = auto()
    SLASH  = auto()
    ASSIGN = auto()
      #Keywods
    RETURN  = auto()
    OBSERVE = auto()
    MODEL   = auto()
      #Structure
    NEWLINE = auto()
    INDENT  = auto()
    DEDENT  = auto()
    EOF     = auto()

KEYWORDS = {
      'model'  : TokenType.MODEL,
      'observe': TokenType.OBSERVE,
      'return' : TokenType.RETURN

  }
TOKEN_PATTERNS = [
        
        (r'[ \t]+',       None),
    
          # Comments
        (r'#[^\n]*',      None),
        
          # Multi-char operators FIRST — order matters
        (r':=',           TokenType.ASSIGN),
        
          # Single char operators
        (r'~',            TokenType.TILDE),
        (r'\|',           TokenType.PIPE),
        (r'\(',           TokenType.LPAREN),
        (r'\)',           TokenType.RPAREN),
        (r',',            TokenType.COMMA),
        (r'\+',           TokenType.PLUS),
        (r'-',            TokenType.MINUS),
        (r'\*',           TokenType.STAR),
        (r'/',            TokenType.SLASH),
        (r':',            TokenType.COLON),
        (r'\n',           TokenType.NEWLINE),
        
          # Floats before ints — so 3.14 doesn't tokenize as 3 then .14
        (r'\d+\.\d+',     TokenType.NUMBER),
        (r'\d+',          TokenType.NUMBER),
        
          # Identifiers and keywords
        (r'[a-zA-Z_]\w*', TokenType.IDENT),

    ]
@dataclass
#Essentially identifies each lexeme and identifies what type of token it is and where it is.
class Token:
    type : TokenType  # what type of token it is
    value: Any        # the actual text of value that was matched
    line : int        # which line of source code this token was found on. starts at 1
    col  : int        # which column of source code this token was found on. starts at 1

    def __repr__(self):
        return f"Token({self.type.name}, {self.value!r}, {self.line}:{self.col})"

class Lexer:
    def __init__(self, text):
        self.text = text
        self.pos = -1
        self.current_char = None
        self.advance()

    def advance(self):
        self.pos += 1
        self.current_char = self.text[pos] if self.pos < len(self.text) else None

    def make_tokens
  
        
