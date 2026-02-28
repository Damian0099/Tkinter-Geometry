import tkinter as tk

root = tk.Tk()
root.title("Number Pad")
root.geometry("250x300")
nums = [[1,2,3], [4,5,6], [7,8,9] , ["#",0,"*"]]

for i in range(4):
    root.columnconfigure(i, weight=1, minsize=75)
    root.rowconfigure(i, weight=1, minsize=25)

for i in range(4):
    for j in range(3):
        frame = tk.Frame(
            master=root,
            relief=tk.RAISED,
            borderwidth=10,
            bg="#b0efff"
        )
        frame.grid(row=i, column=j, sticky="nsew")
        label = tk.Label(master=frame, text=nums[i][j], bg="#b0efff", font=('Arial', 25))
        label.pack(expand=True, fill="both", padx=5, pady=5)
root.mainloop()