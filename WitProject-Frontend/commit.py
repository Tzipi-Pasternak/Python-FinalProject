import datetime
class Version:

    def __init__(self, massage):
        self.id= abs(hash(massage))
        self.massage=massage
        self.date=datetime.datetime.now()

    def __str__(self):
        return "id: "+str(self.id)+" massage: "+self.massage+" time: "+str(self.date)