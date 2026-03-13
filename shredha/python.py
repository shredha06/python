from tkinter import *

# Create main window
root = Tk()
root.title("Student Registration Form")
root.geometry("400x400")

# Labels
Label(root, text="Student Registration Form", font=("Arial", 16)).pack()

Label(root, text="Name").place(x=50, y=60)
Label(root, text="Age").place(x=50, y=100)
Label(root, text="Gender").place(x=50, y=140)
Label(root, text="Course").place(x=50, y=180)

# Entry boxes
name_entry = Entry(root)
name_entry.place(x=150, y=60)

age_entry = Entry(root)
age_entry.place(x=150, y=100)

# Radio buttons for gender
gender = StringVar()
Radiobutton(root, text="Male", variable=gender, value="Male").place(x=150, y=140)
Radiobutton(root, text="Female", variable=gender, value="Female").place(x=220, y=140)

# Course dropdown
course = StringVar()
course.set("Select Course")

course_menu = OptionMenu(root, course, "BCA", "BSc", "BCom", "BA")
course_menu.place(x=150, y=180)

# Submit button
Button(root, text="Submit").place(x=170, y=230)

# Run application
root.mainloop()