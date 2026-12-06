def sum_all(*args):
    total = 0
    for arg in args:
        total += arg
    return total

total = sum_all(1,2,3,4,5)

print(f"Sum of all numbers: {total}")

def company_info(**kwargs):
    if 'tickers' in kwargs:
        print("Tickers: ", kwargs['tickers'])
    if 'ceo' in kwargs:
        print("CEO: ", kwargs['ceo'])
    if 'revenue' in kwargs:
        print("Revenue: ", kwargs['revenue'])

company_info(tickers='AAPl', ceo="Tim Cook", revenue="200 billion")