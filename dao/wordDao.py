from database import db
from sqlalchemy import text
from datetime import datetime
from mapper.wordRowMapper import WordRowMapper


class WordDAO:
    # CREATE
    def createWord(self, wordRequest):
        # word 
        wordSQL = text("""
            INSERT INTO n1_word (word, meaning, created_date, last_modified_date) 
            VALUES (:word, :meaning, :createdDate, :lastModifiedDate);
        """)
        id = db.session.execute(
            wordSQL, {
                "word": wordRequest["word"],
                "meaning": wordRequest["meaning"],
                "createdDate": datetime.now(),
                "lastModifiedDate": datetime.now()
            }
        )
        # 獲取自動生成的 ID
        db.session.flush()
        wordId = id.lastrowid

        # kana_romaji 
        kana_romajiSQL = text("""
            INSERT INTO n1_kana_romaji (word_id, kana, romaji)
            VALUES (:wordId, :kana, :romaji)
        """)
        db.session.execute(
            kana_romajiSQL, {
                "wordId": wordId, 
                "kana": wordRequest["kana"], 
                "romaji": wordRequest["romaji"]
            }
        )

        # sentence
        sentenceSQL = text("""
            INSERT INTO n1_sentence (word_id, sentence, sentence_meaning) 
            VALUES (:wordId, :sentence, :sentenceMeaning);  
        """)
        db.session.execute(
            sentenceSQL, {
                "wordId": wordId, 
                "sentence": wordRequest["sentence"],
                "sentenceMeaning": wordRequest["sentenceMeaning"]
            }
        )

        db.session.commit()
        return wordId
    
    # READ By ID
    def readWordByID(self, wordId):
        sql = text("""
            SELECT n1_w.id, n1_w.word, n1_kr.kana, n1_kr.romaji, n1_w.meaning, n1_s.sentence, n1_s.sentence_meaning, n1_w.created_date, n1_w.last_modified_date
            FROM n1_word n1_w
            JOIN n1_kana_romaji n1_kr ON n1_w.id = n1_kr.word_id
            LEFT JOIN n1_sentence n1_s ON n1_w.id = n1_s.word_id
            WHERE n1_w.id = :wordId;
        """)

        result = db.session.execute(sql, {"wordId": wordId}).mappings().all()
        return WordRowMapper.mapRow(result)
    
    # UPDATE 
    def updateWord(self, wordId, wordRequest):
        # word 
        wordSQL = text("""
            UPDATE n1_word SET 
                word = :word, 
                meaning = :meaning, 
                last_modified_date = :lastModifiedDate
            WHERE id = :wordId;
        """)
        db.session.execute(
            wordSQL, {
                "wordId": wordId, 
                "word": wordRequest["word"],
                "meaning": wordRequest["meaning"],
                "lastModifiedDate": datetime.now()
            }
        )

        # kana_romaji 
        kana_romajiSQL = text("""
            UPDATE n1_kana_romaji SET 
                kana = :kana, 
                romaji = :romaji
            WHERE word_id = :wordId;
        """)
        db.session.execute(
            kana_romajiSQL, {
                "wordId": wordId, 
                "kana": wordRequest["kana"], 
                "romaji": wordRequest["romaji"]
            }
        )

        # sentence
        sentenceSQL = text("""
            UPDATE n1_sentence SET 
                sentence = :sentence, 
                sentence_meaning = :sentenceMeaning
            WHERE word_id = :wordId; 
        """)
        db.session.execute(
            sentenceSQL, {
                "wordId": wordId, 
                "sentence": wordRequest["sentence"],
                "sentenceMeaning": wordRequest["sentenceMeaning"]
            }
        )

        db.session.commit()

    # DELETE 
    def deleteWord(self, wordId):
        # kana_romaji 
        kana_romajiSQL = text("""
            DELETE FROM n1_kana_romaji 
            WHERE word_id = :wordId;
        """)
        db.session.execute(
            kana_romajiSQL, {
                "wordId": wordId
            }
        )

        # sentence
        sentenceSQL = text("""
            DELETE FROM n1_sentence 
            WHERE word_id = :wordId;
        """)
        db.session.execute(
            sentenceSQL, {
                "wordId": wordId
            }
        )

        # word 
        wordSQL = text("""
            DELETE FROM n1_word 
            WHERE id = :wordId;
        """)
        db.session.execute(
            wordSQL, {
                "wordId": wordId
            }
        )

        db.session.commit()

    # READ ALL 
    def readAllWords(self):
        sql = text("""
            SELECT n1_w.id, n1_w.word, n1_kr.kana, n1_kr.romaji, n1_w.meaning, n1_s.sentence, n1_s.sentence_meaning, n1_w.created_date, n1_w.last_modified_date
            FROM n1_word n1_w
            JOIN n1_kana_romaji n1_kr ON n1_w.id = n1_kr.word_id
            LEFT JOIN n1_sentence n1_s ON n1_w.id = n1_s.word_id;
        """)

        result = db.session.execute(sql).mappings().all()
        return WordRowMapper.mapRow(result)
    
    # By Word, Kana, Romaji
    def readAllWordsByKeywords(self, word=None, kana=None, romaji=None):
        sql = """
            SELECT n1_w.id, n1_w.word, n1_kr.kana, n1_kr.romaji, n1_w.meaning, n1_s.sentence, n1_s.sentence_meaning, n1_w.created_date, n1_w.last_modified_date
            FROM n1_word n1_w
            JOIN n1_kana_romaji n1_kr ON n1_w.id = n1_kr.word_id
            LEFT JOIN n1_sentence n1_s ON n1_w.id = n1_s.word_id
            WHERE 1 = 1
        """
        parameterDict = {}
        # 使用 LIKE 進行模糊查詢
        if word != None:
            # word 
            sql += "\nAND ((n1_w.word LIKE :word0 OR n1_w.word LIKE :word1)"
            parameterDict["word0"] = f"{word}%"
            parameterDict["word1"] = f"%、{word}%"
            # kana 
            sql += "\nOR (n1_kr.kana LIKE :kana0 OR n1_kr.kana LIKE :kana1))"
            parameterDict["kana0"] = f"{word}%"
            parameterDict["kana1"] = f"%、{word}%"
        if kana != None:
            sql += "\nAND (n1_kr.kana LIKE :kana0 OR n1_kr.kana LIKE :kana1)"
            parameterDict["kana0"] = f"{kana}%"
            parameterDict["kana1"] = f"%、{kana}%"
        if romaji != None:
            sql += "\nAND (n1_kr.romaji LIKE :romaji0 OR n1_kr.romaji LIKE :romaji1)"
            parameterDict["romaji0"] = f"{romaji}%"
            parameterDict["romaji1"] = f"%, {romaji}%"
        sql += ";"
        result = db.session.execute(text(sql), parameterDict).mappings().all()
        return WordRowMapper.mapRow(result)
