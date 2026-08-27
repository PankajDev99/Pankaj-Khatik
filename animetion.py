import turtle
import time
import tkinter as tk
from tkinter import messagebox

# ----------------- 1. FIXED & COLOURFUL DIALOG BOX -----------------
def ask_fixed_question(title, question_text):
    ans = []
    
    root = tk.Tk()
    root.title(title)
    
    # स्क्रीन के बिल्कुल बीच (Center) में सेट करने का कोड
    window_width = 460
    window_height = 230
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    center_x = int((screen_width / 2) - (window_width / 2))
    center_y = int((screen_height / 2) - (window_height / 2))
    root.geometry(f'{window_width}x{window_height}+{center_x}+{center_y}')
    
    root.configure(bg='#1e1e2e')  # डार्क स्टाइलिश बैकग्राउंड
    root.attributes('-topmost', True)  # स्क्रीन पर फिक्स रहेगा
    root.resizable(False, False)

    # हेडिंग 
    lbl_title = tk.Label(root, text=title, font=("Verdana", 13, "bold"), fg="#FFD700", bg="#1e1e2e")
    lbl_title.pack(pady=10)

    # सवाल का टेक्स्ट
    lbl_q = tk.Label(root, text=question_text, font=("Arial", 11, "bold"), fg="#FF69B4", bg="#1e1e2e", wraplength=420)
    lbl_q.pack(pady=5)

    # आंसर इनपुट बॉक्स
    entry = tk.Entry(root, font=("Arial", 12), bg="#2b2b3b", fg="#00FFFF", insertbackground="white", justify='center')
    entry.pack(pady=10, ipady=4, ipadx=10)
    entry.focus()

    def on_submit():
        val = entry.get().strip()
        # अगर खाली छोड़ेंगे तो आगे नहीं बढ़ेगा
        if not val:
            messagebox.showwarning("Warning", "कृपया जवाब टाइप करें! 🌸", parent=root)
            return
        ans.append(val)
        root.destroy()

    # जब तक टाइप नहीं करेंगे, सबमिट बंद रहेगा
    root.protocol("WM_DELETE_WINDOW", lambda: None)  # क्रॉस (X) से बंद नहीं होगा

    btn = tk.Button(root, text="सबमिट करें ✨", command=on_submit, font=("Arial", 11, "bold"), bg="#FF007F", fg="white", activebackground="#FF55A3", activeforeground="white", relief="flat", cursor="hand2")
    btn.pack(pady=5, ipadx=15)

    root.mainloop()
    return ans[0]

# ----------------- 2. QUESTIONS (MANDATORY TYPE) -----------------
ans1 = ask_fixed_question("✨ Question 1/3 ✨", "दुनिया की सबसे बेस्ट सिस्टर का नाम क्या है? ❤️")
ans2 = ask_fixed_question("✨ Question 2/3 ✨", "क्या आपको अपने भाई की याद आती है?")
ans3 = ask_fixed_question("✨ Question 3/3 ✨", "इस रक्षाबंधन पर आपकी क्या विश है? 🎁")

# ----------------- 3. TURTLE SCREEN SETUP -----------------
screen = turtle.Screen()
screen.setup(width=900, height=750)
screen.bgcolor("#0f0c29")  # डार्क मैजिक थीम
screen.title("A Special Surprise for My Sister ❤️")

writer = turtle.Turtle()
writer.hideturtle()
writer.penup()

# लोड मैसेज
writer.goto(0, 0)
writer.color("#00FFFF")
writer.write("आपके जवाब सेव हो गए हैं!\nसरप्राइज शुरू हो रहा है... 🌸", align="center", font=("Arial", 22, "bold"))
time.sleep(2)
writer.clear()

# ----------------- 4. RAKHI SPIRAL ANIMATION -----------------
t = turtle.Turtle()
t.speed(0)
t.width(2)
turtle.colormode(255)

colors = [
    (255, 0, 127),   # नेयॉन पिंक
    (255, 215, 0),   # गोल्ड
    (0, 255, 255),   # साइना
    (255, 51, 153),  # मैजेंटा
    (153, 51, 255),  # पर्पल
    (255, 128, 0)    # ऑरेंज
]

# चक्र एनीमेशन
for i in range(160):
    t.color(colors[i % len(colors)])
    t.forward(i * 1.8)
    t.left(61)
    t.hideturtle()

# बीच में गोल्डन फ्लावर
t.goto(0, 0)
for i in range(36):
    t.color("#FFD700")
    t.forward(45)
    t.right(170)

# ----------------- 5. FINAL CLEAR TEXT -----------------
writer.goto(0, 270)
writer.color("#FFD700")
writer.write("✨ HAPPY RAKSHA BANDHAN! ✨", align="center", font=("Verdana", 26, "bold"))

writer.goto(0, -260)
writer.color("#FF69B4")
writer.write(f"Dearest {ans1}, Miss you so much! ❤️", align="center", font=("Georgia", 20, "bold"))

writer.goto(0, -300)
writer.color("#00FFFF")
writer.write(f"विश: {ans3} | यादें: {ans2}", align="center", font=("Arial", 14, "italic"))

writer.goto(0, -335)
writer.color("white")
writer.write("दूर रहकर भी हमारा प्यार हमेशा अटूट रहेगा! 🧵✨", align="center", font=("Arial", 13, "normal"))

turtle.done()