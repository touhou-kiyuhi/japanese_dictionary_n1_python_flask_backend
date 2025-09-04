from dao.wordDao import WordDAO

class WordService:
    def __init__(self):
        self.dao = WordDAO()

    # Basic CRUD 
    def createWord(self, wordRequest):
        return self.dao.createWord(wordRequest)
    
    def readWordByID(self, wordId):
        return self.dao.readWordByID(wordId)[0]
    
    def updateWord(self, wordId, wordRequest):
        self.dao.updateWord(wordId, wordRequest)

    def deleteWord(self, wordId):
        self.dao.deleteWord(wordId)

    # Others CRUD 
    def readAllWords(self):
        return self.dao.readAllWords()
    
    def readAllWordsByKeywords(self, word, kana, romaji):
        return self.dao.readAllWordsByKeywords(word, kana, romaji)
    
    def readWordByKeywords(self, word, kana, romaji):
        return self.dao.readAllWordsByKeywords(word, kana, romaji)[0]