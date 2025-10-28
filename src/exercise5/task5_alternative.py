
try:
    data = input()
    result = 0
    sign = 1
    e = 0
    dot = 0
    index_start = 0
    numbers = "0123456789"

    if data[0] == "-":
        sign = -1
        index_start = 1
    elif data[0] == "+":
        index_start = 1
    if "." in data:
        if "e" in data:
            dot = data.index("e") - data.index(".") - 1
        else:
            dot = len(data) - data.index(".") - 1

    dot_counter = 0
    for i in data[index_start:]:
        if i == "e":
            e = data.index("e")
            break
        elif i == "." and not dot_counter:
            dot_counter += 1
        elif i in numbers:
            result*=10
            result+=numbers.index(i)
        else:
            raise Exception("Некорректный ввод!")
    
    if e > 0:
        e_sign = 1
        e_res = 0
        e+= 1
        if data[e] == "-":
            e_sign = -1
            e+=1
        elif data[e] == "+":
            e+=1
        for i in data[e:]:
            e_res*=10
            e_res+=numbers.index(i)
        e_res*=e_sign
        result*=10**e_res

    result/=10**dot*sign
    print(f"{result*2 = :.3f}")
except:
    print("Некорректный ввод!")