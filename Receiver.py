import socket
p = 23
q = 11
g = 2

def hash_function(m):
    return sum(ord(c) for c in m) % q
receiver = socket.socket()
receiver.bind(("localhost",7000))
receiver.listen(1)

conn, addr = receiver.accept()

data = conn.recv(1024).decode()
message, r, s, y = data.split("|")

r = int(r)
s = int(s)
y = int(y)
h = hash_function(message)
print("Received message:", message)
print("Signature (r,s):", (r,s))

w = pow(s, -1, q)
u1 = (h * w) % q
u2 = (r * w) % q
v = ((pow(g, u1, p) * pow(y, u2, p)) % p) % q

if v == r:
    print("Signature VALID")
else:
    print("Signature INVALID")

conn.close()
receiver.close()
