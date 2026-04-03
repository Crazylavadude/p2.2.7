# p227_starter_one_button_shell.py
# Note this will not run in the code editor and must be downloaded

import subprocess
import tkinter as tk
import tkinter.scrolledtext as tksc
from tkinter import filedialog
from tkinter.filedialog import asksaveasfilename


def do_command(command):
    global command_textbox, url_entry

    # If url_entry is blank, use localhost IP address 
    url_val = url_entry.get()
    if (len(url_val) == 0):
        # url_val = "127.0.0.1"
        url_val = "::1"

    command_textbox.delete(1.0, tk.END)
    command_textbox.insert(tk.END, command + " working....\n")
    command_textbox.update()

    with subprocess.Popen(command + ' ' + url_val, stdout=subprocess.PIPE, bufsize=1, universal_newlines=True) as p:
        for line in p.stdout:
            command_textbox.insert(tk.END,line)
            command_textbox.update()

def mSave():
  filename = asksaveasfilename(defaultextension='.txt',filetypes = (('Text files', '*.txt'),('Python files', '*.py *.pyw'),('All files', '*.*')))
  if filename is None:
    return
  file = open (filename, mode = 'w')
  text_to_save = command_textbox.get("1.0", tk.END)
  
  file.write(text_to_save)
  file.close()

root = tk.Tk()
root.geometry("600x400")


# creates the frame with label for the text box
frame_URL = tk.Frame(root, pady=10, padx = 10, bg="black") # change frame color
frame_URL.pack()

# decorative label
url_label = tk.Label(frame_URL, text="Enter a URL of interest: ", 
    compound="center",
    font=("comic sans", 14),
    bd=0, 
    relief=tk.FLAT, 
    cursor="man",
    fg="Black",
    padx=10)
url_label.pack(side=tk.LEFT)
url_entry= tk.Entry(frame_URL,  font=("comic sans", 14)) # change font
url_entry.pack(side=tk.LEFT)

frame = tk.Frame(root, width= 1000, height=1000)
frame.pack()

background_image = tk.PhotoImage(file="background.gif")
background_image = background_image.zoom(3,3)
background_label = tk.Label(frame, image= background_image)
background_label.place(relheight= 1, relwidth= 1)
#trying to make the image the whole


# Makes the command button pass it's name to a function using lambda
    

ping_btn = tk.Button(frame, text="Check to see if a URL is up and active", command=lambda:do_command("ping"),compound="center",
    font=("comic sans", 12),
    bd=3, 
    relief="raised",
    cursor="man",
    bg = "lightgrey",
    activebackground="grey",
    )
tracert_btn = tk.Button(frame, text="Map data path", command=lambda:do_command("tracert"),compound="center",
    font=("comic sans", 12),
    bd=3, 
    relief="raised",
    cursor="man",
    bg = "lightgrey",
    activebackground="grey",)
nslookup_btn = tk.Button(frame, text="find domain name, Ip address, etc", command=lambda:do_command("nslookup"),compound="center",
    font=("comic sans", 12),
    bd=3, 
    relief="raised",
    cursor="man",
    bg = "lightgrey",
    activebackground="grey",)

ping_btn.pack(side=tk.LEFT, padx =10)
tracert_btn.pack(side=tk.LEFT, padx =10)
nslookup_btn.pack(side=tk.LEFT, padx =10)



frame = tk.Frame(root) # change frame color
frame.pack()

command_textbox = tksc.ScrolledText(frame, height=10, width=100)
command_textbox.pack()
save_btn = tk.Button(frame, text="Save", command= mSave,compound="center",
    font=("comic sans", 12),
    bd=3, 
    relief="raised",
    cursor="man",
    bg = "lightgrey",
    activebackground="grey")
save_btn.pack()



root.mainloop()