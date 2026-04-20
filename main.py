from pyscript import document

class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    # 1.b Method to print a proper introduction
    def introduce(self):
        return f"{self.name}, a student of {self.section}. The passion's {self.favorite_subject}."

classmates = [
    Classmate("Ming", "CLASS A", "Physical Education"),
    Classmate("Chan", "CLASS B", "Acting"),
    Classmate("Jet", "CLASS C", "Martial Arts"),
    Classmate("Lee", "CLASS D", "Martial Arts"),
    Classmate("Ip", "CLASS E", "Martial Arts")
]

def render_list():
    output_div = document.getElementById("classmate-list-content")
    output_div.innerHTML = ""
    
    for student in classmates:
        div = document.createElement("div")
        div.innerText = student.introduce()
        output_div.appendChild(div)

def add_classmate(event):
    name_input = document.getElementById("name-input")
    section_input = document.getElementById("section-input")
    subject_input = document.getElementById("subject-input")

    if name_input.value and section_input.value and subject_input.value:
        new_student = Classmate(name_input.value, section_input.value, subject_input.value)
        classmates.append(new_student)
        name_input.value = ""
        section_input.value = ""
        subject_input.value = ""

def show_list(event):
    render_list()
render_list()