import random
dict_values = {
                "2":2, "3":3, "4":4, "5":5,
                "6":6, "7":7, "8":8, "9":9,
                  "10":10, "J":11, "Q":12, "K":13,
                    "A":14
                    }

types_of_card = {"H":"H", "C":"C", "D":"D", "S":"S"}



def create_card(rank:str, suite:str) -> dict:
    if rank not in dict_values or suite not in types_of_card:
        return "error"
    dict_of_card = {"rank":rank, "suite":suite, "value":dict_values[rank]}
    return dict_of_card



def compare_cards(p1_card:dict, p2_card:dict) -> str:
    p1 = p1_card["value"]
    p2 = p2_card["value"]

    if p1 > p2:
        return "p1"
    if p2 > p1:
        return "p2"
    if p1 == p2:
        return "WAR"
    

def create_deck() -> list[dict]:
    card_list = []
    for j in types_of_card:
        for i in dict_values:

            dict_of_all = {"rank":None, "suite":None, "value":None}

            dict_of_all["rank"] = i
            dict_of_all["suite"] = types_of_card[j]
            dict_of_all["value"] = dict_values[i]

            card_list.append(dict_of_all)

    return card_list


def shuffle(deck: list[dict]) -> list[dict]:
    
    for i in range(10):

        result_card = deck

        a = random.randint(0, 51)
        b = random.randint(0,51)

        result_card[a],result_card[b]  = result_card[b],result_card[a]
    
    return result_card




s = shuffle(create_deck())
print(s)