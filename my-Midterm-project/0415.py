import yfinance as yf
import mplfinance as mpf
import pandas as pd

def draw_stock_chart():
    stock_id = "MU"  
    
    print("正在下載美股數據...")
    
    data = yf.download(stock_id, period="6mo")

    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)
    
    cols = ['Open', 'High', 'Low', 'Close', 'Volume']
    data[cols] = data[cols].apply(pd.to_numeric, errors='coerce')
    data = data.dropna()

    print("生成圖表中...")
    
    mpf.plot(data, 
             type='candle', 
             style='charles', 
             title=f'{stock_id} Stock Price',
             mav=(5, 20), 
             volume=True)


if __name__ == "__main__":
    draw_stock_chart()