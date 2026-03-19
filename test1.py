def precedence(op):
    if op == '^':
        return 3
    elif op in '*/':
        return 2
    elif op in '+-':
        return 1
    return 0


def infix_to_postfix(expr):
    stack = []
    output = []

    for ch in expr:
        if ch.isalnum():
            output.append(ch)

        elif ch == '(':
            stack.append(ch)

        elif ch == ')':
            while stack and stack[-1] != '(':
                output.append(stack.pop())
            stack.pop()

        else:
            while (stack and precedence(ch) <= precedence(stack[-1])):
                output.append(stack.pop())
            stack.append(ch)

    while stack:
        output.append(stack.pop())

    return output


def generate_TAC(expression):
    temp_count = 1
    tac = []

    expression = expression.replace(" ", "")

    if "=" in expression:
        lhs, rhs = expression.split("=")
    else:
        lhs = None
        rhs = expression

    postfix = infix_to_postfix(rhs)
    stack = []

    for ch in postfix:
        if ch.isalnum():
            stack.append(ch)
        else:
            op2 = stack.pop()
            op1 = stack.pop()
            temp = f"t{temp_count}"
            temp_count += 1

            tac.append((ch, op1, op2, temp))
            stack.append(temp)

    if lhs:
        tac.append(("=", stack[-1], "-", lhs))

    return tac


def print_TAC(tac):
    print("\n--- THREE ADDRESS CODE ---")
    for op, a1, a2, res in tac:
        if op == "=":
            print(f"{res} = {a1}")
        else:
            print(f"{res} = {a1} {op} {a2}")


def print_quadruples(tac):
    print("\n--- QUADRUPLES ---")
    print("Location Op   Arg1 Arg2 Result")
    for i, (op, a1, a2, res) in enumerate(tac, start=1):
        print(f"{i:^8} {op:^4} {a1:^5} {a2:^5} {res:^6}")


def print_triples(tac):
    print("\n--- TRIPLES ---")
    print("Location Op   Arg1 Arg2")

    for i, (op, a1, a2, res) in enumerate(tac):
        if a1.startswith("t"):
            a1 = f"({int(a1[1:])})"
        if a2.startswith("t"):
            a2 = f"({int(a2[1:])})"

        print(f"{i+1:^8} {op:^4} {a1:^5} {a2:^5}")


def print_indirect_triples(tac):
    print("\n--- INDIRECT TRIPLES ---")
    print("Pointer Location Op   Arg1 Arg2")

    for i, (op, a1, a2, res) in enumerate(tac):
        if a1.startswith("t"):
            a1 = f"({int(a1[1:])})"
        if a2.startswith("t"):
            a2 = f"({int(a2[1:])})"

        print(f"{i+1:^8} {i+1:^8} {op:^4} {a1:^5} {a2:^5}")


# MAIN PROGRAM
expr = input("Enter expression: ")
tac = generate_TAC(expr)

print_TAC(tac)
print_quadruples(tac)
print_triples(tac)
print_indirect_triples(tac)