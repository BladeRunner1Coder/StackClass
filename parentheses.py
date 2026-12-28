from Stack import Stack


def is_balanced_parentheses(s: str):
    if len(s) == 0:
        print("Строка пустая!")
    else:
        balanced_parentheses = {'(': ')', '[': ']', '{': '}'}
        stack = Stack(s)
        stack_check = Stack()
        while stack.size() > 0:
            parentheses = stack.pop()
            if parentheses in ")]}":
                stack_check.push(parentheses)
            elif parentheses in "([{":
                if stack_check.size() == 0:
                    print("Несбалансированно")
                    break
                elif stack_check.pop() != balanced_parentheses[parentheses]:
                    print("Несбалансированно")
                    break
        else:
            if stack_check.is_empty():
                print("Сбалансированно")
            else:
                print("Несбалансированно")


if __name__ == '__main__':
    s1 = "(((([{}]))))"
    s2 = "[([])((([[[]]])))]{()}"
    s3 = "{{[()]}}"
    s4 = "}{}"
    s5 = "{{[(])]}}"
    s6 = "[[{())}]"
    is_balanced_parentheses(s1)
    is_balanced_parentheses(s2)
    is_balanced_parentheses(s3)
    is_balanced_parentheses(s4)
    is_balanced_parentheses(s5)
    is_balanced_parentheses(s6)