from mcp.server.fastmcp import FastMCP
from pandas.core.arrays import period
from yfinance import yf

mcp = FastMCP("Stock Server")

@mcp.tool()
def get_stock_price(symbol: str) -> str:
    """
    Retrieve the current stock price given a ticket symbol
    
    Parameters:
        symbol: stock ticket symbol(e.g., 'AAPL', 'MSFT')
        
    returns:
        current stock price information
    """
    
    try:
        ticket = yf.Ticket(symbol)
        
        # get today's data
        data = ticket.history(period="1d")
        
        if not data.empty:
            # get the price
            price = data["close"].iloc[-1]
            
            return f"The current price of {symbol} is ${price: .2f}"
        else:
            # try using regular market price from ticket info
            info = ticket.info
            price = info.get("regularMarketPrice")
            
            if price is not None:
                return f"The current price of {symbol} is ${price: .2f}"
            else:
                return f"could not retrive price for {symbol}. Market may be closed."
            
    except Exception as e:
        return f"Error retrieve stock price {str(e)}"
    
@mcp.tool()
def compare_stocks(stock1: str, stock2: str) -> str:
    f"""
    compare the latest prices of given to stocks given their stock tickets
    
    parameters:
        stock1: stock symbol of first stock.
        stock2: stock symbol of second stock.
        
    returns:
        A conclusion string of comparision result of the prices of both of the stock.
    """
    
    try:
        ticket1 = yf.Ticket(stock1)
        ticket2 = yf.Ticket(stock2)
        
        data1 = ticket1.history(period="1d")
        data2 = ticket2.history(period="1d")
        
        if not data1.empty:
            price1 = data1["close"].iloc[-1]
        else:
            info1 = ticket1.info
            price1 = info1.get("regularMarketPrice")
        
        if not data2.empty:
            price2 = data2["close"].iloc[-1]
        else:
            info2 = ticket2.info
            price2 = info2.get("regularMarketPrice")
            
        if price1 != None and price2 != None:
            if price1 > price2:
                return f"stock {stock1} has higher price of {price1} compared to stock {stock2} of price {price2}"
            elif price2 > price1:
                return f"stock {stock2} has higher price of {price2} compared to stock {stock1} of price {price1}"
            else:
                return f"both stocks have same price of {price1}"
        else:
            return f"could not retrive prices for the given stocks, Market may be closed."
    
    except Exception as e:
        return f"Error retrieve stock price {str(e)}"
    
    print ("hello")
    
    
if __name__ == "__main__":
    mcp.run()