from mathQs import math_questions as m_Q
from general_knowledge import general_knowledge_questions as gk_Q
from physics import physics_questions as phy_Q
from chemistry import chemistry_questions as ch_Q
from quizFunc import quiz

try:
    def startQuiz():
        print("Welcome to the Quiz Game".upper())
        print("Choose any topic from below:-")
        quiz_topics=['1. Math quiz', '2. GK Quiz', '3. Physics Quiz','4. Chemistry quiz','6. Enter "q" to Quit', '7. Enter "r" to Restart']
        for topic in quiz_topics:
            print(topic)
        user_choice=input("Enter topic number to start game, enter 'r' to restart and 'q' to quit the game: ").upper()
        
        
        if user_choice=='R':
            
            startQuiz()
            
        elif user_choice=='1':
            quiz(m_Q)
        elif user_choice=='2':
            quiz(gk_Q)
        elif user_choice=='3':
            quiz(phy_Q)
        elif user_choice=='4':
            quiz(ch_Q)
        elif user_choice=='Q':
            print("return")
            

except NameError:
    print("Not found")
except:
    print("Error")




startQuiz()

