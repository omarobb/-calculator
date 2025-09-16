import art



while True:
    print(art.logo)
    n1=input("What's the first number?: ")
    print("""
    *
    +
    -
    /
    """)
    operation=input("Pick an operation: ")
    n2=input("What's the next number?: ")

    def calc(n1,n2,ope):

        if ope=='+':
            def add(n1, n2):
                return n1 + n2
        elif ope=='/':
            def div(n1,n2):
                return n1/n2
        elif ope=='-':
            def sub(n1,n2):
                return  n1-n2
        elif ope=='*':
            def mult(n1,n2):
                return n1*n2

    calcc=calc(n1,n2,operation)
    print(f"{str(n1)} {operation} {str(n2)} = {calcc}" )
    returnn=input(f"Type 'y' to continue calculating with {calcc}, or type 'n' to start a new calculation: ").lower()
    if returnn=='y':
        print("""
            *
            +
            -
            /
            """)
        oper = input("Pick an operation: ")
        n3 = input("What's the next number?: ")
        calc(calcc,n3,oper)
        calcc2 = calc(calcc, n3, oper)
        print(f"{str(calcc)} {oper} {str(n3)} = {calcc2}")

