import pickle


def short_unicode(s):
    b = s.encode()
    return pickle.SHORT_BINUNICODE + bytes([len(b)]) + b


def enc_int(n):
    return pickle.BININT + n.to_bytes(4, "little", signed=True)


out = bytearray()
out += pickle.PROTO + bytes([4])
out += short_unicode("os")
out += short_unicode("listdir")
out += pickle.STACK_GLOBAL
out += short_unicode("/")
out += pickle.TUPLE1
out += pickle.REDUCE
out += pickle.STOP

open("payload_moduleonly.bin", "wb").write(bytes(out))
print(b"os" in bytes(out))  # True — module field alone has "os"
