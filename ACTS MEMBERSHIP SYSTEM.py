import tkinter as tk
from PIL import ImageTk, Image
import tkinter.ttk as ttk
from tkinter import messagebox
import mysql.connector

# Create a MySQL connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="joel123",
    database="acts"
)

# Create a cursor object to execute SQL queries
cursor = conn.cursor()

#===============================================================================================

root = tk.Tk()
root.geometry("{0}x{1}+0+0".format(root.winfo_screenwidth(), root.winfo_screenheight()))
root.title('A S S O C I A T I O N   O F   C O M P U T E R   T E C H N O L O G Y   S T U D E N T S')

bg_image = ImageTk.PhotoImage(Image.open('BG1.jpg'))
bg_label = tk.Label(root, image=bg_image)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

student_data = []

#===============================================================================================

color1 = '#52ff67'
color2 = '#52ffb5'
color3 = '#37ffd9'
color4 = '#2afffa'
color5 = '#9bf6ff'
color6 = '#98EECC'
color7 = '#FCAEAE'
color8 = '#FFF9C9'
color9 = '#90d774'
wht = '#E3FCBF'
blk = '#272727'

#===============================================================================================

def load_student_data():
    record_table.delete(*record_table.get_children())

    # Fetch student data from the database
    cursor.execute("SELECT * FROM acts_table")
    student_data.clear()
    for row in cursor.fetchall():
        student_data.append(list(row))

    for r in range(len(student_data)):
        record_table.insert(parent='', index='end', text='', iid=r, values=student_data[r])

    count_records()  # Update the number of records label

def put_student_in_entry(index):
    if index < len(student_data):
        student_id.delete(0, tk.END)
        student_last_name.delete(0, tk.END)
        student_first_name.delete(0, tk.END)
        student_sex.delete(0, tk.END)
        student_yr_sec.delete(0, tk.END)
        student_position.delete(0, tk.END)
        student_email.delete(0, tk.END)

        stud_id = student_data[index][0]
        stud_last_name = student_data[index][1]
        stud_first_name = student_data[index][2]
        stud_sex = student_data[index][3]
        stud_yr_sec = student_data[index][4]
        stud_position = student_data[index][5]
        stud_email = student_data[index][6]

        student_id.insert(0, stud_id)
        student_last_name.insert(0, stud_last_name)
        student_first_name.insert(0, stud_first_name)
        student_sex.insert(0, stud_sex)
        student_yr_sec.insert(0, stud_yr_sec)
        student_position.insert(0, stud_position)
        student_email.insert(0, stud_email)

#==========================================================================================================================
def add_student_data(stud_id, stud_last_name, stud_first_name, stud_sex, stud_yr_sec, stud_position, stud_email):
    # Insert student data into the database
    sql = "INSERT INTO acts_table (ID, Last_Name, First_Name, Sex, YrSec, Position, Email) VALUES (%s, %s, %s, %s, %s, %s, %s)"
    values = (stud_id, stud_last_name, stud_first_name, stud_sex, stud_yr_sec, stud_position, stud_email)
    cursor.execute(sql, values)
    conn.commit()

    load_student_data()

def update_student_data(stud_id, stud_last_name, stud_first_name, stud_sex, stud_yr_sec, stud_position, stud_email,
                        index):
    old_stud_id = student_data[index][0]
    # Update student data in the database
    sql = "UPDATE acts_table SET ID=%s, Last_Name=%s, First_Name=%s, Sex=%s, YrSec=%s, Position=%s, Email=%s WHERE ID=%s"
    values = (stud_id, stud_last_name, stud_first_name, stud_sex, stud_yr_sec, stud_position, stud_email, old_stud_id)
    cursor.execute(sql, values)
    conn.commit()

    load_student_data()

def delete_student_data():
    selection = record_table.selection()
    if selection:
        confirmation = messagebox.askyesno("Confirmation", "Are you sure you want to delete it?")
        if confirmation:
            index = int(selection[0])
            stud_id = student_data[index][0]

            # Delete student data from the database
            sql = "DELETE FROM acts_table WHERE ID=%s"
            values = (stud_id,)
            cursor.execute(sql, values)
            conn.commit()

            load_student_data()

    count_records()  # Update the number of records label

def clear_entries():
    student_id.delete(0, tk.END)
    student_last_name.delete(0, tk.END)
    student_first_name.delete(0, tk.END)
    student_sex.delete(0, tk.END)
    student_yr_sec.delete(0, tk.END)
    student_position.delete(0, tk.END)
    student_email.delete(0, tk.END)

def search_student():
    search_text = search_entry.get()
    if search_text:
        search_results = []
        for student in student_data:
            if str(student[0]) == search_text:
                search_results.append(student)

        record_table.delete(*record_table.get_children())

        for r in range(len(search_results)):
            record_table.insert(parent='', index='end', text='', iid=r, values=search_results[r])
    else:
        load_student_data()

def count_records():
    num_records = len(student_data)
    num_records_label.configure(text="NUMBER  OF  RECORDS: " + str(num_records))


left_frame = tk.Frame(root, bg=blk)
left_frame.pack(side=tk.LEFT, padx=100)
left_frame.configure(width=root.winfo_screenwidth() // 3)

heading_lb = tk.Label(left_frame, text='A.C.T.S.   M E M B E R S H I P',
                      font=('Bahnschrift SemiCondensed', 20), bg=color1, fg=blk)
heading_lb.pack(fill=tk.X, pady=5)

student_id_lb = tk.Label(left_frame, text='ID:', font=('Bahnschrift SemiCondensed', 16), bg=blk, fg=color5)
student_id_lb.pack(pady=10)
student_id = tk.Entry(left_frame, font=('Bahnschrift SemiCondensed', 16), bg='white', fg=blk)
student_id.pack(pady=5, padx=10)

student_last_name_lb = tk.Label(left_frame, text='Last Name:', font=('Bahnschrift SemiCondensed', 16), bg=blk, fg=color5)
student_last_name_lb.pack(pady=10)
student_last_name = tk.Entry(left_frame, font=('Bahnschrift SemiCondensed', 16), bg='white', fg=blk)
student_last_name.pack(pady=5, padx=10)

student_first_name_lb = tk.Label(left_frame, text='First Name:', font=('Bahnschrift SemiCondensed', 16), bg=blk, fg=color4)
student_first_name_lb.pack(pady=10)
student_first_name = tk.Entry(left_frame, font=('Bahnschrift SemiCondensed', 16), bg='white', fg=blk)
student_first_name.pack(pady=5, padx=10)

student_sex_lb = tk.Label(left_frame, text='Sex:', font=('Bahnschrift SemiCondensed', 16), bg=blk, fg=color4)
student_sex_lb.pack(pady=10)
student_sex = tk.Entry(left_frame, font=('Bahnschrift SemiCondensed', 16), bg='white', fg=blk)
student_sex.pack(pady=5, padx=10)

student_yr_sec_lb = tk.Label(left_frame, text='YrSec:', font=('Bahnschrift SemiCondensed', 16), bg=blk, fg=color3)
student_yr_sec_lb.pack(pady=10)
student_yr_sec = tk.Entry(left_frame, font=('Bahnschrift SemiCondensed', 16), bg='white', fg=blk)
student_yr_sec.pack(pady=5, padx=10)

student_position_lb = tk.Label(left_frame, text='Position:', font=('Bahnschrift SemiCondensed', 16), bg=blk, fg=color2)
student_position_lb.pack(pady=10)
student_position = tk.Entry(left_frame, font=('Bahnschrift SemiCondensed', 16), bg='white', fg=blk)
student_position.pack(pady=5, padx=10)

student_email_lb = tk.Label(left_frame, text='Email:', font=('Bahnschrift SemiCondensed', 16), bg=blk, fg=color1)
student_email_lb.pack(pady=10)
student_email = tk.Entry(left_frame, font=('Bahnschrift SemiCondensed', 16), bg='white', fg=blk)
student_email.pack(pady=5, padx=10)

button_frame = tk.Frame(left_frame, bg=blk)
button_frame.pack(pady=20)

register_btn = tk.Button(button_frame, text='ADD', font=('Bahnschrift SemiCondensed', 15), bg=color1, fg=blk,
                         command=lambda: add_student_data(student_id.get(), student_last_name.get(),
                                                          student_first_name.get(), student_sex.get(),
                                                          student_yr_sec.get(), student_position.get(),
                                                          student_email.get()))
register_btn.pack(side=tk.LEFT, padx=5)

update_btn = tk.Button(button_frame, text='UPDATE', font=('Bahnschrift SemiCondensed', 15), bg=color2, fg=blk,
                       command=lambda: update_student_data(student_id.get(), student_last_name.get(),
                                                           student_first_name.get(), student_sex.get(),
                                                           student_yr_sec.get(), student_position.get(),
                                                           student_email.get(),
                                                           index=int(record_table.selection()[0])))
update_btn.pack(side=tk.LEFT, padx=5)

delete_btn = tk.Button(button_frame, text='DELETE', font=('Bahnschrift SemiCondensed', 15), bg=color3, fg=blk, command=delete_student_data)
delete_btn.pack(side=tk.LEFT, padx=5)

clear_btn = tk.Button(button_frame, text='CLEAR', font=('Bahnschrift SemiCondensed', 15), bg=color4, fg=blk, command=clear_entries)
clear_btn.pack(side=tk.LEFT, padx=5)

right_frame = tk.Frame(root, bg=blk)
right_frame.pack(side=tk.RIGHT, padx=20)

search_bar_frame = tk.Frame(right_frame, bg=blk)
search_bar_frame.pack(pady=10)
search_bar_frame.pack_propagate(False)
search_bar_frame.configure(width=400, height=50)

search_lb = tk.Label(search_bar_frame, text='SEARCH STUDENT BY ID:   ', font=('Bahnschrift SemiCondensed', 15), bg=blk, fg='white')
search_lb.grid(row=0, column=0, sticky=tk.W)

search_entry = tk.Entry(search_bar_frame, font=('Bahnschrift SemiCondensed', 15))
search_entry.grid(row=0, column=1, sticky=tk.W)

search_btn = tk.Button(search_bar_frame, text='SEARCH', font=('Bahnschrift SemiCondensed', 15), bg=color1, fg=blk,
                       command=search_student)
search_btn.grid(row=0, column=2, sticky=tk.W)

num_records_label = tk.Label(left_frame,font=('Bahnschrift SemiCondensed', 16), bg=blk, fg=wht)
num_records_label.pack(pady=10)

record_frame = tk.Frame(right_frame)
record_frame.pack(pady=10)
record_frame.pack_propagate(False)
record_frame.configure(width=root.winfo_screenwidth() * 2 // 3, height=root.winfo_screenheight())

record_lb = tk.LabelFrame(record_frame, text='Select Record for Delete or Update', bg='red', font=('Bahnschrift SemiCondensed', 13))
record_lb.pack(fill=tk.X)

record_table = ttk.Treeview(record_frame)
record_table.pack(fill=tk.BOTH, expand=True)

record_table['columns'] = ['ID', 'Last Name', 'First Name', 'Sex', 'YrSec', 'Position', 'Email']

record_table.column('#0', anchor=tk.CENTER, width=0, stretch=tk.NO)
record_table.column('ID', anchor=tk.CENTER, width=80)
record_table.column('Last Name', anchor=tk.CENTER, width=100)
record_table.column('First Name', anchor=tk.CENTER, width=100)
record_table.column('Sex', anchor=tk.CENTER, width=30)
record_table.column('YrSec', anchor=tk.CENTER, width=50)
record_table.column('Position', anchor=tk.CENTER, width=50)
record_table.column('Email', anchor=tk.CENTER, width=200)

record_table.heading('ID', text='ID', anchor=tk.CENTER)
record_table.heading('Last Name', text='Last Name', anchor=tk.CENTER)
record_table.heading('First Name', text='First Name', anchor=tk.CENTER)
record_table.heading('Sex', text='Sex', anchor=tk.CENTER)
record_table.heading('YrSec', text='YrSec', anchor=tk.CENTER)
record_table.heading('Position', text='Position', anchor=tk.CENTER)
record_table.heading('Email', text='Email', anchor=tk.CENTER)

record_table.configure(style="Custom.Treeview")  # Apply the custom style

style = ttk.Style()
style.configure("Custom.Treeview.Heading", font=('Bahnschrift SemiCondensed', 15))
style.configure("Custom.Treeview", font=('Bahnschrift SemiCondensed', 15), background=blk, foreground='white')

load_student_data()
count_records()

root.mainloop()

# Close the cursor and connection
cursor.close()
conn.close()

