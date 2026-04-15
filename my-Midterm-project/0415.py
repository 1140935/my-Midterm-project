import yfinance as yf
import matplotlib.pyplot as plt

def plot_mu_trend_2026():
    symbol = "MU"
    
    try:
        print(f"正在抓取 {symbol} 的歷史數據（由 yfinance 自動處理 TLS 指紋）...")
        
        
        df = yf.download(symbol, period="max", interval="1d")

        if df.empty:
            print("抓取失敗，請檢查網路連線或是否能存取 Yahoo Finance 網頁。")
            return

        # 清理資料
        print("資料抓取成功！")
        
        # 繪圖
        plt.figure(figsize=(12, 6))
        plt.plot(df.index, df['Close'], color='dodgerblue', label=f'{symbol} Close Price')
        plt.title(f"{symbol} Historical Stock Price (Auto-Handshake Mode)")
        plt.xlabel("Date")
        plt.ylabel("Price (USD)")
        plt.legend()
        plt.grid(True, linestyle='--', alpha=0.7)
        plt.show()

    except Exception as e:
        print(f"程式執行出錯：{e}")

if __name__ == "__main__":
    plot_mu_trend_2026()