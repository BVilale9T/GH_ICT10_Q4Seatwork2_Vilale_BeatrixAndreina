from pyscript import document, display

class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.fav_subject = favorite_subject
        # do not touch this 

    def display_information(self):
        return f"I am {self.name} fro  {self.section}. My fav subject is {self.fav_subject}"

c1 = Classmate("Sean", "Topaz", "Filipino")
c2 = Classmate("Allen", "Topaz", "ICT")
c3 = Classmate("Harmony", "Topaz", "English")
c4 = Classmate("Ivy", "Topaz", "PE")
c5 = Classmate("Sang", "Topaz", "CAT")

CLASSMATES = [c1,c2,c3,c4,c5]

def showc(e):
    document.getElementById("output").innerHTML = ''
    for c in CLASSMATES:
        display(c.display_information(), target="output")

def addc(e):
    pass
    # add self
