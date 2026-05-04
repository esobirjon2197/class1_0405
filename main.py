# 1-m
class Kitob:
    def __init__(self, nomi, narxi):
        self.nomi = nomi
        self.__narxi = narxi

    def chegirma(self, qiymat):
        self.__narxi -= qiymat

    def info(self):
        print(f"Kitob nomi: {self.nomi}")
        print(f"Kitob narxi: {self.__narxi}")

k1 = Kitob("O'tkan kunlar", 100000)
k1.info()

k1.chegirma(20)
k1.info()



# 2-m
class Talaba:
    def __init__(self, fullname, ball):
        self.fullname = fullname
        self.__ball = ball

    def ball_qosh(self, qiymat):
        self.__ball += qiymat

    def info(self):
        print(f"Ismi: {self.fullname}")
        print(f"Bali: {self.__ball}")

t1 = Talaba("Ali Valiyev", 20)
t1.info()

t1.ball_qosh(10)
t1.info()

