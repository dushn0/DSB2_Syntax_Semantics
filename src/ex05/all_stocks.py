import sys


def all_stocks():
    COMPANIES = {
        'Apple': 'AAPL',
        'Microsoft': 'MSFT',
        'Netflix': 'NFLX',
        'Tesla': 'TSLA',
        'Nokia': 'NOK'
    }
    STOCKS = {
        'AAPL': 287.73,
        'MSFT': 173.79,
        'NFLX': 416.90,
        'TSLA': 724.88,
        'NOK': 3.37
    }
    if len(sys.argv) != 2:
        return
    expressions = [expression.strip() for expression in sys.argv[1].split(',')]
    if not all(expressions):
        return
    company_names = {name.lower(): name for name in COMPANIES}
    ticker_names = {ticker: name for name, ticker in COMPANIES.items()}
    for expression in expressions:
        company = company_names.get(expression.lower())
        ticker = expression.upper()
        if company is not None:
            print(f'{company} stock price is {STOCKS[COMPANIES[company]]}')
        elif ticker in ticker_names:
            print(f'{ticker} is a ticker symbol for {ticker_names[ticker]}')
        else:
            print(f'{expression} is an unknown company or an unknown ticker symbol')


if __name__ == '__main__':
    all_stocks()
