def kToF(k):
    f = (9 / 5) * (k - 273.15) + 32
    return f


def main():
    print("Kelvin\tFahrenheit")
    print("-------------------")

    for k in range(0, 301, 20):
        print(k, "\t", round(kToF(k), 2))


main()