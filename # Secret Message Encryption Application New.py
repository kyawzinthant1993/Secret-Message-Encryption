# Secret Message Encryption Application
# By Kyaw Zin Thant 

from tkinter import *
from tkinter import messagebox
import base64
import os
import binascii


def decrypt():
    password = code.get()
    
    if password=="Root@dm!n":
        
        try:
            message_str = text1.get(1.0, END).strip() 
            
            if not message_str:
                messagebox.showerror("Decryption Error", "Please enter a message to decrypt.")
                returnz

            encoded_base64_bytes = message_str.encode("ascii")
            
            original_message_bytes = base64.b64decode(encoded_base64_bytes)
            
            decrypt_message = original_message_bytes.decode("ascii")

            screen2 = Toplevel(screen)
            screen2.title("Decryption Result")
            screen2.geometry("400x200")
            screen2.configure(bg="#00bd56")
            
            Label(screen2, text="DECRYPTED MESSAGE", font=("arial", 12, "bold"), fg="white", bg="#00bd56").place(x=10, y=0)
            text2 = Text(screen2, font="arial 10", bg="white", relief=GROOVE, wrap=WORD, bd=0)
            text2.place(x=10, y=40, width=380, height=150)
            
            text2.insert(END, decrypt_message)
        
        except binascii.Error:
            messagebox.showerror("Decryption Error", "Invalid Base64 format. The input is not a valid encrypted message.")
        except Exception as e:
            messagebox.showerror("Decryption Error", f"An unexpected error occurred during decryption.")

    elif password=="":
        messagebox.showerror("Encryption/Decryption", "Input Password")
            
    elif password != "1234":
        messagebox.showerror("Encryption/Decryption", "Invalid Password")

    
def encrypt():
    password = code.get()
    
    if password=="Root@dm!n":
        screen1=Toplevel(screen)
        screen1.title("Encryption Result")
        screen1.geometry("400x200")
        screen1.configure(bg="#ed3833")
        
        message=text1.get(1.0,END).strip()
        
        if not message:
            messagebox.showerror("Encryption Error", "Please enter a message to encrypt.")
            screen1.destroy()
            return

        encode_message=message.encode("ascii")
        base64_bytes=base64.b64encode(encode_message)
        encrypt_message=base64_bytes.decode("ascii") 
        
        Label(screen1,text="ENCRYPTED MESSAGE",font=("arial", 12, "bold"),fg="white",bg="#ed3833").place(x=10,y=0)
        text2=Text(screen1,font="arial 10", bg="white",relief=GROOVE,wrap=WORD,bd=0)
        text2.place(x=10,y=40,width=380,height=150)
        
        text2.insert(END,encrypt_message)
        
    elif password=="":
        messagebox.showerror("Encryption/Decryption","Input Password")
            
    elif password != "1234":
        messagebox.showerror("Encryption/Decryption","Invalid Password")


def main_screen():
    
    global screen
    global code
    global text1
    
    screen=Tk()
    screen.geometry("375x398")
    
     
    screen.title("Msg Encryption App By Kyaw Zin Thant")
    
    def reset():
        code.set("")
        text1.delete(1.0,END)
        

    Label(text="Enter Text for encryption and decryption",fg="black",font=("calibri",13)).place(x=10,y=10)
    text1=Text(font="arial 12",bg="white",relief=GROOVE,wrap=WORD,bd=0)
    text1.place(x=10,y=50,width=355,height=100)
    
    Label(text="Enter secret key for encryption and decryption",fg="black", font=("calibri",13)).place(x=10,y=170)
    
    code=StringVar()
    Entry(textvariable=code,width=19,bd=0,font=("arial",25),show="*").place(x=10,y=200)
    
    Button(text="ENCRYPT",height="2",width=23,bg="#ed3833",fg="white",bd=0,command=encrypt).place(x=10,y=250)
    Button(text="DECRYPT",height="2",width=23,bg="#00bd56",fg="white",bd=0,command=decrypt).place(x=200,y=250)
    Button(text="RESET",height="2",width=50,bg="#1089ff",fg="white",bd=0,command=reset).place(x=10,y=300)

    screen.mainloop()
    
main_screen()
