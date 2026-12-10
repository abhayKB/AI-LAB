from itertools import product

print("P Q R | P<->Q | Q&R | ~P->R | KB")

models = []

for P, Q, R in product([False, True], repeat=3):

    s1 = (P == Q)
    s2 = Q and R
    s3 = (P or R)

    KB = s1 and s2 and s3

    print(P, Q, R, "|", s1, "|", s2, "|", s3, "|", KB)

    if KB:
        models.append((P, Q, R))

print("\nModels of KB:", models)

print("KB entails Q:", all(Q for P, Q, R in models))

print("KB entails P -> Q:",
      all((not P or Q) for P, Q, R in models))

print("KB entails R -> Q:",
      all((not R or Q) for P, Q, R in models))