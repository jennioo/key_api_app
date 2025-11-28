import requests
api_key = "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzUxMiIsImtpZCI6IjI4YTMxOGY3LTAwMDAtYTFlYi03ZmExLTJjNzQzM2M2Y2NhNSJ9.eyJpc3MiOiJzdXBlcmNlbGwiLCJhdWQiOiJzdXBlcmNlbGw6Z2FtZWFwaSIsImp0aSI6IjJmNTg2NjFiLTNhMzUtNDAyYi1iNzExLWM3N2I0YTZiNzk2MCIsImlhdCI6MTc2NDAwMTY4Nywic3ViIjoiZGV2ZWxvcGVyLzZhOTU1YTBkLTM4OWUtNzFjYy1jYzZiLWU1ZDJiZTVkMDkzNCIsInNjb3BlcyI6WyJyb3lhbGUiXSwibGltaXRzIjpbeyJ0aWVyIjoiZGV2ZWxvcGVyL3NpbHZlciIsInR5cGUiOiJ0aHJvdHRsaW5nIn0seyJjaWRycyI6WyIxNDMuMTA1LjE3NC4yNDkiXSwidHlwZSI6ImNsaWVudCJ9XX0.GtXF4CRXv8_bl6SL96gWNwymnNZcaaRHuMTYz-RKxC-HTaSFTbr6sgCyVcLSgq0qIIXzntX2uKZAu1R6kQR_yg "  # Replace with your actual API key
url = "https://api.clashroyale.com/v1/cards"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"  # Example of another common header
}

response = requests.get(url, headers=headers)

def main(characters):
    name_choice = input("Enter a character to get some info them:").strip().lower().capitalize()
        
    found = False
    for character in characters:
        if character["name"] == name_choice:
            found = True

            for key, value in character.items():
                print(f"{key} : {value}")
            break


        if not found:
            print("Character not found!")

    answer= input("Will you like to explore more? (Y)es or (N)o:").strip().lower()
    if answer == "y":
        main(characters)

    elif answer == "n":
        print("Byee see you next time!🥲")
        #break

    else:
            print("Invalid input, please enter Y or N")

        
def sub_main():
    print("Hey you Clash Royale gamer")
    print("Welcome\nI see you want to get some info about the game character. That's cool")

    status_code = "Status:", response.status_code
    print("\nYou're good to go!")
    the_dict=(response.text)

    data = response.json()
    characters = data["items"]

    print(f"We have a total number of {len(characters)} characters\n Do you want to see them?")
    user_input =input("(Y)es or (No) :").strip().lower()
    if user_input == "y":
        print("All characters names:")
        for character in characters:
            print("-", character["name"])
        main(characters)
        
    else:
      main(characters)

sub_main()


try:
    response = requests.get(url, headers=headers)
    response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)
    data = response.json()
    
except requests.exceptions.RequestException as e:
    print(f"An error occurred: {e}")
            
