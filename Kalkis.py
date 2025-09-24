x = int(input("Gi meg et tall. "))
y = int(input("Gi meg et annet tall. "))
operation = input("Hva ønsker du å gjøre? ")

if operation == "addere":
    print(f"Svaret blir {x + y}")
elif operation == "subtrahere":
    print(f"Svaret blir {x - y}")
elif operation == "multiplisere":
    print(f"Svaret blir {x * y}")
elif operation == "dividere":
    print(f"Svaret blir {x / y}")