from lexer import Lexer, TokenType

class JSONParseError(Exception):
    pass

class Parser:
    def __init__(self, text):
        self.lexer = Lexer(text)
        self.current_token = self.lexer.get_next_token()

    def eat(self, token_type):
        if self.current_token.type == token_type:
            self.current_token = self.lexer.get_next_token()
        else:
            raise JSONParseError(
                f"Esperado {token_type}, mas veio {self.current_token.type}"
            )
        
    def parse(self):
        result = self.parse_value()
        if self.current_token.type != TokenType.EOF:
            raise JSONParseError("Conteúdo extra após JSON válido")
        return result
    

    def parse_value(self):
        token = self.current_token

        if token.type == TokenType.LBRACE:
            return self.parse_object()

        if token.type == TokenType.LBRACKET:
            return self.parse_array()

        if token.type == TokenType.STRING:
            self.eat(TokenType.STRING)
            return token.value

        if token.type == TokenType.NUMBER:
            self.eat(TokenType.NUMBER)
            return token.value

        if token.type == TokenType.TRUE:
            self.eat(TokenType.TRUE)
            return True

        if token.type == TokenType.FALSE:
            self.eat(TokenType.FALSE)
            return False

        if token.type == TokenType.NULL:
            self.eat(TokenType.NULL)
            return None

        raise JSONParseError(f"Valor inesperado: {token.type}")
    
    def parse_object(self):
        obj = {}

        self.eat(TokenType.LBRACE)

        if self.current_token.type == TokenType.RBRACE:
            self.eat(TokenType.RBRACE)
            return obj

        while True:
            if self.current_token.type != TokenType.STRING:
                raise JSONParseError("Chave do objeto deve ser string")

            key = self.current_token.value
            self.eat(TokenType.STRING)

            self.eat(TokenType.COLON)

            value = self.parse_value()
            obj[key] = value

            if self.current_token.type == TokenType.COMMA:
                self.eat(TokenType.COMMA)
            else:
                break

        self.eat(TokenType.RBRACE)

        return obj
    
    def parse_array(self):
        array = []

        self.eat(TokenType.LBRACKET)

        if self.current_token.type == TokenType.RBRACKET:
            self.eat(TokenType.RBRACKET)
            return array

        while True:
            value = self.parse_value()
            array.append(value)

            if self.current_token.type == TokenType.COMMA:
                self.eat(TokenType.COMMA)
            else:
                break

        self.eat(TokenType.RBRACKET)

        return array