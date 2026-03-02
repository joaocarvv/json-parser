class TokenType:
    LBRACE = "LBRACE"
    RBRACE = "RBRACE"
    LBRACKET = "LBRACKET"
    RBRACKET = "RBRACKET"
    COLON = "COLON"
    COMMA = "COMMA"
    STRING = "STRING"
    NUMBER = "NUMBER"
    TRUE = "TRUE"
    FALSE = "FALSE"
    NULL = "NULL"
    EOF = "EOF"


class Token:
    def __init__(self, type_, value=None):
        self.type = type_
        self.value = value

    def __repr__(self):
        return f"Token({self.type}, {self.value})"
    

class Lexer:
    def __init__(self, text):
        self.text = text
        self.pos = 0
        self.current_char = text[0] if text else None

    def advance(self):
        self.pos += 1
        if self.pos < len(self.text):
            self.current_char = self.text[self.pos]
        else:
            self.current_char = None
    
    def skip_whitespace(self):
        while self.current_char is not None and self.current_char.isspace():
            self.advance()
    
    def string(self):
        result = ""
        self.advance()

        while self.current_char is not None and self.current_char != '"':
            result += self.current_char
            self.advance()

        self.advance()
        return Token(TokenType.STRING, result)
    
    def number(self):
        result = ""

        while self.current_char is not None and (
            self.current_char.isdigit() or self.current_char == "."
        ):
            result += self.current_char
            self.advance()

        if "." in result:
            return Token(TokenType.NUMBER, float(result))
        else:
            return Token(TokenType.NUMBER, int(result))
        
    def identifier(self):
        result = ""

        while self.current_char is not None and self.current_char.isalpha():
            result += self.current_char
            self.advance()

        if result == "true":
            return Token(TokenType.TRUE, True)
        elif result == "false":
            return Token(TokenType.FALSE, False)
        elif result == "null":
            return Token(TokenType.NULL, None)
        else:
            raise Exception(f"Valor inválido: {result}")
        

    def get_next_token(self):
        while self.current_char is not None:

            if self.current_char.isspace():
                self.skip_whitespace()
                continue

            if self.current_char == "{":
                self.advance()
                return Token(TokenType.LBRACE)

            if self.current_char == "}":
                self.advance()
                return Token(TokenType.RBRACE)

            if self.current_char == "[":
                self.advance()
                return Token(TokenType.LBRACKET)

            if self.current_char == "]":
                self.advance()
                return Token(TokenType.RBRACKET)

            if self.current_char == ":":
                self.advance()
                return Token(TokenType.COLON)

            if self.current_char == ",":
                self.advance()
                return Token(TokenType.COMMA)

            if self.current_char == '"':
                return self.string()

            if self.current_char.isdigit():
                return self.number()

            if self.current_char.isalpha():
                return self.identifier()

            raise Exception(f"Caractere inválido: {self.current_char}")

        return Token(TokenType.EOF)