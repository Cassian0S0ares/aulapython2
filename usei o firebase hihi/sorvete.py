def sorvete():
    v0 = float(input("coloqueo v0: "))
    a = float(input("coloqueo a: "))
    t = float(input("coloqueo t: "))
    s0 = float(input("coloqueo s0: "))
    s = s0 + v0*t + (a*t*t)/2

    print(f"O resultado é {s}")
    
#eu