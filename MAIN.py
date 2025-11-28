import random
import time  # Для небольшой задержки, чтобы текст было удобнее читать

# --- Константы и данные игры ---

# Параметры игрока
PLAYER_START_HEALTH = 100
PLAYER_ATTACK_POWER = 15

# Виды врагов
ENEMIES = [
    {"name": "Гоблин", "health": 30, "attack": 5, "score_value": 10},
    {"name": "Орк", "health": 60, "attack": 10, "score_value": 25},
    {"name": "Дракон", "health": 150, "attack": 25, "score_value": 100}
]


# --- Функции игры ---

def display_status(player_hp, enemy_name, enemy_hp):
    """Отображает текущее состояние игрока и врага."""
    print("-" * 30)
    print(f"Ваше здоровье: {player_hp}")
    print(f"Здоровье {enemy_name}: {enemy_hp}")
    print("-" * 30)


def battle(player_hp, player_attack, enemy):
    """
    Реализует пошаговую механику боя.
    Возвращает (обновленное_здоровье_игрока, победа_игрока_или_нет).
    """
    current_enemy_name = enemy["name"]
    current_enemy_health = enemy["health"]
    current_enemy_attack = enemy["attack"]

    print(f"nВы встретили {current_enemy_name}!")
    time.sleep(1)

    while player_hp > 0 and current_enemy_health > 0:
        display_status(player_hp, current_enemy_name, current_enemy_health)

        # Ход игрока
        action = input("Ваш ход: (атака) -> ").lower()
        if action == "атака":
            damage_dealt = random.randint(player_attack - 5, player_attack + 5)  # Небольшой разброс урона
            current_enemy_health -= damage_dealt
            print(f"Вы атаковали {current_enemy_name} и нанесли {damage_dealt} урона.")
            time.sleep(0.8)
        else:
            print("Неизвестное действие. Вы пропустили ход.")
            time.sleep(0.8)

        # Проверка, жив ли враг после атаки игрока
        if current_enemy_health <= 0:
            print(f"{current_enemy_name} повержен!")
            return player_hp, True  # Игрок победил

        # Ход врага (если он еще жив)
        enemy_damage_dealt = random.randint(current_enemy_attack - 3,
                                            current_enemy_attack + 3)  # Небольшой разброс урона врага
        player_hp -= enemy_damage_dealt
        print(f"{current_enemy_name} атаковал вас и нанес {enemy_damage_dealt} урона.")
        time.sleep(0.8)

        # Проверка, жив ли игрок после атаки врага
        if player_hp <= 0:
            print("Вы были повержены...")
            return player_hp, False  # Игрок проиграл

    return player_hp, False  # Должно быть достигнуто только если player_hp <= 0


def main_game():
    """Основной цикл игры."""
    player_health = PLAYER_START_HEALTH
    player_score = 0

    print("Добро пожаловать в минимальное Текстовое РПГ!")
    print("Ваша цель - набрать как можно больше очков, побеждая врагов.")
    print("Удачи, герой!n")
    time.sleep(2)

    while player_health > 0:
        # Выбираем случайного врага
        enemy_to_fight = random.choice(ENEMIES)

        # Начинаем бой
        player_health, player_won_battle = battle(player_health, PLAYER_ATTACK_POWER, enemy_to_fight)

        if player_won_battle:
            score_gained = enemy_to_fight["score_value"]
            player_score += score_gained
            print(f"Вы получили {score_gained} очков.")
            print(f"Текущий счет: {player_score}")
            time.sleep(1.5)

            # Предложение продолжить или закончить игру
            choice = input("Хотите продолжить приключения (да/нет)? ").lower()
            if choice != "да":
                print("Вы решили закончить свое приключение. Молодцы!")
                break  # Выход из основного цикла игры
        else:
            # Игрок проиграл бой (условие поражения)
            break  # Выход из основного цикла игры, так как player_health <= 0

    print("n--- ИГРА ОКОНЧЕНА ---")
    print(f"Ваш финальный счет: {player_score}")
    print("Спасибо за игру!")
# Запуск игры
if __name__ == "__main__":
    main_game()

