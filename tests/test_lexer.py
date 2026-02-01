from purrlang.token import Token
from purrlang.token import *
from purrlang.lexer import Lexer


def test_next_token():
    """
    Test the next token function

    """
    sample_input = "+=(){},;"
    
    tests_array = [
            Token(PLUS, "+"),
            Token(ASSIGN, "="),
            Token(LPAREN, "("),
            Token(RPAREN, ")"),
            Token(LBRACE, "{"),
            Token(RBRACE, "}"),
            Token(COMMA, ","),
            Token(SEMI_COLON, ";"),
            
            ]
    

    l = Lexer(sample_input)

    for token in tests_array:
        tok = l.NextToken()

        assert tok.type == token.type
        assert tok.literal == token.literal
