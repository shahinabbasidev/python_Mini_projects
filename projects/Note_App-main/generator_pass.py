# module and global variables
from abc import ABC,abstractmethod
import string
import random


# create password generaror
class PasswordGeneratorAbstract(ABC):


    @abstractmethod
    def genetate_password(self,lenght=10):
        pass


# create numeric password generator
class NumericPasswordGenerator(PasswordGeneratorAbstract):
    letter = string.digits

    def genetate_password(self, lenght=10):       
        return "".join(str(random.choice(self.letter)) for _ in range(lenght))
             
# create letters password generator
class LettgerPasswordGenerator(PasswordGeneratorAbstract):
    letter = string.ascii_letters

    def genetate_password(self, lenght=10):
        return "".join(str(random.choice(self.letter)) for _ in range(lenght))


# create mixed password generator
class MixPasswordGenerator(PasswordGeneratorAbstract):
    letter = string.ascii_letters+string.digits

    def genetate_password(self, lenght=10):
        return "".join(str(random.choice(self.letter)) for _ in range(lenght))



# run the application


generator = MixPasswordGenerator()
print(generator.genetate_password())