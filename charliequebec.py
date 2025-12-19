n = int(input())

A = 'Alpha'
B = 'Bravo' 
C = "Charlie"
D = "Delta"
E = "Echo" 
F = "Foxtrot"
G = "Golf"
H = "Hotel"
I = "India"
J = "Juliet"
K = "Kilo"
L = "Lima"
M = "Mike"
N = "November"
O = "Oscar"
P = "Papa" 
Q = "Quebec"
R = "Romeo"
S = "Sierra"
T = "Tango"
U = "Uniform"
V = "Victor"
W = "Whiskey"
X = "Xray"
Y = "Yankee"
Z = "Zulu"

SIMPLE = {'A':A, 'B':B, 'C':C, 'D': D, 'E' : E, 'F' : F, 'G' : G, 'H' : H, 'I' : I, 'J':J,'K':K,'L':L,'M':M,'N':N,'O':O,'P':P,'Q':Q,'R':R,'S':S,'T':T,'U':U,'V':V,'W':W, 'X':X, 'Y':Y, 'Z':Z}
for i in range(n):
    t = int(input())
    for i in range(t):
        phrase = input()
        result = []
        for char in phrase:
            if char.isalpha():
                result.append(SIMPLE[char.upper()])
                   
    print(" ".join(result))

'''

2 
2 
Code Quest 
Rocks 
1 
Lockheed




'''