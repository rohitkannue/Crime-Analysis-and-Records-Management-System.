from random import randint
TRAIN_SET_LIMIT = 1000
TRAIN_SET_COUNT = 100
from sklearn.linear_model import LinearRegression

TRAIN_INPUT = list()
TRAIN_OUTPUT = list()
for i in range(TRAIN_SET_COUNT):
    a = randint(0, TRAIN_SET_LIMIT)
    print(a)
    b = randint(0, TRAIN_SET_LIMIT)
    c = randint(0, TRAIN_SET_LIMIT)
    op = a + (2*b) + (3*c)
    print("==================================")
    print(op)
    print("----------------------------------")
    TRAIN_INPUT.append([a, b, c])


    print("************************************")
    print(TRAIN_OUTPUT.append(op))
predictor = LinearRegression(n_jobs=-1)
print(predictor)
predictor.fit(X=TRAIN_INPUT, y=TRAIN_OUTPUT)