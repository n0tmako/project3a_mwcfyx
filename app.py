import pandas as pd
from flask import Flask, render_template, request
from visualizer import createGraph

app = Flask(__name__)

def get_stock_symbols():
    try:
        df = pd.read_csv('stocks.csv')
        return df['Symbol'].tolist()
    except FileNotFoundError:
        return ["IBM", "AAPL", "MSFT"]

@app.route('/', methods=['GET', 'POST'])
def index():
    symbols = get_stock_symbols()
    chart_url = None
    
    if request.method == 'POST':
        symbol = request.form.get('symbol')
        chart_type = request.form.get('chart_type')
        time_series = request.form.get('time_series')
        start_date = request.form.get('start_date')
        end_date = request.form.get('end_date')
        
        chart_url = createGraph(start_date, end_date, chart_type, symbol, time_series)
        
    return render_template('index.html', symbols=symbols, chart_url=chart_url)

if __name__ == '__main__':
    # CRITICAL: host='0.0.0.0' allows Docker to connect to the app
    app.run(host='0.0.0.0', port=5000, debug=True)