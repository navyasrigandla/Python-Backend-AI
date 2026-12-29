class LearningNote:
    def __init__(self,topic):
        self.topic = topic 

    def update_topic(self,new_topic):
        self.topic = new_topic

    def display(self):
        print("Today I learned.",self.topic)

note = LearningNote("Exception Handling")
note.display()
note.update_topic("Class and Methods.")
note.display()