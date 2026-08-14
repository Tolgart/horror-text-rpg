from game.player import Player

player1 = Player('Игрок 1', 100, 100, 20, 10)
player2 = Player('Игрок 2', 100, 100, 20, 10)

while player1.is_alive() and player2.is_alive():
    player1.attack(player2)
    if player2.is_alive():
        player2.attack(player1)

