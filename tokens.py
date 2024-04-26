NUM = 'NUM'
FLOAT = 'FLOAT'
ADD = 'ADD'
USUB = 'USUB'
MULT = 'MULT'
EOF = 'EOF'
LPAR = 'LPAR'
RPAR = 'RPAR'

class Token:
    def __init__(self, token_type, value=None):
        self.tt = token_type
        self.v = value

    def __repr__(self):
        return f'({self.tt}, {self.v})' if self.v is not None else f'({self.tt})'

if __name__ == "__main__":
    tok = Token(ADD)
    print(tok)