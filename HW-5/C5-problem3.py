def calcPmt(P0, r, k, N):

    denominator = (1 - (1 + r / k) ** (-N * k)) / (r / k)

    d = P0 / denominator

    return d


def main():

    P0 = float(input("Amount financed: "))

    r = float(input("Annual interest rate (decimal form): "))

    k = int(input("Times compounded per year: "))

    N = int(input("Number of years: "))

    payment = calcPmt(P0, r, k, N)

    print()
    print("Monthly payment: $", round(payment, 2))


main()