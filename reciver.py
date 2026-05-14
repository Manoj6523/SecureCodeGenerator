from flask import Flask, request

app = Flask(__name__)

@app.route('/receive', methods=['POST'])
def receive_data():
    data = request.data.decode('utf-8')
    # Remove list formatting if present
    import ast
    try:
        parsed = ast.literal_eval(data)
        if isinstance(parsed, list):
            cleaned = ' '.join(map(str, parsed))
        else:
            cleaned = str(parsed)
    except:
        cleaned = data
    with open(r'C:\Users\manoj\OneDrive\Desktop\Sc-generatar\reciveDetails.txt', 'a', encoding='utf-8') as file:
        file.write(cleaned + '\n')
    return "Data received", 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5656)