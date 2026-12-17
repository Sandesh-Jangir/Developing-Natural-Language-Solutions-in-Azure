# FUNCTION TO FETCH MY AZURE FOUNDRY TOOLS API KEY
def getKey():
    with open('.key.txt', 'r') as f:
        return f.read()
getKey()