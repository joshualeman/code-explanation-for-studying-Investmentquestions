import random  # Det låter mig blanda frågorna i en slumpmässig ordning varje gång spelet körs. Det är kopplat till "random.shuffle".
from questions.questions_class import Question # Här använder jag basklassen "Question", som innehåller grundstrukturen för hur frågorna fungerar, för att bygga min egen klass.

class InvestmentQuestions(Question): # Här skapar jag en ny klass som heter "InvestmentQuestions", och använder klanssen "Question" som grund. "InvestmentQuestions" tar strukturen och funktionerna från "Question" för att skapa min egen typ av investeringsfrågor.
    def __init__(self): # Startar frågorna och körs automatisk när ett objekt skapas.
        super().__init__() # Använder strukturen från "Question" så att man inte behöver skriva om den igen. Utan den raden skulle min nya klass inte ha de grundläggande skaer som redan finns i "Questions", till exempel hur man sparar frågor eller hur man hanterar svar.
        self.questions = [ # Här sparar jag alla frågor i quizet i en lista [] med "dictionaries (ordböcker)", där varje fråga har sin text ("question"), sina alternativ ("options") och sitt svar ("answer").
            {
                "question": "Vilket svenskt företag är känt för sin musikstreamingtjänst och har investerat i AI-ljudteknik?",
                "options": ["A) Klarna", "B) Spotify", "C) Volvo", "D) Ericsson"],
                "answer": "B) Spotify"
            },
            {
                "question": "Vilket svenskt företag investerar i 5G-nätverk och telekomlösningar?",
                "options": ["A) IKEA", "B) Volvo", "C) Ericsson", "D) Sandvik"],
                "answer": "C) Ericsson"
            },
            {
                "question": "Vilket svenskt bilföretag ägs delvis av kinesiska Geely?",
                "options": ["A) Saab", "B) Scania", "C) Polestar", "D) Volvo"],
                "answer": "D) Volvo"
            },
            {
                "question": "Vilket tyskt företag äger bilmärkena Audi och Porsche?",
                "options": ["A) Mercedes", "B) Volkswagen", "C) BMW", "D) Opel"],
                "answer": "B) Volkswagen"
            },
            {
                "question": "Vilket nederländskt företag är världsledande inom chipstillverkning?",
                "options": ["A) ASML", "B) Philips", "C) Shell", "D) Unilever"],
                "answer": "A) ASML"
            },
            {
                "question": "Vilket franskt företag äger Louis Vuitton och Dior?",
                "options": ["A) Chanel", "B) Hermès", "C) LVMH", "D) Cartier"],
                "answer": "C) LVMH"
            },
            {
                "question": "Vilket amerikanskt företag äger YouTube?",
                "options": ["A) Meta", "B) Google", "C) Microsoft", "D) Netflix"],
                "answer": "B) Google"
            },
            {
                "question": "Vilket amerikanskt företag är världens största elbilstillverkare?",
                "options": ["A) Ford", "B) Tesla", "C) Rivian", "D) Lucid Motors"],
                "answer": "B) Tesla"
            },
            {
                "question": "Vilket kinesiskt företag äger e-handelsplattformen Alibaba?",
                "options": ["A) Tencent", "B) JD.com", "C) Baidu", "D) Alibaba"],
                "answer": "D) Alibaba"
            },
            {
                "question": "Vilket amerikanskt företag grundades av Jeff Bezos 1994?",
                "options": ["A) eBay", "B) Amazon", "C) PayPal", "D) Microsoft"],
                "answer": "B) Amazon"
            }
        ]

    def play(self): # Den här funktion eller metod i klassen är den som kör spelet.
        print("💸 Välkommen till Investerings-Quizet! 💸") # Det här visar ett välkomstmeddelande
        print("Är du redo att visa vad du kan om världens största företag?") # Det här visar ett välkomstmeddelande
        
        ready = input("Svara 'ja' för att börja eller 'nej' för att avsluta: ").lower() # ".lower" koverterar texten till små bokstäver så att det fungerar även om användaren skriver "Ja" eller "JA". Om svaret är inte "ja" avslutas spelet.
        if ready != "ja":
            print("Okej, kanske nästa gång! 👋")
            return

        print("\nToppen! Då kör vi igång!\n")
        random.shuffle(self.questions) #Detta blandar ordninggen på frågorna slumpmässigt, så att spelet inte blir likadant varje gång.
        score = 0 # Variabel.

        # Det här visar frågan och dess alternativ.
        for q in self.questions: # Den här raden startar en loop som går igenom alla frågor i "self.questions". "q" är en variabel som representerar en enskild fråga i taget medan loopen går igenom listan. "self.questions" är listan där alla quizfrågor finns.
            print("\n" + q["question"]) # "q[question]" hämtar texten för den aktuella frågan. "\n" lägger till en tom rad före frågan, så det ser mer ordnat ut på skärmen. "print()" visar frågan.
            for option in q["options"]: # Varje fråga har flera svarsalternativ (en lista under nyckeln "options"). Denna loop går igenom alla alternativ för den aktuella frågan.
                print(option) # Visar varje alternativ under frågan.

            answer = input("Skriv ditt svar (t.ex. A, B, C eller D): ").upper() # "input(...)" visar ett meddelande på skärmen och väntar på att spelaren skriver något. ".upper()" gör allt som spelaren skrev till stora bokstäver. Här sparas spelarens svar i variabeln "answer".
            if answer in q["answer"]: # Innehåller det rätta svaret på frågan, t.ex. "B) Spotify". "in" kollar om bokstaven som spelaren skrev i "answer" finns i det rätta svaret.
                print("Rätt! ✅") 
                score += 1 # Lägger till 1 poäng till variabeln "score".
            else: # Betyder "annars". Det körs om spelaren hade fel.
                print(f"Fel! ❌ Rätt svar är: {q['answer']}") # Det här visar ett fel meddelande. "Rätt svar är: {q['answer']}" här visas det rätta svaret.

        print(f"\nDu fick {score} av {len(self.questions)} poäng! 👏") # Raden visar spelarens slutpoäng. "f" låter oss sätta in variabler direkt i texten med "{}". "\n" betyder ny rad. "{score}" här visas antalet rätta svar som spelaren fick. "{len(self.questions)}" = len() betyder "längd" och räknar hur mpnga frågor det finns totalt.

# Vad skulle hände om vi ta bort den här del?↴ Spelet skulle fortfarande fungera, men det skulle inte starta automatisk. Man måste alltid skriva "quiz.play()" istället.
if __name__ == "__main__": # Den här delen gör att spelet bara startar när jag kör filen direkt inte om någon annan fil använder den.
    quiz = InvestmentQuestions() # Sedan skapas spelet "quiz".
    quiz.play() # Och här startar jag själva spelet.