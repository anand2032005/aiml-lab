import math

def minimax(curDepth,nodeIndex,targetDepth,maxTurn,scores):
    if curDepth == targetDepth:
        return scores[nodeIndex]
    
    if maxTurn:
        return max(minimax(curDepth+1,nodeIndex*2,targetDepth,False,scores),minimax(curDepth+1,nodeIndex*2+1,targetDepth,False,scores))
    else:
        return min(minimax(curDepth+1,nodeIndex*2,targetDepth,True,scores),minimax(curDepth+1,nodeIndex*2+1,targetDepth,True,scores))

scores = [3, 5, 2, 9, 12, 5, 23, 23]
treeDepth = math.log(len(scores), 2)
print("The optimal value is : ", end = "")
print(minimax(0,0,treeDepth,True,scores))

MAX,MIN = 1000,-1000
def alpha_beta(curDepth,nodeIndex,maxTurn,scores,alpha,beta):
    if curDepth == 3:
        return scores[nodeIndex]
    
    if maxTurn:
        best = MIN
        for i in range(0,2):
            val = alpha_beta(curDepth+1,nodeIndex*2+i,False,scores,alpha,beta)
            best = max(best,val)
            alpha = max(alpha,val)
            if beta <= alpha:
                break
        return best
    
    else:
        best = MAX
        for i in range(0,2):
            val = alpha_beta(curDepth+1,nodeIndex*2+i,True,scores,alpha,beta)
            best = min(val,best)
            beta = min(val,beta)
            if beta <= alpha:
                break
        return best

values = [3, 5, 6, 9, 1, 2, 0, -1]
print("The optimal value is :", alpha_beta(0, 0, True, values, MIN, MAX))