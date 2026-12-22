def wordsCount(text):
    """
    统计词频,
    input:str
    :return:dict
    """
    # text= input("请输入英文：")
    # text = 'today is a good day tomorrow will be a good day'
    wordL = text.split()

    # print("wordL = ", wordL)
    wordDict = {}
    for word in wordL:
        """ 复杂度是o(n^2)"""
        # if word not in wordDict:
        #     wordDict[word] = wordL.count(word)

        """ 复杂的是 o(n)"""
        wordDict[word] = wordDict.get(word, 0) + 1

    # print("wordDict = ", wordDict)
    return wordDict


if __name__ == "__main__":
    text = 'today is a good day tomorrow will be a good day'
    print(wordsCount(text))
