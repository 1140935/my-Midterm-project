from alpha_vantage.timeseries import TimeSeries
import pandas as pd

def get_stock_data_av(symbol, api_key):
    try:
        # 初始化 TimeSeries 物件，指定返回 pandas 格式
        ts = TimeSeries(key=api_key, output_format='pandas')
        
        # get_daily 會回傳最近 100 筆數據 (若要全部請改 outputsize='full')
        data, meta_data = ts.get_daily(symbol=symbol, outputsize='compact')
        
        # 整理欄位名稱（移除原本名稱中的序號，如 "1. open" -> "open"）
        data.columns = [col.split('. ')[1] for col in data.columns]
        
        print(f"成功取得 {symbol} 數據！")
        return data

    except Exception as e:
        print(f"發生錯誤: {e}")
        return None

# --- 設定區 ---
MY_API_KEY = "B07ON2N2MUH0X431" 
target_stock = "AAPL"

# 執行
df = get_stock_data_av(target_stock, MY_API_KEY)

if df is not None:
    print(df.head())
    # 儲存成 CSV
    df.to_csv(f"{target_stock}_daily.csv")