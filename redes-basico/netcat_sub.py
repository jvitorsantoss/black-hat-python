import sys
import socket
import getopt
import threading
import subprocess

#Variaveis globais:
listen              = False
command             = False
upload              = False
execute             = ""
target              = ""
upload_destination  = ""
port                = 0

def usage():
    print("BHP Net tool")
    print
    print("-l  --listen                 -listen on [host]:[port] for incoming connection")
    print("-e  --execute=file_to_run -execute the given file upon receiving a connection")
    print("-c  --command                -initialize a command shell")
    print("-u  --upload=destination     -upon receiving connection upload a file and write to [destination]")
    
    print
    print
    print("Examples: ")
    print("netcat_sub.py -t 192.168.0.1 -p 5555 -l -c")
    print("netcat_sub.py -t 192.168.0.1 -p 5555 -l -u=c:\\tagert.exe")
    print("netcat_sub.py -t 192.168.0.1 -p 5555 -l -e=\"cat /etc/passwd\("")")
    print("echo 'ABCDEFGHI' | ./netcat_sub.py -t 192.168.0.1 -p 135")
    
    
def client_sender(buffer):
    client = socket.socket(socket.AF_INET , socket.SOCK_STREAM)
    
    try:
        client.connect((target, port))
        if len(buffer):
            client.send(buffer)
        while True:
            recv_len = 1
            response = ""
            
            while recv_len:
                data = client.recv(4096)
                recv_len = len(data)
                response+= data
                
                if recv_len < 4096:
                    break
            print(response)
            
            buffer = raw_input("")
            buffer += "\n"
            
            client.send(buffer)
            
    except:
        print("[*] Exception! Exiting")
        
        client.close
    
    
    
    
    
    
def main():
    global listen
    global port
    global execute
    global command
    global upload_destination
    global target
    
    if not len(sys.argv[1:]):
        usage()
    try:
        opts,args = getopt.getopt(sys.argv[1:],"hle:t:p:cu:",["help","listen","target","port","command","upload",])
    except getopt.GetoptError as err:
        print str(err)
        usage()
        
    for o,a in opts:
        if o in ("h", "--help"):
            usage()
        elif o in ("l", "--listen"):
            usage()
        elif o in ("e", "--execute"):
            usage()
        elif o in ("c", "--commandshell"):
            usage()
        elif o in ("u", "--upload"):
            usage()
        elif o in ("t", "--target"):
            usage()
        elif o in ("p", "--port"):
            usage()
        else:
            assert False, "Unhandled Option"
    if not listen and len(target) and port > 0:
        buffer = sys.stdin.read()
    
        client_sender(buffer)
    if listen:
        server_loop()

main()
    
    


 
