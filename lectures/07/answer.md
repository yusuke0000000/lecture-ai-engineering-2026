# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：Plan: 36 to add, 0 to change, 0 to destroy.
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：# aws_lambda_function.chat will be created
  + resource "aws_lambda_function" "chat" {
      + architectures                  = (known after apply)
      + arn                            = (known after apply)
      + code_sha256                    = (known after apply)
      + filename                       = "./.build/chat_lambda.zip"
      + function_name                  = "simplechat-chat"
      + handler                        = "index.lambda_handler"
      + id                             = (known after apply)
      + invoke_arn                     = (known after apply)
      + last_modified                  = (known after apply)
      + memory_size                    = 128
      + package_type                   = "Zip"
      + publish                        = false
      + qualified_arn                  = (known after apply)
      + qualified_invoke_arn           = (known after apply)
      + region                         = "us-east-1"
      + reserved_concurrent_executions = -1
      + response_streaming_invoke_arn  = (known after apply)
      + role                           = (known after apply)
      + runtime                        = "python3.14"
      + signing_job_arn                = (known after apply)
      + signing_profile_version_arn    = (known after apply)
      + skip_destroy                   = false
      + source_code_hash               = "97za2F2JQ5p2DkQFhVZZKgsRebHPG5rElraaqnXIPoM="
      + source_code_size               = (known after apply)
      + tags_all                       = {
          + "Environment" = "Dev"
          + "ManagedBy"   = "Terraform"
          + "Project"     = "simplechat"
        }
      + timeout                        = 30
      + version                        = (known after apply)

      + environment {
          + variables = {
              + "MODEL_ID"                = "us.amazon.nova-lite-v1:0"
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::801829805030:role/simplechat-shared-bedrock"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }


```text

```

- STEP 4 の apply の最後の行：website_bucket_name = "simplechat-web-7862b3ea3d86075383b97ce39d"
- STEP 4 の `cloudfront_distribution_id`："E1BWJ9MXL1R5N4"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401 
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：[{"text": "AWS（Amazon Web Services）とは、Amazon.comが提供するクラウドコンピューティングサービスの総称です。AWSは、幅広いサービスを提供しており、以下に主なサービスを挙げます：\n\n1. **コンピューティング**:\n   - **EC2（Elastic Compute Cloud）**: 仮想サーバーの提供サービス。\n   - **Lambda**: イベント駆動型コンピューティングサービス。\n\n2. **ストレージ**:\n   - **S3（Simple Storage Service）**: オブジェクトストレージサービス。\n   - **EBS（Elastic Block Store）**: ブロックレベルのストレージ。\n\n3. **データベース**:\n   - **RDS（Relational Database Service）**: 管理されたリレーショナルデータベースサービス。\n   - **DynamoDB**: マネージドNoSQLデータベースサービス。\n\n4. **ネットワーク**:\n   - **VPC（Virtual Private Cloud）**: プライベートなネットワークの提供。\n   - **Route 53**: ドメインネームシステム（DNS）ウェブサービス。\n\n5. **セキュリティ**:\n   - **IAM（Identity and Access Management）**: ユーザーとアクセス権限の管理サービス。\n   - **KMS（Key Management Service）**: 暗号化キーの管理サービス。\n\n6. **開発ツール**:\n   - **CodeCommit**: Git ベースのリポジトリサービス。\n   - **CodeBuild**: コンパイルやテストを行うサービス。\n\n7. **監視・管理**:\n   - **CloudWatch**: 監視・ログ管理サービス。\n   - **CloudTrail**: サービスの使用状況を記録するサービス。\n\nAWSは、企業や個人が柔軟にITリソースをプロビジョニングし、短期間で拡張や縮小ができるようにサポートしています。これにより、コスト効率を高め、ビジネスの拡大や変革を加速することができます。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 3, "outputTokens": 407, "totalTokens": 410, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}

```text

```

- 気づき・疑問：一般的ではない講座特有の質問をしたら、どう解凍されるのだろう？

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか： 実装
- やったこと： Gemini APIキーを設定したかったが時間がなくてできなかった
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
- AI ツールを使った箇所と、自分で確かめた範囲：実装手順が正しいかAIで確認しながら行った
- 気づき・疑問：AIと一緒に実装すると早く進められる

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：アプリの表示と応答指示、応答指示を変えたらどう解凍されるのか確かめたかった
- plan の差分（最後の行と、変わるリソース）：Plan: 1 to add, 2 to change, 1 to destroy.
- 変更の前後の結果（同じ質問での違い）：変更前よりも簡潔にまとめられているがシステムプロンプトの設定が正しく反映されていない可能性がある。
- 戻し方と、戻した結果：
・変更後に画面表示やAIの応答に不具合が発生した場合は、App.jsxおよびlambda/index.pyの該当箇所を変更前の状態に戻　す。
・フロントエンドを変更した場合はnpm run buildを実行し、terraform planで差分を確認した後、terraform applyで・　AWS環境に反映する。
・復旧後は、画面表示、ログイン機能、チャット機能が正常に動作することを確認する。

### 発展1 の記録

<!-- 発展1 まで進んだら書きます。API キーは書きません。 -->
- 接続先と、使ったモデル：,gemini-3.6-flash
- API の仕様（認証・リクエストとレスポンスの形）：認証にはAPIキーを使用し、HTTPヘッダーのx-goog-api-keyに設定した。HTTP POSTメソッドを使用し、質問をcontents → parts → textの構造を持つJSON形式で送信した。レスポンスもJSON形式で受け取り、candidates[0]["content"]["parts"][0]["text"]から回答を抽出した。
- API キーの渡し方：AWS Systems Manager Parameter StoreにAPIキーをSecureString形式で暗号化して保存した。TerraformでLambdaの実行ロールにssm:GetParameterのアクセス権限を付与し、Pythonのboto3を使用してAPIキーを取得・復号した。取得したAPIキーをHTTPヘッダーのx-goog-api-keyに設定してGemini APIに送信した。APIキーをソースコードやGitHubに直接記述しないことで、漏洩リスクを低減した。
- 観測した失敗と、その原因・修正の根拠：
リクエストボディのcontentsをmessagesに変更し、意図的にエラーを発生させた。
HTTP 400 Bad Requestが返されたため、try-exceptを実装し、エラーの詳細を取得した。
Gemini APIの仕様に存在しないmessagesというフィールドを指定していたことが原因だった。messagesをcontentsに修正した。
エラーメッセージ：
Invalid JSON payload received. Unknown name "messages": Cannot find field.
- 動作の結果（Lambda のログなど）：  --region us-east-1 \
  --since 30m
2026-12-12T05:21:20.589000+00:00 2026/12/12/[$LATEST]32996d620eef4e42b19a9e9b622256e1 INIT_START Runtime Version: python:3.14.mainline.v118     Runtime Version ARN: arn:aws:lambda:us-east-1::runtime:eaebdc1115476ede1dce9876df554dcaaae527c20c43bd19bfeaa754e9eafb4d
2026-12-12T05:21:20.875000+00:00 2026/12/12/[$LATEST]32996d620eef4e42b19a9e9b622256e1 START RequestId: 1f506493-a8c4-4726-a08e-28d234909b56 Version: $LATEST
2026-12-12T05:21:22.546000+00:00 2026/12/12/[$LATEST]32996d620eef4e42b19a9e9b622256e1 Initialized Bedrock client in region: us-east-1
2026-12-12T05:21:26.769000+00:00 2026/12/12/[$LATEST]32996d620eef4e42b19a9e9b622256e1 END RequestId: 1f506493-a8c4-4726-a08e-28d234909b56
2026-12-12T05:21:26.769000+00:00 2026/12/12/[$LATEST]32996d620eef4e42b19a9e9b622256e1 REPORT RequestId: 1f506493-a8c4-4726-a08e-28d234909b56    Duration: 5893.06 ms       Billed Duration: 6176 ms        Memory Size: 128 MB     Max Memory Used: 95 MB  Init Duration: 282.17 ms
2026-12-12T05:21:50.650000+00:00 2026/12/12/[$LATEST]32996d620eef4e42b19a9e9b622256e1 START RequestId: d60b5fe1-80e2-43e1-bc47-df79c19c834c Version: $LATEST
2026-12-12T05:22:02.184000+00:00 2026/12/12/[$LATEST]32996d620eef4e42b19a9e9b622256e1 END RequestId: d60b5fe1-80e2-43e1-bc47-df79c19c834c
2026-12-12T05:22:02.184000+00:00 2026/12/12/[$LATEST]32996d620eef4e42b19a9e9b622256e1 REPORT RequestId: d60b5fe1-80e2-43e1-bc47-df79c19c834c    Duration: 11533.31 ms      Billed Duration: 11534 ms       Memory Size: 128 MB     Max Memory Used: 96 MB
(aie2026-exercises) @yus
- 元に戻した結果（発展2 に進む場合。plan の最後の行と、ログの `Using model:`）：

### 発展2 の記録

<!-- 発展2 まで進んだら書きます。plan やログは、必要な部分を貼り付けてかまいません（アカウント ID・メールアドレスは伏せます。plan は STEP 3 の手順 5 のコマンドの結果から貼ります）。 -->

- 2-1 判断の基準（Green を出す前に決めたもの）：
- 2-1 Green の変更：
- 2-1 各段階の plan の最後の行（エイリアス化・カナリア・切り替え・切り戻し）：
- 2-1 カナリアの結果（バージョンごとの回数、ログで見た違い）：
- 2-1 切り替えたか、切り戻したか、その理由：
- 2-1 切り戻しにかかった時間：
- 2-1 Terraform を通さずに切り戻したときの plan と、どちらにそろえたか：
- 2-2 使った AI と、指示（貼り付け）：
- 2-2 ① デプロイの報告と、自分の判断：
- 2-2 ② カナリアの状況の報告と、自分の判断：
- 2-2 ③ 切り替えの報告と、自分の判断：
- 2-2 AI の誤り・ルールに反した動き、自分で行った 2-1 との違い：

## 片付け

<!-- 宿題まで書き終え、もう AWS を使わないと決めたときに片付けて、この欄を書いて push します。
     期限を過ぎても発展を続ける場合は「後で行う」を選んで予定の時期を書き、片付けたらこの欄を書き直して push します。 -->

- 片付けの状況：後で行う（予定の時期： 発展演習後(1週間後の予定)）→ 12/13完了
- `terraform destroy` の最後の行：Apply complete! Resources: 0 added, 0 changed, 37 destroyed.
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：simplechat-tfstate-539912915665-us-east-1
