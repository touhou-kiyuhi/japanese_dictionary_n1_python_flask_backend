from flask import Blueprint, request, jsonify
from service.wordService import WordService

wordBasicCRUDBP = Blueprint("wordBasicCRUDBP", __name__)
wordService = WordService()

# CREATE
@wordBasicCRUDBP.route("/api/data/", methods=["POST"])
def createWord():
    wordRequest = request.get_json()
    wordId = wordService.createWord(wordRequest)
    word = wordService.readWordByID(wordId)
    return jsonify(word), 201

# READ By ID
@wordBasicCRUDBP.route("/api/data/<int:wordId>", methods=["GET"])
def readWordByID(wordId):
    word = wordService.readWordByID(wordId)
    if not word:
        return jsonify({"error": "Word Not Found"}), 404
    return jsonify(word), 200

# UPDATE 
@wordBasicCRUDBP.route("/api/data/<int:wordId>", methods=["PUT"])
def updateWord(wordId):
    wordRequest = request.get_json()
    word = wordService.readWordByID(wordId)
    if not word:
        return jsonify({"error": "Word Not Found"}), 404
    wordService.updateWord(wordId, wordRequest)
    updatedWord = wordService.readWordByID(wordId)
    return jsonify(updatedWord), 200

# DELETE
@wordBasicCRUDBP.route("/api/data/<int:wordId>", methods=["DELETE"])
def deleteWordByID(wordId):
    wordService.deleteWord(wordId)
    return jsonify({"message": "Word Is Deleted"}), 200