import turtle, math, random 

name = "Sophia"
screen = turtle.Screen()
screen.bgcolor("#4378ea")
pen = turtle.Turtle(visible=False)
pen.speed(0); pen.penup()
colors = ["#67fefe", "#2d01d8", "#8684f4"]
for i in range(900):
  x = random.uniform(-260, 260)
  y = math.sin(i / 18) * 900
  pen.goto(x,y); pen.dot(5, random.choice(colors))
pen.goto(0, -20); pen.color("#06ff")
pen.write(name, align="center", font=("Aria", 72, "bold"))
turtle.done()