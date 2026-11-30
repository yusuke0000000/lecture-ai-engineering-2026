# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->
- STEP 1 のツールの名前：[glossary_search_glossary]
- STEP 2 の [tool call]： glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：aws_aws___search_documentation({'search_phrase': 'Using versioning in S3 buckets overview', 'topics': ['general']})
- 気づき・疑問：ステップごとにtool callの呼び出し回数と内容が変わる

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：実装
- やったこと：tools.pyに定義されてあるmake_quizをMCPサーバーに登録し呼び出す
- 結果：用語や講義内容が登録されてある回の講座の質問を作成してくれる。登録されてない回の質問はクイズが作成されない
- 気づき・疑問：MCPサーバーに登録すれば異なるエージェントからも同じツールを毎回定義しなくても呼び出すことができる。外部サーバーとの接続も試してみたい     
