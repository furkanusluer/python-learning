players = {
    '1' : {
        "id" : 1,
        "name" : "Cristiano RONALDO",
        "yearOfBirth" : 1985,
        "nationality" : "Portugal",
        "current_team" : "Portugal",
        "history" : "Juventus, Real Madrid, Portugal"
    },
    '2' : {
        "id" : 2,
        "name" : "Lionel MESSİ",
        "yearOfBirth" : 1987,
        "nationality" : "Argentina",
        "current_team" : "Barcelona",
        "history" : "Barcelona, Argentina, Portugal"
    }}


# id = input("aramak istediğiniz oyuncu id'si: ")
# player = players.get(id)

# print(f"name: {player.get("name")}")

id = input("silmek istediğiniz oyuncunun id'si: ")
players.pop(id)
print(players)
