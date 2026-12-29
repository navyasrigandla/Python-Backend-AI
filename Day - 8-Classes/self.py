class LearningNote:
    def __init__(self,topic,hours):
        self.topic= topic
        self.hours= hours

    def display(self):
        print(self.topic,"-",self.hours,"hours.")

    def add_hours(self,extra):
        self.hours=self.hours+extra

n1 = LearningNote("Python Function",2)
n2 = LearningNote("File handling",1)
n1.add_hours(2)
n2.add_hours(5)

n1.display()
n2.display()