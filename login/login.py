from tkinter import *
from tkinter import messagebox
import os
import mysql.connector  # MySQL Connector library
import subprocess  # To run Banana_game.py

class Login:
    def __init__(self, root):
        self.root = root
        self.root.title('Login')
        self.root.geometry('1000x500')
        self.root.resizable(False, False)

        self.email_var = StringVar()
        self.password_var = StringVar()

        # Background image setup
        bg = PhotoImage(file='Icon.png')
        self.root.bg = bg
        bgLabel = Label(self.root, image=bg)
        bgLabel.place(x=65, y=2)

        # Login labels and entry fields
        Label(self.root, text='LOGIN', fg='PURPLE', font=('Microsoft YaHei UI Light', 25)).place(x=750, y=90)
        Label(self.root, text='Email:', fg='black', font=('Microsoft YaHei UI Light', 11, 'bold')).place(x=650, y=200)
        
        self.user_entry = Entry(self.root, width=25, fg='black', border=0, bg='white', textvariable=self.email_var, font=('Microsoft Yahei UI Light', 11))
        self.user_entry.place(x=750, y=200)
        
        Label(self.root, text='Password:', fg='black', font=('Microsoft YaHei UI Light', 11, 'bold')).place(x=650, y=250)
        
        self.pwd_entry = Entry(self.root, width=25, fg='black', border=0, bg='white', show='*', textvariable=self.password_var, font=('Microsoft Yahei UI Light', 11))
        self.pwd_entry.place(x=750, y=250)

        # Login button with a command to check credentials
        login_button = Button(self.root, width=25, pady=7, text='Log in', bg='purple', fg='white', border=1, command=self.check_credentials)
        login_button.place(x=700, y=310)

    def check_credentials(self):
        # Getting entered username and password
        email = self.email_var.get()
        password = self.password_var.get()

        # Connect to the database
        try:
            connection = mysql.connector.connect(
                host='localhost',  
                user='root',       
                password='bruhbruhbruh', 
                database='UG_project'
            )
            cursor = connection.cursor()

            # Query to check if the entered credentials exist
            query = "SELECT * FROM users WHERE email = %s AND password = %s"
            cursor.execute(query, (email, password))
            result = cursor.fetchone()

            if result:
                # If the entered data matches the credentials in the database
                messagebox.showinfo("Success", "Login Successful!")
                self.root.destroy()  # Close the login window
                subprocess.run(['python', 'C:/Users/Predator/Desktop/UG Project/main_application/main_app.py'])  # Run the game
            else:
                # If the entered data does not matches the credentials in the database
                messagebox.showerror("Error", "Invalid Username or Password!")

            # Close the database connection
            cursor.close()
            connection.close()

        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Database connection failed: {err}")

if __name__ == "__main__":
    root = Tk()
    Login(root)
    root.mainloop()
