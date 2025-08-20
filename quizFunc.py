def quiz(topic):
    while True:
        score = 0
        wrong=0
        ans_count=0
        for q in topic:
            print(f'Q: {q["question"]}')
            for ops in q['options']:
                print(f'{ops}')
            player_ans = input("Enter your answer or 'q' to quit, 'r' to restart: ").upper()
            ans_count+=1
            valid_choices = ['Q', 'R'] + [ops[0] for ops in q['options']]
            if player_ans not in valid_choices:
                print("⚠️ Choose from given options. Question terminated!")
                continue
            if player_ans == 'Q':
                print(f'You anwered questions {ans_count}, You scored {score}, wrong answers = {wrong}')

                return  
            elif player_ans == 'R':
                print("\nRestarting quiz...\n")
                break 
            elif player_ans == q["answer"]:
                score += 1
                print("✅ Correct")
            else:
                wrong+=1
                print("❌ Wrong")

        
        print(f'You anwered questions {ans_count}, You scored {score}, wrong answers = {wrong}')
         
