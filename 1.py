team_scores = {
    "Динамо": 68,
    "Шахтар": 74,
    "Зоря": 55,
    "Ворскла": 49,
    "Колос": 41,
    "Дніпро-1": 61,
    "Металіст": 30,
    "Кривбас": 52,
    "Рух": 35,
    "Полісся": 65
}

print("    Турнірна таблиця")
for team, score in team_scores.items():
    print(f"Команда: {team}, Очки: {score}")
# Сортуємо словник за очками

sorted_teams = sorted(team_scores.items(), key=lambda item: item[1], reverse=True)

champion_name = sorted_teams[0][0]
champion_score = sorted_teams[0][1]

print(f"🏆 Чемпіон: {champion_name} (Очки: {champion_score})")

# б) Назви команд, які посіли друге і третє місця
second_place_name = sorted_teams[1][0]
second_place_score = sorted_teams[1][1]

third_place_name = sorted_teams[2][0]
third_place_score = sorted_teams[2][1]

print(f"🥈 Друге місце: {second_place_name} (Очки: {second_place_score})")
print(f"🥉 Tретє місце: {third_place_name} (Очки: {third_place_score})")