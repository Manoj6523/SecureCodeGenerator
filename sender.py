import ast
import uniquelang as ul  # type: ignore
import socket
import time
import requests
Host = '127.0.0.1'
port = 5656

# Open and read all lines
with open(r'C:\Users\manoj\OneDrive\Desktop\Sc-generatar\ImpDetails.txt', 'r', encoding='utf-8') as a:
    res = a.readlines()

inerloop = input('Enter code (if string) or decode (if number): ').strip()
g = []
server = []

for i in res:
    line = i.strip()  # remove newline and extra spaces
    try:
        parsed = ast.literal_eval(line)
        if isinstance(parsed, list):
            result = list(map(str, parsed))
        else:
            result = line.split()
    except:
        result = line.split()

    final_input = ' '.join(result)
    coded = ul.NewLang(final_input, inerloop)
    server.append(coded)
# Print all results
for item in server:
    message =item
    with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
        to_send = str(message)
        response = requests.post(f'http://{Host}:{port}/receive', data=to_send.encode('utf-8'))
        print("Data is send:",response.status_code)
    print(*message)
    #for j in item:
     #   print(j,end ='')