import requests 

print("Salut j ai une blague pour toi\n") 

while True: # while sa saire a faire une boucle avec des condition grace au replay si utilisateur fait o
    url = "https://official-joke-api.appspot.com/random_joke" # on importe API de la blague

    response = requests.get(url) # pour a envoyer une request API 

    if response.status_code == 200: # pour avoir une reponse de API si on resoin il donne la reponse il passe a if si non sa passe vers else pour qui affiche erreur
        data = response.json()

    # on va recuperer les donner setup et punchline pour les donner data pour qui convertie en texte
        setup = data["setup"] 
        punchline = data["punchline"]
    # les donner en texte grasse au data on va laffciher 
        print("blague :", setup) 
        print("réponse :", punchline)
    else:
        # la réponse de l'api a une erreur
        print("erreur...")

    # propose a utilisateur de continuer la blague avec input il peut choisir d'avoir une autre blague grace a la boucle sois de sortir et stop le script 
    replay = input("Voulez-vous une autre blague ? (o/n) ")
    if replay.lower() != 'o': # replay va permertre de relancer le script grace a while True si utilisateur fair o si non il sort de la boucle
        print("merci de mavoir ecouter ma blague")
        break #stop le script

  
