import yfinance as yf
import mplfinance as mpf
import pandas as pd

# 定義一個簡單的繪圖函式
def draw_stock_chart():
    stock_id = "MU"  # 設定股票代碼為美光
    
    print("正在下載美股數據...")
    # 抓取最近 6 個月的資料
    data = yf.download(stock_id, period="6mo")
    
    # 確保資料格式正確（這步是為了讓 mpf 能讀懂）
    # 我們只取前五個必要的欄位
    data = data[['Open', 'High', 'Low', 'Close', 'Volume']]
    
    print("生成圖表中...")
    # 使用 mplfinance 畫圖
    # mav=(5, 20) 代表 5 日線與 20 日線
    mpf.plot(data, 
             type='candle', 
             style='charles', # 換個風格，看起來沒那麼「預設」
             title=f'{stock_id} Stock Price',
             mav=(5, 20), 
             volume=True)

# 執行程式
if __name__ == "__main__":
    draw_stock_chart()