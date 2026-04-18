from flask import Flask, render_template, request, jsonify
from etf_data import ETF_DATA
import time

app = Flask(__name__)

@app.route('/')
def index():
    etf_list = list(ETF_DATA.keys())
    return render_template('index.html', etf_list=etf_list)

@app.route('/get_advice', methods=['POST'])
def get_advice():
    etf_key = request.json.get('etf_key', '').strip()
    data = ETF_DATA.get(etf_key)
    
    if not data:
        return jsonify({"code":404,"msg":"未找到数据","data":{}})
    
    time.sleep(1.2)

    return jsonify({
        "code":200,
        "msg":"success",
        "data":{
            "code": data['code'],
            "name": data['name'],
            "suggest": data['suggest'],
            "confidence": data['confidence'],
            "reason": data['reason'],
            "date": "2026-04-19"
        }
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)