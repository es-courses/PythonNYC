from tkinter import Tk, Canvas

def animate():
    global dy, dx
    coords = canvas.coords(ball)
    if coords[3] >= 400 or coords[1] <= 0:
        dy = -dy
    if coords[2] >= 600 or coords[0] <= 0:
        dx = -dx
    print(coords)
    canvas.move(ball, dx, dy)
    window.after(10, animate)

window = Tk()
window.title("BALL")

canvas = Canvas(window, width=600, height=400, bg='yellow')
canvas.pack()

ball = canvas.create_oval(50, 50, 100, 100, fill='blue')
dx = 3
dy = 2

animate()

window.mainloop()
