from typing import NewType

TokenType = NewType("NewType", str)



"""
All the different types of tokens for our   `purrlang` programing language 

"""

#special characters
ILLEGAL = "ILLEGAL"
EOF = "EOF"

#IDENTIFIERS
IDENT = "IDENT"
INT = "INT"



#OPERATORS
ASSIGN = "="
PLUS = "+"

#PUNCTUATIONS
SEMI_COLON = ";"
COMMA = ","

LPAREN = "("
RPAREN = ")"
LBRACE = "{"
RBRACE = "}"

#KEYWORDS
LET = "LET"
FUNCTION = "FUNCTION"
BLOCK = "BLOCK"






class Token:
    def __init__(self, tokenType:TokenType, literal:str):
       
        """
        Token Definition.

        Args:
            tokenType: This refers the type of the token, eg string.
            
            literal: This contains the actual value of the token.  
        """
        self.type : TokenType = tokenType
        self.literal : str  = literal


