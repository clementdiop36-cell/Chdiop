N = int(input("Entrer N : ")) 
somme = 0 
for i in range(2, N + 1, 2): 
 somme += i
print("Somme des nombres pairs =", somme)