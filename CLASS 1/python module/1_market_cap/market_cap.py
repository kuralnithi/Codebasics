# PEP8

def calculate_market_cap(price, shares_outstanding):
    """
    Calculate the market capitalization of a company.

    Parameters:
    price (float): The current stock price of the company.
    shares_outstanding (int): The total number of shares outstanding.

    Returns:
    float: The market capitalization of the company.
    """
    return price * shares_outstanding


if __name__ == "__main__":
    price = 150.0  # Example stock price
    shares_outstanding = 1000000  # Example number of shares outstanding

    market_cap = calculate_market_cap(price, shares_outstanding)

    print(f"The market capitalization of the company is: ${market_cap:,.2f}")