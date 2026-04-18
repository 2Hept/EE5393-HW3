from fractions import Fraction
from binary_fractions import Binary

# ----------------------------------------
# Gate operations
# ----------------------------------------

def NOT(x):
    return 1 - x

def AND(x, y):
    return x * y


# ----------------------------------------
# Expression rendering
# ----------------------------------------

#ai

print("Schoastic Logic for 0.8881188:")
P0_4 = 0.4
P0_5 = 0.5
w1 = NOT(P0_4)
w2 = AND(w1, P0_4)
w3 = AND(w2, P0_4)
w4 = NOT(w3)
w5 = AND(w4, w1)
w6 = AND(w5, P0_4)
w7 = AND(w6, P0_5)
w8 = AND(w7, P0_5)
w9 = AND(w8, P0_5)
w10 = NOT(w9)
w11 = AND(P0_4, P0_4)
w12 = AND(w11, P0_5)
w13 = NOT(w12)
w14 = AND(w10, w13)
w15 = AND(w14, P0_5)
w16 = AND(w15, P0_5)
w17 = AND(w16, P0_5)
w18 = NOT(w17)
ans = w18

print(ans)

#aii
print("Schoastic Logic for 0.2119209:")
P0_4 = 0.4
P0_5 = 0.5

w1 = NOT(P0_4)
w2 = AND(P0_5, w1)
w3 = AND(w2, P0_4)
w4 = NOT(w3)
w5 = AND(P0_4, P0_5)
w6 = AND(w5, P0_4)
w7 = AND(w6, P0_4)
w8 = AND(w7, P0_4)
w9 = AND(w8, P0_4)
w10 = NOT(w9)
w11 = AND(P0_4, w10)
w12 = NOT(w11)
w13 = AND(w4, w12)
w14 = AND(w13, P0_4)
ans = w14
print(ans)

#aiii
print("Schoastic Logic for 0.5555555:")
P0_4 = 0.4
P0_5 = 0.5
w1 = AND(P0_4, P0_4)
w2 = AND(w1, P0_4)
w3 = NOT(w2)
w4 = NOT(P0_4)
w5 = AND(w3, w4)
w6 = AND(w5, P0_5)
w7 = AND(w6, P0_5)
w8 = AND(w7, P0_5)
w9 = NOT(w8)
w10 = AND(w1, P0_5)
w11 = NOT(w10)
w12 = AND(P0_5, P0_5)
w13 = AND(w12, P0_5)
w14 = NOT(w13)
w15 = AND(w11, w14)
w16 = AND(w15, P0_5)
w17 = NOT(w16)
w18 = AND(w9, w17)
ans = w18
print(ans)


#bi
print("Schoastic Binary Logic for 0.1011111:")
h = 0.5

w1 = h
w2 = NOT(AND(h, NOT(w1)))
w3 = NOT(AND(h, NOT(w2)))
w4 = NOT(AND(h, NOT(w3)))
w5 = NOT(AND(h, NOT(w4)))
w6 = AND(h, w5)
ans = NOT(AND(h, NOT(w6)))
b_ans = Binary(ans)
print(b_ans)


#bii
print("Schoastic Binary Logic for 0.1101111:")
h = 0.5

w1 = h
w2 = NOT(AND(h, NOT(w1)))
w3 = NOT(AND(h, NOT(w2)))
w4 = NOT(AND(h, NOT(w3)))
w5 = AND(h, w4)
w6 = NOT(AND(h, NOT(w5)))
ans = NOT(AND(h, NOT(w6)))
b_ans = Binary(ans)
print(b_ans)


#biii

print("Schoastic Binary Logic for 0.1010111:")
h = 0.5
h = 0.5

w1 = h
w2 = NOT(AND(h, NOT(w1)))
w3 = NOT(AND(h, NOT(w2)))
w4 = AND(h, w3)
w5 = NOT(AND(h, NOT(w4)))
w6 = AND(h, w5)
ans = NOT(AND(h, NOT(w6)))
b_ans = Binary(ans)
print(b_ans)
