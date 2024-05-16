from enum import Enum


class ErrorType(Enum):
    ExtraFloatPoint = 0
    FloatIntException = 1
    UnexpectedToken = 2
    UnhandledException = 3
    ParserExprException = 4
    ParserTermException = 5
    ParserPowerException = 6
    ParserFactorException = 7
    ParserUSubtException = 8
    ParserEOFException = 9


class Tokens(Enum):
    NUM = 'NUM'
    FLOAT = 'FLOAT'
    ADD = 'ADD'
    USUB = 'USUB'
    MULT = 'MULT'
    EOF = 'EOF'
    LPAR = 'LPAR'
    RPAR = 'RPAR'
    POW = 'POW'


class Token:
    def __init__(self, token_type, value=None):
        self.tt = token_type
        self.v = value

    def __repr__(self):
        return f'({self.tt.value}, {self.v})' if self.v is not None else f'({self.tt.value})'


if __name__ == "__main__":
    tok = Token(Tokens.ADD)
    print(tok)