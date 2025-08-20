from tkinter import*
calculator=Tk()
calculator.title("Welcome to My Calculator")
calculator.geometry("550x400")
calculator.minsize(550,400)
calculator.maxsize(550,400)

value="0"
work="R"
final=0
display=""


def num_nine():
    global value,display
    value=value+"9"
    print(value)
    display=display+"9"
    result_publish.config(text=display)
    
def num_eight():
    global value,display
    value=value+"8"
    print(value)
    display=display+"8"
    result_publish.config(text=display)
def num_seven():
    global value,display
    value=value+"7"
    print(value)
    display=display+"7"
    result_publish.config(text=display)

def num_addition():
    global work,value,first,final,display
    work="+"
    if(value=="0"):
        first=final
    else:
        first=int(value)
    value=""
    
    print(work)
    display=display+"+"
    result_publish.config(text=display)

def num_multiply():
    global work,value,first,display
    work="x"
    if(value=="0"):
        first=final
    else:
        first=int(value)
    value=""
    print(work)
    display=display+"x"
    result_publish.config(text=display)

#second line
def num_six():
    global value,display
    value=value+"6"
    print(value)
    display=display+"6"
    result_publish.config(text=display)
def num_five():
    global value,display
    value=value+"5"
    print(value)
    display=display+"5"
    result_publish.config(text=display)
    
def num_four():
    global value,display
    value=value+"4"
    print(value)
    display=display+"4"
    result_publish.config(text=display)
  
def num_subtraction():
    global work,value,first,display
    work="-"
    if(value=="0"):
        first=final
    else:
        first=int(value)
    value=""
    print(work)
    display=display+"-"
    result_publish.config(text=display)
    
def num_division():
    global work,value,first,display
    work="÷"
    if(value=="0"):
        first=final
    else:
        first=int(value)
    value=""
    print(work)
    display=display+"÷"
    result_publish.config(text=display)
#third line
def num_three():
    global value,display
    value=value+"3"
    print(value)
    display=display+"3"
    result_publish.config(text=display)
def num_two():
    global value,display
    value=value+"2"
    print(value)
    display=display+"2"
    result_publish.config(text=display)
def num_one():
    global value,display
    value=value+"1"
    print(value)
    display=display+"1"
    result_publish.config(text=display)
def num_zero():
    global value,display
    value=value+"0"
    print(value)
    display=display+"0"
    result_publish.config(text=display)


# results
def result():
    global value,work,first,second,final,display
    second=int(value)
    if(work=="+"):
        final =  first + second
        print("Result:", final)
        first=0
        second=0
    elif(work=="-"):
        final =  first - second
        first=0
        second=0
        print("Result:", final)
    elif(work=="x"):
        final =  first * second
        first=0
        second=0
        print("Result:", final)
    elif(work=="÷"):
        final =  first / second
        first=0
        second=0
        print("Result:", final)
    else:
        final=0
        first=0
        second=0
        print("Result:", final)
    result_publish.config(text=final)
    value="0"
    work=""
    display=""
    print("The button is clicked")


#navbar
frame=Frame()
frame.pack(fill="x")
Label(frame, text="Let's Solve the Complex Math Problem", 
      pady=5,font="timesroman 15 bold", border=5, 
      relief="raised",fg="red").pack(side="top",fill="x")
# result_publish=Label(frame, text="", pady=5,font="timesroman 50 bold", border=2,
#        relief="ridge",fg="black", bg="yellow").pack(side="top",fill="x")
result_publish = Label(frame, text="", pady=5, font="timesroman 50 bold",
                       border=2, relief="ridge", fg="black", bg="yellow")
result_publish.pack(side="top", fill="x")



#Top line
number_part=Frame()
number_part.pack(anchor="center")
Button(number_part,text="9", padx=30,pady=10, font="timesroman 25 bold",
        bg="grey",fg="yellow",border="3",relief="raised", command=num_nine).grid(row=1,column=0)
Button(number_part,text="8", padx=30,pady=10, font="timesroman 25 bold",
        bg="grey",fg="yellow",border="3",relief="raised",command=num_eight).grid(row=1,column=1)

Button(number_part,text="7", padx=30,pady=10, font="timesroman 25 bold",
        bg="grey",fg="yellow",border="3",relief="raised",command=num_seven).grid(row=1,column=2)

Button(number_part,text="+", padx=30,pady=10, font="timesroman 25 bold",
        bg="grey",fg="yellow",border="3",relief="raised",command=num_addition).grid(row=1,column=3)
Button(number_part,text="x", padx=30,pady=10, font="timesroman 25 bold",
        bg="grey",fg="yellow",border="3",relief="raised",command=num_multiply).grid(row=1,column=4)



#second line
Button(number_part,text="6", padx=30,pady=10, font="timesroman 25 bold",
        bg="grey",fg="yellow",border="3",relief="raised" ,command=num_six).grid(row=2,column=0)
Button(number_part,text="5", padx=30,pady=10, font="timesroman 25 bold",
        bg="grey",fg="yellow",border="3",relief="raised",command=num_five).grid(row=2,column=1)

Button(number_part,text="4", padx=30,pady=10, font="timesroman 25 bold",
        bg="grey",fg="yellow",border="3",relief="raised",command=num_four).grid(row=2,column=2)

Button(number_part,text="- ", padx=30,pady=10, font="timesroman 25 bold",
        bg="grey",fg="yellow",border="3",relief="raised",command=num_subtraction).grid(row=2,column=3)
Button(number_part,text="÷", padx=30,pady=10, font="timesroman 25 bold",
        bg="grey",fg="yellow",border="3",relief="raised",command=num_division).grid(row=2,column=4)



#third line
Button(number_part,text="3", padx=30,pady=10, font="timesroman 25 bold",
        bg="grey",fg="yellow",border="3",relief="raised",command=num_three).grid(row=3,column=0)
Button(number_part,text="2", padx=30,pady=10, font="timesroman 25 bold",
        bg="grey",fg="yellow",border="3",relief="raised",command=num_two).grid(row=3,column=1)

Button(number_part,text="1", padx=30,pady=10, font="timesroman 25 bold",
        bg="grey",fg="yellow",border="3",relief="raised",command=num_one).grid(row=3,column=2)

Button(number_part,text="0", padx=30,pady=10, font="timesroman 25 bold",
        bg="grey",fg="yellow",border="3",relief="raised",command=num_zero).grid(row=3,column=3)

Button(number_part,text="=", padx=30,pady=10, font="timesroman 25 bold",
        bg="grey",fg="yellow",border="3",relief="raised", command=result).grid(row=3,column=4)


calculator.mainloop()