
import random


def play_game():
     print("=== 欢迎来到石头剪刀布大决战 ===")
     print("规则：输入 1-石头, 2-剪刀, 3-布。输入 q 退出游戏。\n")

     options = ["石头", "剪刀", "布"]


     player_score = 0
     computer_score = 0

     while True:

          player_input = input("请出拳 (1/2/3) 或输入 q 退出: ")

          if player_input == 'q':
               print("\n--- 游戏结束 ---")
               break


          if player_input not in ['1', '2', '3']:
               print("⚠️ 输入无效，请输入数字 1, 2 或 3！\n")
               continue

          player_choice = int(player_input) - 1  # 转换为索引 0, 1, 2
          computer_choice = random.randint(0, 2)  # 电脑随机出拳

          print(f"👉 你出了：{options[player_choice]}")
          print(f"🤖 电脑出了：{options[computer_choice]}")


          if player_choice == computer_choice:
               print("🤝 结果：平局！\n")

          elif (player_choice == 0 and computer_choice == 1) or \
                  (player_choice == 1 and computer_choice == 2) or \
                  (player_choice == 2 and computer_choice == 0):
               print("🎉 结果：你赢了！太棒了！")
               player_score += 1

          else:
               print("💀 结果：你输了...再接再厉！")
               computer_score += 1

          print(f"【当前比分】 你: {player_score} | 电脑: {computer_score}\n")

     print(f"最终战绩 -> 你赢了 {player_score} 局，电脑赢了 {computer_score} 局。")

if __name__ == "__main__":
     play_game()
