for i in range(10,25):
    if i == 20:
        break
    print(i)

    score = int(input("Enter your score: "))

    if score < 50:
        print("fail")
    elif 50 <= score <= 75:
        print("Pass")
    elif 76 <= score <= 100:
        print("A")
    else:
        print("Invalid score")

  import turtle 
sc = turtle.Screen()
sc.bgcolor("black")

pen = turtle.Turtle()
pen.color("blue")





pen.circle(40)

pen.left(90)
pen.forward(40)
pen.write("this is a circle",font=("Arial") )
pen.dot(15)

