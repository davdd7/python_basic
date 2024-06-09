players = {
    ("Ivan", "Volkin"): (10, 5, 13),
    ("Bob", "Robbin"): (7, 5, 14),
    ("Rob", "Bobbin"): (12, 8, 2)
}


# TODO здесь писать код
def union_list(tup1, tup2):
    player = [player_val for _, player_val in enumerate(tup1)]
    scores = [scores_val for _, scores_val in enumerate(tup2)]
    union = player + scores
    return tuple(union)


new_players_list = list()

for key, value in players.items():
    new_players_list.append(union_list(key, value))

print(new_players_list)
