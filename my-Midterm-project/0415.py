import yfinance as yf
import mplfinance as mpf

def plot_mu_candlestick_fixed():
    symbol = "MU"
    
    try:
        print(f"正在抓取 {symbol} 數據...")
        # 抓取 6 個月資料
        df = yf.download(symbol, period="6mo", interval="1d")

        if df.empty:
            print("抓取失敗。")
            return

        # --- 【核心修改 1】強制轉換資料型態 ---
        # 確保 Open, High, Low, Close, Volume 全部位轉為浮點數(float)
        # 這是為了解決 "must be ALL float or int" 的報錯
        cols = ['Open', 'High', 'Low', 'Close', 'Volume']
        for col in cols:
            df[col] = df[col].astype(float)

        # --- 【核心修改 2】處理多層索引 (如果有的話) ---
        # 有時候 yf 下載的欄位會變成 ('Open', 'MU') 這種格式
        # 我們強制把它扁平化成單純的 'Open', 'High'...
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)

        print("正在生成 K 線圖...")
        # 繪圖設定
        mpf.plot(df, 
                 type='candle', 
                 style='yahoo', 
                 title=f'\n{symbol} Candlestick Chart',
                 mav=(5, 20), 
                 volume=True, 
                 tight_layout=True,
                 figsize=(12, 8))

    except Exception as e:
        print(f"繪圖出錯，錯誤訊息如下：\n{e}")

# 如果你沒安裝 pandas，記得加上這行
import pandas as pd

if __name__ == "__main__":
    plot_mu_candlestick_fixed()