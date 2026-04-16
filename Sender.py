import socket
p = 23
q = 11
g = 2
x = 5                 
y = pow(g, x, p)

def hash_function(m):
    return sum(ord(c) for c in m) % q

message = input("Enter message: ")
h = hash_function(message)

k = 4   

r = pow(g, k, p) % q
k_inv = pow(k, -1, q)
s = (k_inv * (h + x*r)) % q

print("Public key (y):", y)
print("Signature (r,s):", (r,s))
sender = socket.socket()
sender.connect(("localhost",7000))

data = message + "|" + str(r) + "|" + str(s) + "|" + str(y)
sender.send(data.encode())

sender.close()

