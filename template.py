from jinja2 import Environment, FileSystemLoader, select_autoescape
import random
import os


def main():
    env = Environment(
        loader=FileSystemLoader('.'),
        autoescape=select_autoescape(['html'])
    )
    template = env.get_template('template.html')
    os.makedirs("characters", exist_ok=True)
    quantity_characters = int(input("Введите количество персонажей: "))
    for number in range(quantity_characters):
        character_name = input("Введите имя для вашего персонажа: ")
        races = ["Человек","Эльф","Орк","Гоблин"]
        character_race = int(input("Выберите рассу для своего персонажа 1-Человек, 2-Эльф, 3-Орк, 4-Гоблин: "))
        classes = ["Охотник","Убийца","Бард","Воин","Маг"]
        character_class = int(input("Выберите класс для своего персонажа 1-Охотник, 2-убийца, 3-Бард, 4-Воин, 5-Маг: "))
        clases_base = {
            "Маг": {
                "skills": ['Стрела ледяного огня', 'Снятие проклятия', 'Огненный взрыв', 'Обледенение', 'Ледяное копье', 'Конус холода', 'Прилив сил', 'Морозный доспех'],
                "strength": random.randint(1,3),
                "agility": random.randint(1,3),
                "intelligence": 15,
                "luck": random.randint(1,3),
                "temper": random.randint(1,3),
                "image": "../images/wizard.png"
            },
            "Воин": {
                "skills": ['Блок щитом', 'Казнь', 'Рывок', 'Боевой крик', 'Вихрь', 'Парирование', 'Мощный удар', 'Глубокие раны'],
                "strength": 15,
                "agility": random.randint(1,3),
                "intelligence": random.randint(1,3),
                "luck": random.randint(1,3),
                "temper": random.randint(1,3),
                "image": "../images/warrior.png"
            },
            "Бард": {
                "skills": ['Аккорды ветра', 'Аккорды воды', 'Исцеление', 'Соната жизни', 'Пауза', 'Плач сирен', 'Песнь ветра', 'Реквием'],
                "strength": random.randint(1,3),
                "agility": random.randint(1,3),
                "intelligence": random.randint(1,3),
                "luck": random.randint(1,3),
                "temper": 15,
                "image": "../images/bard.wedp"
            },
            "Убийца": {
                "skills": ['Отравление', 'Взлом замка', 'Подлый трюк', 'Исчезновение', 'Ложный выпад', 'Внезапный удар', 'Ошеломление', 'Спринт'],
                "strength": random.randint(1,3),
                "agility": 15,
                "intelligence": random.randint(1,3),
                "luck": random.randint(1,3),
                "temper": random.randint(1,3),
                "image": "../images/assasin.png"
            },
            "Охотник": {
                "skills": ['Верный выстрел', 'Чародейский выстрел', 'Стенающая стрела', 'Стрелы ветра', 'Призыв питомца', 'Глаз зверя', 'Осветительная ракета', 'Приручение животного'],
                "strength": random.randint(1,3),
                "agility": random.randint(1,3),
                "intelligence": random.randint(1,3),
                "luck": 15,
                "temper": random.randint(1,3),
                "image": "../images/archer.png"
            }
        }
        skills = clases_base[classes[character_class-1]]["skills"]
        random_skills = random.sample(skills,3)
        rendered_page = template.render(
            name=character_name, 
            race=races[character_race-1],
            character_class=classes[character_class-1],
            strength = clases_base[classes[character_class-1]]["strength"],
            agility = clases_base[classes[character_class-1]]["agility"],
            intelligence = clases_base[classes[character_class-1]]["intelligence"],
            luck = clases_base[classes[character_class-1]]["luck"],
            temper = clases_base[classes[character_class-1]]["temper"],
            image = clases_base[classes[character_class-1]]["image"],
            first_skill = random_skills[0],
            second_skill = random_skills[1],
            third_skill = random_skills[2]
        )

        with open(f'characters/index{number + 1}.html', 'w', encoding="utf8") as file:
            file.write(rendered_page)

            
if __name__ == '__main__':
    main()