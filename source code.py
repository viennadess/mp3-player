import os
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "hide"
import pygame


def play_music(folder, song_name):

    file_path = os.path.join(folder, song_name)

    if not os.path.exists(file_path):
        print("File not found")
        return

    pygame.mixer.music.load(file_path)
    pygame.mixer.music.play()

    print(f"\nNow playing {song_name}")
    print("Commands: [P]ause, [R]esume, [E]nd, [L]oop, [V]olume") #[S]huffle, [Q]ueue,

    while True:

        command = input("> ").upper()
        if command == "P":
            pygame.mixer.music.pause()
            print("Paused")
        elif command == "R":
            pygame.mixer.music.unpause()
            print("Resume")
        elif command == "L":
            pygame.mixer.music.play(-1)
            print("Looping")
        elif command == "V":
            startvolume: float = float(input("Enter Volume (0-100): "))
            volume = startvolume/100
            if 0 <= startvolume <= 100:
                pygame.mixer.music.set_volume(volume)
                print("Volume set to " + str(startvolume))
            elif 0 >= startvolume >= 100:
                print("Volume out of range")
            else:
                print("Invalid character")
        elif command == "E":
            pygame.mixer.music.stop()
            print("Ended song")
            return
        else:
            print("Invalid command")

def main():

    try:
        pygame.mixer.init()
    except pygame.error as e:
        print("Audio initialization failed:", e)
        return

    folder = "music"

    if not os.path.isdir(folder):
        print(f"Folder {folder} not found")
        return

    music_files = [file for file in os.listdir(folder) if file.endswith((".mp3",  ".ogg", ".wav"))]

    
    if not music_files:
        print("No valid files found, please place them inside the music folder.\n For example: .mp3, .ogg, or .wav")

    while True:
        print("-~ My Music Terminal ~-")
        print("My song list:")

        for index, song in enumerate(music_files, start=1):
            print(f"{index}. {song}")

        choice_input = input("\nEnter the song # to play (or 'Q' to quit): ")

        if choice_input.upper() == "Q":
            print("Bye!")
            break

        if not choice_input.isdigit():
            print("Enter a valid number")
            continue

        choice = int(choice_input) - 1

        if 0 <= choice < len(music_files):
            play_music(folder, music_files[choice])
        else:
            print("Invalid choice")




if __name__ == "__main__":
    main()

