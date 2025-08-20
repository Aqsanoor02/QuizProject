# from chemistry import chemistry_questions as ch_Q
# # # from mid import startQuiz

# # def chem_quiz():
# #     score=0

# #     for q in ch_Q:
# #         print(f'Q: {q["question"]}')
# #         for ops in q['options']:
# #             print(f'{ops}')
# #         player_ans=input("Enter your answer or 'q' to quit game : ").upper()
# #         if player_ans==q["answer"]:
# #             score+=1
# #             print("Correct answer")
# #         elif player_ans=='Q':
# #             break
# #         # elif player_ans=="R":
# #         #     startQuiz()
# #         else:
# #             print("wrong")
# #     print(f'You scored {score}/{len(ch_Q)}')

# def chem_quiz():
#     while True:
#         score = 0
#         for q in ch_Q:
#             print(f'Q: {q["question"]}')
#             for ops in q['options']:
#                 print(f'{ops}')
#             player_ans = input("Enter your answer or 'q' to quit, 'r' to restart: ").upper()

#             if player_ans == 'Q':
#                 return  
#             elif player_ans == 'R':
#                 print("\nRestarting quiz...\n")
#                 break 
#             elif player_ans == q["answer"]:
#                 score += 1
#                 print("✅ Correct")
#             else:
#                 print("❌ Wrong")

#         else:
#             # Only runs if loop wasn't broken (i.e., no restart)
#             print(f'You scored {score}/{len(ch_Q)}')
#             return  
