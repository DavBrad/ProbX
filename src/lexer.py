from dataclasses import dataclass
from enum import Enum, auto
from typing import Any

class TokenType(Enum):
      #Literals
    NUMBER = auto()
    IDENT  = auto()
      #Operators
    PLUS   = auto()
    MINUS  = auto()
    RPARAN = auto()
    LPARAN = auto()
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
        'model': TokenType.MODEL,
        'observe': TokenType.OBSERVE,
        'return': TokenType.RETURN

    }
@dataclass
#Essentially identifies each lexeme and identifies what type of token it is and where it is.
class Token:
    type : TokenType  # what type of tken it is
    value: Any        # the actual text of value that was matched
    line : int        # which line of source code this token was found on. starts at 1
    col  : int        # which column of source code this token was found on. starts at 1

    def __repr__(self):
        return f"Token({self.type.name}, {self.value!r}, {self.line}:{self.col})"
    
