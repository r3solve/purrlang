from purrlang.token import *
from purrlang.token import Token, TokenType

class Lexer:
    """
    This class is the blueprint lexer objects responsible for 
    Args 
        raw_input : This is the input string for interpretation.

    """

    def __init__(self, raw_input:str) -> None:
        """
        The constructor method here sets up pretty much everything for us.
        """

        self.raw_input = raw_input
        self.position = 0
        self.read_position = 0
        self.char = None
        self.__readChar()


    def __readChar(self) -> None:

        """
        This helper function helps read the next charter in the input.
        The readpostion  peaks at the next charracter making sure that in exists.
        """

        if self.read_position >= len(self.raw_input):
            self.char = None # EOF
        else:
            self.char = self.raw_input[self.read_position]

        self.position = self.read_position

        self.read_position += 1


    def New(self, raw_input:str) -> "Lexer":
        """
        The class returns a new lexer instance.
        """
        return Lexer(raw_input)


    def NextToken(self):

        tok = None

        match self.char :
            case '=':
                tok = self.new_token(ASSIGN, self.char)
            case "+":
                tok = self.new_token(PLUS, self.char)

            case "(":
                tok = self.new_token(LPAREN, self.char)

            case ")":
                tok = self.new_token(RPAREN, self.char)

            case "{":
                tok = self.new_token(LBRACE, self.char)

            case "}":
                tok = self.new_token(RBRACE, self.char)

            case ";":
                tok = self.new_token(SEMI_COLON, self.char)

            case ",":
                tok = self.new_token(COMMA, self.char)
        
            case None:
                tok = self.new_token(EOF, "")
            
            case _:
                tok = self.new_token(ILLEGAL, self.char)


        self.__readChar()
        return tok

    def new_token(self, tokenType:TokenType, char:str) -> Token:
        return Token(tokenType, char)
