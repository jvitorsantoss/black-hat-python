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
            if o in ("h", "--help"):
                usage()
        

 
