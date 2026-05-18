def scoreachieved(tup):
    result={}
    for record in tup:
        player,level,score=record
        if player in result:
            result[player]+=score
        else:
            result[player]=score
    print(result)
n1=eval(input())
scoreachieved(n1)                