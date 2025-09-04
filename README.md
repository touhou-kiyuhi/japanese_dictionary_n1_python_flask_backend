# japanese dictionary n1 Python Flask Backend
## 架構
```txt
backend/
│── main.py                # 程式進入點
│
├── database.py            # DB 連線
│
├── controller/            # 控制器
│   └── wordController.py
├── service/               # 商業邏輯/服務層 (選擇性)
│   └── wordService.py
├── dao/                   # 資料庫操作
│   └── wordDao.py
│
└── mapper/                # RowMapper
    └── wordMapper.py
```
---
## 更新日誌
* 2025/09/05
    * **first commit**
    * **實現 日語字典 Basic CRUD 功能：(basicCRUDController.py)**
        * Create
        * Read
        * Update
        * Delete
    * **實現 日語字典 查詢功能：(othersCRUDController.py)**
        * 取得所有資料 (模糊查詢)
        * 根據 word 、 kana 、 romaji 參數查詢相關資料 (Update、Delete)
---
## 資料庫
### [資料庫初始化](/markdown/database_init.md)
### [資料庫額外新增](/markdown/database_new.md)
---
## 參考資料
### git commit
* [偉大的 Git commit message rules](https://hackmd.io/@howhow/git_commit#%E5%81%89%E5%A4%A7%E7%9A%84-Git-commit-message-rules)
* [Git Commit Message 規範](https://codeewander.github.io/docs/git-commit)
* [Git Commit Message 這樣寫會更好，替專案引入規範與範例](https://wadehuanglearning.blogspot.com/2019/05/commit-commit-commit-why-what-commit.html)
### MySQL
* [以 MySQL 為例解釋外鍵（Foreign Key）](https://b-l-u-e-b-e-r-r-y.github.io/post/ForeignKey/)