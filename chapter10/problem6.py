from random import randint

class Train:

    def __init__(slf,trainNo):
       slf.trainNo = trainNo

    def book(sumit, fro, to):
        print(f"Ticket is booked in train no: {sumit.trainNo} from {fro} to {to}")

    def getstatus(self):
        print(f"Train No: {self.trainNo} is running on time.")

    def getFare(self, fro, to):
        print(f"Ticket Fare in train No: {self.trainNo} from {fro} to {to} is {randint(222,1100)}")

t = Train(1563355)
t.book("Jaipur","Delhi")
t.getstatus()
t.getFare("Jaipur","Delhi")