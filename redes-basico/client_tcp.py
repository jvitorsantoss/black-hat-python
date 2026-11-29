import socket

target_host = "www.google.com"
target_port = 80

client = socket.socket(socket.AF_INET , socket.SOCK_STREAM) 

client.connect((target_host, target_port))

client.send("GET / HTTP/1.1\r\nHost: www.google.com\r\nUser-Agent: Mozilla/5.0\r\nConnection: close\r\n\r\n
")

response = client.recv(1024)

print(response)

                

                       