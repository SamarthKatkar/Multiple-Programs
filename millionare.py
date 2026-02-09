question =[
           ["a.Who is prime minister of india now?","Samarth Katkar","Modi","Rahul Gandhi","Amit Shah",2],
           ["b.What is the capital of USA?","Delhi","california","London","New York",4],
           ["c.Highest peak of earth?","Mount Fugi","Mount everest","kalsubai","Himalayas",2],
           ["d.Which country has the largest population?","China","Pakistan","India","Russia",3]
]
prices=[5000,10000,15000,20000]
i=0

for question in question:
    
    print(question[0])
    print(f"1.{question[1]}")
    print(f"2.{question[2]}")
    print(f"3.{question[3]}")
    print(f"4.{question[4]}")
    
    a=int(input("Choose Your option. (1,2,3,4)\n"))
    if (question[5]==a):
        print("Correct")
    else:
        print(f"Incorrect, correct was {question[2]} ")
        print("better luck next time")
        break     
    print(f"You won {prices[i]}\n") 
    i+=1 
          