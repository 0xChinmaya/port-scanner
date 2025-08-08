import socket

try:
    target = input("Enter the target IP: ")
except KeyboardInterrupt:
    print("\n[!] Stopped by user before input.")
    exit()
def scan(target):
  try:
   for port in range(1,1025):
        try:
         sock=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
         sock.settimeout(1)
         result=sock.connect_ex((target,port))
         if (result==0):
                print(f"[+]port {port} is open")
         sock.close()
        except socket.gaierror:
                 print("\n[!]hostname couldnt be resolved")
                 break
        except socket.error:
                 print("\n[!]cant connect to host")
                 break
  except KeyboardInterrupt:
                 print("\n[!]stopped by user")
  except socket.gaierror:
                 print("\n[!]hostname couldnt be resolved")
scan(target)
