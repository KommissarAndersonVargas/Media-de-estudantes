from abc import ABC, abstractmethod


class StudBase(ABC):
    nome=""
    notas=[]
    media=0.0

    @abstractmethod
    def CalculateAvarage(self)-> float: ...

class Student(StudBase):

    def __init__(self, nome, notas):
      self.nome = nome
      self.notas = notas

    def CalculateAvarage(self) -> float:
        soma = 0.0
        for great in self.notas:
         soma = soma + great

        self.media = soma/len(self.notas)
        print('Media', self.media)

        return self.media

    def StudentStatus(self):
        if self.CalculateAvarage() >= 6:
          print('Approved')

        else:
          print('not approved')


stud = Student('Stanislav', [10,10,10,10])
stud.StudentStatus()

