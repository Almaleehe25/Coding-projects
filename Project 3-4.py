import turtle
t = turtle.Turtle()
t.speed(5) # 1:slowest, 3:slow, 5:normal, 10:fast, 0:fastest
t.forward(100)
import turtle
t = turtle.Turtle()
t.speed(3) # 1:slowest, 3:slow, 5:normal, 10:fast, 0:fastest

for j in range(6):
  t.goto(-150,j*50)
  
  for i in range(5):
    t.begin_fill()
    if i==0:
      t.color("brown")
    elif i==1:
		  t.color("black")
    elif i==2:
      t.color("brown")
    elif i==3:
      t.color("black")
    elif i==4:
      t.color("brown")
    t.backward(100)
    t.right(90)
    t.forward(50)
    t.left(90)
    t.forward(100)
    t.left(90)
    t.forward(50)
    t.right(90)
    t.forward(100)
    t.end_fill()
