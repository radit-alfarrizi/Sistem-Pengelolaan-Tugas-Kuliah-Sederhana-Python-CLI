class t:
    def __init__(self, j, d):
        self.j = j
        self.d = d

    def c(self):
        print("Tugas:", self.j)
        print("Deadline:", self.d)

a = t("RPL", "Jumat")
a.c()