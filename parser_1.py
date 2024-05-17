import inspect
import sys

from ast_1 import *
from tokens import *
import lexer

class ParserError(Exception):
    """
    Error class for representing parsing failures.
    """
    def __init__(self, input: list, pos=0, token: Token = Token(Tokens.EOF, None)):
        if token.tt is Tokens.EOF:
            pos -= 1
            token = input[pos]

        rule: str
        error_type: ErrorType
        match token.tt:
            case Tokens.ADD:
                error_type = ErrorType.ParserExprException
                rule = "expr -> term (ADD) expr | expr"
            case Tokens.MULT:
                error_type = ErrorType.ParserTermException
                rule = "term -> power (MULT) term | power"
            case Tokens.POW:
                error_type = ErrorType.ParserPowerException
                rule = "power -> factor (POW) power | factor"
            case Tokens.USUB:
                error_type = ErrorType.ParserFactorException
                rule = "factor -> (USUB) subt | subt"
            case Tokens.NUM | Tokens.FLOAT:
                error_type = ErrorType.ParserUSubtException
                rule = "subt -> (NUM, <value>) | (FLOAT, <value>) | (LPAR) expr (RPAR)"
            case _:
                error_type = ErrorType.ParserEOFException
                rule = "not found!"

        print(
            "\033[91m" +
            f"  ParserError.{error_type.name}: Input cannot be properly parsed!\n" +
            f"  Token {token} at position {pos} is not parsable or has broken semantic.\n\n" +
            f"  Appropriate grammar rule is {rule}"
            "\033[0m"
        )

        sys.exit(1)
class Parser:
    def __init__(self, input: list[Token]):
        self.input = input
        self.current_pos = 0
        self.current_token : Token = self.input[self.current_pos]
        # (pos, Function) : tree
        self.memo = {}

    ###############################
    ## Parser Control
    ###############################

    def read_tok(self):
        self.current_pos += 1
        self.current_token = self.input[self.current_pos]

    def reset_pos(self, pos: int):
        self.current_pos = pos
        self.current_token = self.input[self.current_pos]

    def expect(self, tt) -> bool:
        if self.current_token.tt.value == tt:
            self.read_tok()
            return True
        return False 

    ###############################
    ## Grammer
    ###############################


    def expr(self):
        func = inspect.stack()[0].function
        pos = self.current_pos
        if (pos, func) in self.memo:
            self.current_pos += self.memo[pos, func][1]
            self.current_token = self.input[self.current_pos]
            return self.memo[(pos, func)][0]

        if (l := self.term()) and self.expect("ADD") and (r := self.expr()):
            self.memo[(pos, func)] = [Node(Tokens.ADD, None, l, r), self.current_pos - pos]
            return Node(Tokens.ADD, None, l, r)
        self.reset_pos(pos)

        if (term := self.term()):
            self.memo[(pos, func)] = [term, self.current_pos - pos]
            return term
        
        self.reset_pos(pos)
        raise ParserError(self.input, self.current_pos, self.current_token)

    def term(self):
        func = inspect.stack()[0].function
        pos = self.current_pos
        if (pos, func) in self.memo:
            self.current_pos += self.memo[pos, func][1]
            self.current_token = self.input[self.current_pos]
            return self.memo[(pos, func)][0]

        if (l := self.power()) and self.expect("MULT") and (r := self.term()):
            self.memo[(pos, func)] = [Node(Tokens.MULT, None, l, r), self.current_pos - pos]
            return Node(Tokens.MULT, None, l, r)
        self.reset_pos(pos)

        if power:= self.power():
            self.memo[(pos, func)] = [power, self.current_pos - pos]
            return power
        
        self.reset_pos(pos)
        raise ParserError(self.input, self.current_pos, self.current_token)

    def power(self):
        func = inspect.stack()[0].function
        pos = self.current_pos
        if (pos, func) in self.memo:
            self.current_pos += self.memo[pos, func][1]
            self.current_token = self.input[self.current_pos]
            return self.memo[(pos, func)][0]

        if (l := self.factor()) and self.expect("POW") and (r := self.power()):
            self.memo[(pos, func)] = [Node(Tokens.POW, None, l, r), self.current_pos - pos]
            return Node(Tokens.POW, None, l, r)
        self.reset_pos(pos)

        if (factor := self.factor()):
            self.memo[(pos, func)] = [factor, self.current_pos - pos]
            return factor
        
        self.reset_pos(pos)
        raise ParserError(self.input, self.current_pos, self.current_token)

    def factor(self):
        func = inspect.stack()[0].function
        pos = self.current_pos
        if (pos, func) in self.memo:
            self.current_pos += self.memo[pos, func][1]
            self.current_token = self.input[self.current_pos]
            return self.memo[(pos, func)][0]

        if self.expect("USUB") and (l := self.usubt()):
            self.memo[(pos, func)] = [Node(Tokens.USUB, None, l, None), self.current_pos - pos]
            return Node(Tokens.USUB, None, l, None)
        self.reset_pos(pos)

        if usubt := self.usubt():
            self.memo[(pos, func)] = [usubt, self.current_pos - pos]
            return usubt

        self.reset_pos(pos)
        raise ParserError(self.input, self.current_pos, self.current_token)

    def usubt(self):
        func = inspect.stack()[0].function
        pos = self.current_pos
        if (pos, func) in self.memo:
            self.current_pos += self.memo[pos, func][1]
            self.current_token = self.input[self.current_pos]
            return self.memo[(pos, func)][0]

        if self.expect("NUM"):
            self.memo[(pos, func)] = [Node(Tokens.NUM, self.input[pos].v, None, None), self.current_pos - pos]
            return Node(Tokens.NUM, self.input[pos].v, None, None)
        
        self.reset_pos(pos)

        if self.expect("FLOAT"):
            self.memo[(pos, func)] = [Node(Tokens.FLOAT, self.input[pos].v, None, None), self.current_pos - pos]
            return Node(Tokens.FLOAT, self.input[pos].v, None, None)
        
        self.reset_pos(pos)

        if self.expect("LPAR") and (exp :=  self.expr()) and self.expect("RPAR"):
            self.memo[(pos, func)] = [exp, self.current_pos - pos]
            return exp
        
        self.reset_pos(pos)
        raise ParserError(self.input, self.current_pos, self.current_token)

    def parse(self):
        exp = self.expr()
        if exp and self.current_token.tt.value == "EOF":
            return AstTree(exp)
        raise ParserError(self.input, self.current_pos, self.current_token)

if __name__ == '__main__':
    # (2*2 + -(3(5 + -4)**10)*11)*10**2 +- 2
    lexer = lexer.Lexer("2 2")
    input = lexer.lex()
    print(input)
    parser = Parser(input)
    print(parser.parse())