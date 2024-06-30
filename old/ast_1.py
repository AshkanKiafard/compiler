from tokens import Tokens


class Node:
    def __init__(self, type: Tokens, value: str, left_child=None, right_child=None):
        self.value = value
        self.type = type
        self.left_child = left_child
        self.right_child = right_child

    def get(self):
        match self.type:
            case Tokens.NUM:
                return int(self.value)
            case Tokens.FLOAT:
                return float(self.value)
            case Tokens.ADD:
                return self.left_child.get() + self.right_child.get()
            case Tokens.USUB:
                return -self.left_child.get()
            case Tokens.MULT:
                return self.left_child.get() * self.right_child.get()
            case Tokens.POW:
                return self.left_child.get() ** self.right_child.get()

    # parent = 1 link, parent = 0 recht
    def pretty_print(self, special_char="", count=0, orig_parent=1, parent_type="root", kind_type="root"):
        pstr = ""
        if self.left_child is None and self.right_child is None and orig_parent and count > 1:
            # pstr += "│"
            pstr += ""

        pstr += "".join(["  " * (count - 1)])

        pstr += special_char

        if self.type in [Tokens.NUM, Tokens.FLOAT]:
            pstr += str(self.value)
        else:
            pstr += str(self.type)
            pstr += "\n"
            if self.left_child is not None:
                parent = 1 if special_char != "└ " else 0
                parent *= orig_parent
                special_char_for_child = "├ " if self.right_child is not None else "└ "
                if kind_type == "recht":
                    count += 1

                # if special_char == "└ ":
                #     special_char_for_child = special_char_for_child

                left_child_str = self.left_child.pretty_print(special_char_for_child, count + 1, parent, kind_type, "link")
                if self.type != Tokens.USUB:
                    left_child_str = ("".join(["│" + line + "\n" for line in left_child_str.splitlines()])[1:]
                                      .replace("  ", "")
                                      .replace("│", "│  "))

                pstr += left_child_str

            if self.right_child is not None:
                parent = 1 if special_char != "└ " else 0
                parent *= orig_parent
                special_char_for_child = "└ "
                # if special_char == "└ ":
                #     special_char_for_child = special_char_for_child

                right_child_str = self.right_child.pretty_print(special_char_for_child, count + 1, parent, kind_type, "recht")
                pstr += right_child_str

        pstr += "\n"
        if special_char == "└ " and orig_parent and self.left_child is None and self.right_child is None:
            # pstr += "│"
            pstr += ""
        return pstr

    def __str__(self):
        if self.value == None:
            return f'Node({self.type.name}({self.left_child}, {self.right_child}))'
        return f'Node({self.type.name}({self.value})'


class AstTree:
    def __init__(self, root: Node):
        self.root = root

    def get(self):
        return self.root.get()

    def __str__(self):
        # return str(self.root)
        return self.root.pretty_print()


if __name__ == "__main__":
    num5 = Node(Tokens.NUM, '5')
    num3 = Node(Tokens.NUM, '3')
    # 5 + 3 * 5**3
    add = Node(Tokens.ADD, None, num5, Node(Tokens.MULT, None, num3, Node(Tokens.POW, None, num5, num3)))

    ast = AstTree(add)

    print(ast)