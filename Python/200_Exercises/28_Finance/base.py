#Run "pip install yfinance" in a terminal

import yfinance as yf

ticker = ["GOOGL", "NVDA", "T", "BTC-USD", "SPOT", "MSFT", "HOOD", "USA", "F", "TM"]

stock = yf.Ticker("GOOGL")
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info
x=0

for a in range(0,10):
    stock = yf.Ticker(ticker[x])
    current_price = stock.history(period="1d")["Close"].iloc[-1]
    info = stock.info
    print(info["longName"])
    print(info["website"])
    print(ticker[x]+" Current Price:", current_price)
    print()
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    x = x+1


print("What stock would you like to look at? Please input the ticker for the stock.")
user_stock = input("")
print()
stock = yf.Ticker(user_stock)
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info
print(info["longName"])
print(info["website"])
print(user_stock+" Current Price:", current_price)
# print(info["longName"])
# print(info["website"])
# print("GOOGL Current Price:", current_price)