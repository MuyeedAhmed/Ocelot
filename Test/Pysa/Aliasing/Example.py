


def kmeans1(name):
    return f"Hello, {name}!"

def kmeans2(name):
    return f"Hello, {name}! 2"



def run(k):
    if k == 1:
        anewkmeans = kmeans1
    else:
        anewkmeans = kmeans2
    name = input("")
    nname = anewkmeans(name)

    print(nname)

run(2)

