import re

### Beispiel ###

def match_aaba(input: str):
  if re.fullmatch(r"a[ab]*a", input) is not None:
    return True
  else:
    return False

### Aufgabe 1a ###

def match_identifier(input: str):
  if re.fullmatch(r"[a-zA-Z][a-zA-Z_0-9]*", input) is not None:
    return True
  else:
    return False

### Aufgabe 1b ###

def match_float_literal(input: str):
  if re.fullmatch(r"^((([1-9][0-9]*)|0)\.)(([0-9]*[1-9]$)|0$)", input) is not None:
    return True
  else:
    return False

def match_integer_literal(input: str):
  if re.fullmatch(r"0|[1-9][0-9]*", input) is not None:
    return True
  else:
    return False

### Aufgabe 1c ###

def match_comment(input: str):
  if re.fullmatch(r"/[*]([^/]|[*][^/]|[^*]/)*[*]/", input) is not None:
    return True
  else:
    return False

if __name__ == "__main__":
    print(match_float_literal("3240.00"))
    print(match_comment("/**/*/"))
