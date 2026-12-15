import datetime

# def get_age(player):
#     now = datetime.datetime.now()
#     return now.year - player.age['birth_year']

def get_average_score(player):
    return sum(player['scores']) / len(player['scores'])

virat = {
    'first_name': 'Virat',
    'last_name': 'Kohli',
    'scores': [],
    'birth_year': 1988
}

virat['scores'].append(80)
virat['scores'].append(70)
virat['scores'].append(100)

# print(get_age(virat))
print(get_average_score(virat))

david = {
    'first_name': 'David',
    'last_name': 'Warner',
    'scores': [],
    'birth_year': 1986
}

david['scores'].append(40)
david['scores'].append(50)
david['scores'].append(60)

# print(get_age(david))
print(get_average_score(david))
