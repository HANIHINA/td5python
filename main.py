from maths.operations import addition, soustraction, multiplication
from maths.statistiques import moyenne, maximum, minimum
from utils.string_utils import inverser_chaine, compter_mots
import requests

# operações
print(addition(2, 3))
print(soustraction(10, 5))
print(multiplication(4, 3))

# lista
n = [10, 20, 30, 40, 50]
print(moyenne(n))
print(maximum(n))
print(minimum(n))

# string
text = "Bonjour tout le monde"
print(inverser_chaine(text))
print(compter_mots(text))


def tester_requete(url):
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            print("OK")
            print(response.text[:200])
        else:
            print("Erreur HTTP")
    except Exception as e:
        print("Erreur:", e)