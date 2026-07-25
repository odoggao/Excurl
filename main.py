import random
import sys
import time


def print_pause(text, delay=1.5):
    """Prints text and pauses for a realistic game tempo."""
    print(text)
    time.sleep(delay)


def intro():
    print_pause("--- THE CHRONICLES OF ELDON ---")
    print_pause("You wake up at the edge of a dark, whispering forest.")
    print_pause("Your memory is hazy, but you feel a heavy iron key in your pocket.")
    print_pause("Before you lie three paths.")


def get_choice(options):
    """Validates user input based on a dictionary of options."""
    while True:
        choice = input("\nWhat will you do? ").strip().lower()
        if choice in options:
            return options[choice]
        print("Invalid choice. Try typing one of the keywords.")


def forest_path(player_stats):
    print_pause("\nYou step into the shadows of the ancient forest.")
    print_pause("The trees seem to close in behind you.")
    print_pause("Suddenly, a wild goblin springs from the bushes!")

    options = {"1": "fight", "2": "run"}
    print("1. Fight the goblin")
    print("2. Run back to the start")
    action = get_choice(options)

    if action == "fight":
        # Combat simulation using basic math/randomness
        enemy_hp = 15
        print_pause(f"\nYou draw your rusty sword! (Your HP: {player_stats['hp']})")

        while enemy_hp > 0 and player_stats["hp"] > 0:
            player_dmg = random.randint(4, 10)
            enemy_hp -= player_dmg
            print_pause(f"You slash the goblin for {player_dmg} damage!")

            if enemy_hp <= 0:
                print_pause("The goblin collapses. You find a shiny Shield!")
                player_stats["has_shield"] = True
                break

            enemy_dmg = random.randint(2, 6)
            if player_stats["has_shield"]:
                enemy_dmg = max(1, enemy_dmg - 2)
                print_pause(f"Your shield blocks some damage.")

            player_stats["hp"] -= enemy_dmg
            print_pause(
                f"The goblin bites you for {enemy_dmg} damage! (Your HP: {player_stats['hp']})"
            )

        if player_stats["hp"] <= 0:
            game_over("You succumbed to your wounds. The forest claims another soul.")
        else:
            print_pause("With the path cleared, you head back to the crossroads.")
            crossroads(player_stats)

    elif action == "run":
        print_pause("\nYou trip over a root while escaping, losing 2 HP.")
        player_stats["hp"] -= 2
        if player_stats["hp"] <= 0:
            game_over("You died from a clumsy fall. Highly embarrassing.")
        else:
            crossroads(player_stats)


def cave_path(player_stats):
    print_pause("\nYou approach a damp, limestone cave.")
    print_pause("A mystical glowing fountain sits in the center.")

    options = {"1": "drink", "2": "leave"}
    print("1. Drink from the fountain")
    print("2. Leave the cave")
    action = get_choice(options)

    if action == "drink":
        print_pause("\nA warm sensation flows through your veins.")
        print_pause("Your health is fully restored! You feel stronger.")
        player_stats["hp"] = 30
        player_stats["has_elixir"] = True
        print_pause("You safely return to the crossroads.")
        crossroads(player_stats)
    elif action == "leave":
        print_pause("You decide not to risk it and walk back.")
        crossroads(player_stats)


def castle_path(player_stats):
    print_pause("\nYou arrive at the gates of a ruined castle.")
    print_pause("The massive wooden doors are locked tight.")

    options = {"1": "unlock", "2": "leave"}
    print("1. Use the iron key from your pocket")
    print("2. Return to the crossroads")
    action = get_choice(options)

    if action == "unlock":
        print_pause("\nThe key turns with a heavy CLICK.")
        print_pause("Inside sits the legendary Dragon guarding a chest of gold.")

        if player_stats["has_elixir"] and player_stats["has_shield"]:
            print_pause("\nWith your shield raised and the elixir boosting your strength,")
            print_pause("you outmaneuver the dragon and claim the treasure!")
            victory()
        elif player_stats["has_shield"]:
            print_pause("\nYour shield protects you from the first flame breath,")
            print_pause("but you lack the stamina to fight. You are forced to retreat!")
            crossroads(player_stats)
        else:
            print_pause("\nYou have no defense. The dragon incinerates you instantly.")
            game_over("You became dragon ash.")
    elif action == "leave":
        crossroads(player_stats)


def crossroads(player_stats):
    print_pause(f"\n--- CROSSROADS (Current HP: {player_stats['hp']}) ---")
    print("Where do you want to go?")
    print("1. Into the dark Forest")
    print("2. Into the mysterious Cave")
    print("3. Toward the ruined Castle")

    options = {"1": "forest", "2": "cave", "3": "castle"}
    destination = get_choice(options)

    if destination == "forest":
        forest_path(player_stats)
    elif destination == "cave":
        cave_path(player_stats)
    elif destination == "castle":
        castle_path(player_stats)


def victory():
    print_pause("\n=================================")
    print_pause("   VICTORY! YOU WIN THE GAME!   ")
    print_pause("=================================")
    play_again()


def game_over(reason):
    print_pause(f"\nGAME OVER: {reason}")
    play_again()


def play_again():
    options = {"y": True, "n": False}
    print("\nDo you want to play again? (y/n)")
    if get_choice(options):
        main()
    else:
        print("Thanks for playing!")
        sys.exit()


def main():
    # Dynamic state tracking dictionary
    player_stats = {"hp": 20, "has_shield": False, "has_elixir": False}

    intro()
    crossroads(player_stats)


if __name__ == "__main__":
    main()
