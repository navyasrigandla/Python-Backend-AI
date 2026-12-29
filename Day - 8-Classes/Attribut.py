# Class and Instance Attributes
class LearningNote:
    category = "Python" # class attribute - shared by all object unless an object overrides

    def __init__(self,topic):
        self.topic = topic  #instance attributes - belongs to 1 object

note1 = LearningNote("Classes")
note2 = LearningNote("File Handling")
note1.category="A"
print(note1.category,note1.topic)
print(note2.category,note2.topic)
