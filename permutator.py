#numberFreezingFunc transforms your input request into a properly notated permutation (transformation) of a set but from index 0, and transformationMachine uses this permutation on the given list 
def numberFreezingFunc(list, frozen):
    transformation=[]
    for i in range(len(list)):
        transformnum=True
        for j in frozen:
            if j==list[i]:
                transformnum=False
        if transformnum:    
            transformation.append(i)
    return transformation


def transformationMachine(list, transformation):
    if len(transformation)==1:
        return list
    transformation.append(transformation[0])
    for i in range(len(transformation)):
        #sorry for the horrible syntax but python does that to someone.
        placeholder=list[transformation[i]]
        list[transformation[i]]=list[transformation[0]]
        list[transformation[0]]=placeholder
    return list

        
print(transformationMachine(["a","b","c","d"],numberFreezingFunc(["a","b","c","d"],["a","b"])))