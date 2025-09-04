from flask import Blueprint, request, jsonify
from service.wordService import WordService

wordOthersCRUDBP = Blueprint("wordOthersCRUDBP", __name__)
wordService = WordService()

# READ 
# ALL
@wordOthersCRUDBP.route("/api/data/", methods=["GET"])
def readALLWords():
    words = wordService.readAllWords()
    if not words:
        return jsonify({"error": "Word Not Found"}), 404
    return jsonify(words), 200

# By Word, Kana, Romaji
@wordOthersCRUDBP.route("/api/data/search", methods=["GET"])
def readAllWordsByKeywords():
    word = request.args.get("word")
    kana = request.args.get("kana")
    romaji = request.args.get("romaji")
    words = wordService.readAllWordsByKeywords(word, kana, romaji)
    if not words:
        return jsonify({"error": "Word Not Found"}), 404
    return jsonify(words), 200

@wordOthersCRUDBP.route("/api/data/update/search", methods=["GET"])
@wordOthersCRUDBP.route("/api/data/delete/search", methods=["GET"])
def readWordByKeywords():
    word = request.args.get("word")
    kana = request.args.get("kana")
    romaji = request.args.get("romaji")
    word = wordService.readWordByKeywords(word, kana, romaji)
    if not word:
        return jsonify({"error": "Word Not Found"}), 404
    return jsonify(word), 200