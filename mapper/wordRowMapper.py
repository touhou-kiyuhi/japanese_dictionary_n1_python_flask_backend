from collections import defaultdict


class WordRowMapper:
    @staticmethod
    def mapRow(result):
        # 將 SQL JOIN 查到的多列資料整理成每個單字一個 dict
        resultDict = defaultdict(
            lambda: {
                "id": None,
                "word": None,
                "kana": None,
                "romaji": None,
                "meaning": None,
                "sentence": None,
                "sentenceMeaning": None,
                "createdDate": None,
                "lastModifiedDate": None,
            }
        )

        for rs in result:
            id = rs["id"]
            data = resultDict[id]

            data["id"] = id
            data["word"] = rs["word"]
            data["kana"] = rs["kana"]
            data["romaji"] = rs["romaji"]
            data["meaning"] = rs["meaning"]
            data["sentence"] = rs["sentence"]
            data["sentenceMeaning"] = rs["sentence_meaning"]
            data["createdDate"] = str(rs["created_date"])
            data["lastModifiedDate"] = str(rs["last_modified_date"])
        
        return list(resultDict.values())
