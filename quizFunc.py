def quiz(topic):
    while True:
        score = 0
        wrong=0
        ans_count=0
        n=1
        for q in topic:
            
            print(f'Q{n}: {q["question"]}')
            for ops in q['options']:
                print(f'{ops}')
            player_ans = input("Enter your answer or 'q' to quit, 'r' to restart: ").upper()
            ans_count+=1
            valid_choices = ['Q', 'R'] + [ops[0] for ops in q['options']]
            if player_ans not in valid_choices:
                print("⚠️ Choose from given options. Question terminated!")
                continue
            if player_ans == 'Q':
                print(f'Quiting... \nYou anwered questions {ans_count-1}, You scored {score}, wrong answers = {wrong}')

                return  
            elif player_ans == 'R':
                print("\nRestarting quiz...\n")
                print(f'You anwered questions {ans_count-1}, You scored {score}, wrong answers = {wrong}')
                quiz(topic) 
            elif player_ans == q["answer"]:
                score += 1
                print("✅ Correct")
            else:
                wrong+=1
                print("❌ Wrong")
            n+=1
        break
        
    print(f'You anwered questions {ans_count}, You scored {score}, wrong answers = {wrong}')
         
