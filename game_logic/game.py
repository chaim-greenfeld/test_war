from utils.deck import shuffle ,create_deck



def create_player(name:str ="AI") -> dict:
    dic = {"name": name,"hand":[], "won_pile":[] }
    return dic








def init_game() ->dict:
    p1 = create_player()
    p2 = create_player()
    all_cards_rand = shuffle(create_deck())
    x = 26
    p1["hand"] = [all_cards_rand[:25]]
    p2["hand"] = [all_cards_rand[25:]]

    
    return p1, p2
w = init_game()
print(w)








def play_round(player_1:dict, player_2:dict) -> None:
    return None