from tokens import *
from regex import *


class LexerError(Exception):
    def __init__(self, field=0, input="", error_type=EOF):
        field += input.count("\t") * 3
        input = input.replace("\t", "    ")
        pointer = ("-" * len(input))
        pointer = pointer[:field] + '^' + pointer[field + 1:]
        expected = ""

        match error_type:
            case 'NUM' | 'FLOAT':
                expected = "Expected '(1,...,9)' or ' '."
            case _:
                expected = "Expected '*', '+', '-', (', ')' or ' '."

        super().__init__((
                f"\n\t\t{input}\n" +
                f"\t\t{pointer}\n" +
                f"\tInappropriate\\unreadable symbol at field {field}!\n" +
                f"\t{expected}"))

class Lexer:
    def __init__(self, input:str):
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
        """Matches (maxmatch) Num-Tokens"""
        value = ''
        float = False
        num_type = NUM
        while self.current_sym != None and (self.current_sym.isdigit() or self.current_sym == '.'):
            if self.current_sym == '.' and not float:
                float = True
                num_type = FLOAT
            elif self.current_sym == '.' and float:
                raise LexerError(self.pos, self.tape, NUM)
            value += self.current_sym
            self.move()

        if num_type == FLOAT:
            if not match_float_literal(value):
                raise LexerError(self.pos, self.tape, NUM)
        else:
            if not match_integer_literal(value):
                raise LexerError(self.pos, self.tape, NUM)

        return Token(num_type, value)

    ###############################
    ## Lexer control
    ###############################

    def lex(self) -> list:
        """Scans the input and returns a list of Tokens"""

        token_list = []

        while self.current_sym != None:
            match self.current_sym:
                case '0'|'1'|'2'|'3'|'4'|'5'|'6'|'7'|'8'|'9':
                    token_list.append(self.num())
                case '+':
                    token_list.append(Token(ADD))
                    self.move()
                case '-':
                    token_list.append(Token(USUB))
                    self.move()
                case '*':
                    token_list.append(Token(MULT))
                    self.move()
                case '(':
                    token_list.append(Token(LPAR))
                    self.move()
                case ')':
                    token_list.append(Token(RPAR))
                    self.move()
                case ' ' | '\t':
                    self.move()
                case _:
                    raise LexerError(self.pos, self.tape, EOF)

        token_list.append(Token(EOF))
        return token_list

if __name__ == "__main__":
    try:
        print(Lexer('(-23 +16 \t\t\t\t\t )*-\t\t4399999.55.5').lex())
    except SyntaxError as e:
        print(e)