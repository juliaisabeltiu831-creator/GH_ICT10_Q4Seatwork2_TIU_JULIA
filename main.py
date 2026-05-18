from js import document

class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self):
        return (
            f"Hello, my name is {self.name}."
            f" I am in section {self.section},"
            f" and my favorite subject is {self.favorite_subject}."
        )


classmates = [
    Classmate("Lia", "10Emerald", "Mathematics"),
    Classmate("Ashley", "10Emerald", "Science"),
    Classmate("Erich", "10Emerald", "English"),
    Classmate("Yvonne", "10Emerald", "History"),
    Classmate("Clarisse", "10Emerald", "Music"),
]

output_element = document.getElementById("intro-output")
form_element = document.getElementById("classmate-form")


def render_classmates(message="", warning=False):
    cards = [
        f"<div class='card'><p>{mate.introduce()}</p></div>"
        for mate in classmates
    ]
    html = ""
    if message:
        alert_class = "warning" if warning else "message"
        html += f"<div class='{alert_class}'>{message}</div>"
    html += "".join(cards)
    output_element.innerHTML = html


def add_classmate(event):
    event.preventDefault()
    name = document.getElementById("name-input").value.trim()
    section = document.getElementById("section-input").value.trim()
    subject = document.getElementById("subject-input").value.trim()

    if name and section and subject:
        classmates.append(Classmate(name, section, subject))
        document.getElementById("classmate-form").reset()
        render_classmates("New classmate added successfully!")
    else:
        render_classmates("Please fill in all fields before adding a classmate.", warning=True)


form_element.addEventListener("submit", add_classmate)
render_classmates()

