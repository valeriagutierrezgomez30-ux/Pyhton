def primo_num():
    for n in range(2, 101):
        c = 0
        for d in range(1, n + 1):
         if n % d == 0:
            c = c + 1
        if c == 2:
            print(n)

