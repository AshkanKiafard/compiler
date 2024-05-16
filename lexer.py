import sys
from tokens import *
from regex import *


class LexerError(Exception):
    """
    Error class for representing various lexer errors.
    """
    def __init__(self, field=0, input="", error_type: ErrorType = ErrorType.UnhandledException):
        field += input[:field].count("\t") * 3
        input = input.replace("\t", "    ")
        pointer = ("-" * len(input))
        pointer = pointer[:field] + '^' + pointer[field + 1:]

        match error_type:
            case ErrorType.ExtraFloatPoint:
                expected = "Float contains more that one floating point!\n" + \
                           "Expected '(1,...,9)' or ' '"
            case ErrorType.FloatIntException:
                expected = "Float or Int has either leading or trailing zero(s)!\n" + \
                           "Expected '(1,...,9)' or ' '"
            case ErrorType.UnexpectedToken:
                expected = "Expected '*', '+', '-', '(', ')', ' ' or '(1,...,9)'"
            case _:
                expected = "I have no idea what's happening!"

        print(
            "\033[91m" +
            "  LexerError:\n" +
            f"\n    {input}\n" +
            f"    {pointer}\n\n" +
            f"  Unexpected\\unreadable symbol at field {field}!\n" +
            f"  {expected}" +
            "\033[0m"
        )

        sys.exit(1)


class Lexer:
    def __init__(self, input: str):
        self.tape = input
        self.pos = 0
        self.current_sym = self.tape[self.pos]

    def move(self):
        """Moves the head one position and updates the class attributes"""

        if self.pos < len(self.tape) - 1:
            self.pos += 1
            self.current_sym = self.tape[self.pos]
        else:
            self.current_sym = None

    ###############################
    ## Token implementation
    ###############################

    def num(self):
        """
        Matches (maxmatch) Num-Tokens.
        """
        value = ''
        float = False
        num_type = Tokens.NUM

        while self.current_sym != None and (self.current_sym.isdigit() or self.current_sym == '.'):
            if self.current_sym == '.' and not float:
                float = True
                num_type = Tokens.FLOAT
            elif self.current_sym == '.' and float:
                raise LexerError(self.pos, self.tape, ErrorType.ExtraFloatPoint)
            value += self.current_sym
            self.move()

        if num_type == Tokens.FLOAT:
            if not match_float_literal(value):
                if len(value) > 2:
                    if value[0] == '0' and value[1] != '.':
                        self.pos -= len(value) - 1
                raise LexerError(self.pos, self.tape, ErrorType.FloatIntException)
        else:
            if not match_integer_literal(value):
                raise LexerError(self.pos, self.tape, ErrorType.FloatIntException)

        return Token(num_type, value)

    def mult(self):
        """ Lookahead of 1 to decide whether to lex a MULT or a POW token """
        token_type = Tokens.MULT
        
        if self.pos < len(self.tape) - 1:
            next_symbol = self.tape[self.pos + 1]
            if next_symbol == "*":
                token_type = Tokens.POW
                self.move()

        return Token(token_type)

    ###############################
    ## Lexer control
    ###############################

    def lex(self) -> list:
        """
        Scans the input and returns a list of Tokens.
        """

        token_list = []

        while self.current_sym != None:
            match self.current_sym:
                case '0' | '1' | '2' | '3' | '4' | '5' | '6' | '7' | '8' | '9':
                    token_list.append(self.num())
                case '+':
                    token_list.append(Token(Tokens.ADD))
                    self.move()
                case '-':
                    token_list.append(Token(Tokens.USUB))
                    self.move()
                case '*':
                    token_list.append(self.mult())
                    self.move()
                case '(':
                    token_list.append(Token(Tokens.LPAR))
                    self.move()
                case ')':
                    token_list.append(Token(Tokens.RPAR))
                    self.move()
                case ' ' | '\t':
                    self.move()
                case _:
                    raise LexerError(self.pos, self.tape, ErrorType.UnexpectedToken)

        token_list.append(Token(Tokens.EOF))
        return token_list

if __name__ == "__main__":
    try:
        print(Lexer('33**2').lex())
    except LexerError as e:
        print(e)
