
import os
import json
import urllib.request
import urllib.error

MODEL_ID = "gemini-3.6-flash"


def ask_gemini(message):

    # ① APIキーの取得
    api_key = os.environ.get("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY is not set")

    # ② APIの接続先
    url = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        f"{MODEL_ID}:generateContent"
    )

    # ③ リクエストボディの作成
    payload = {
        "contents": [
            {
                "parts": [
                    {"text": message}
                ]
            }
        ]
    }

    # ④ HTTPリクエストの作成
    request = urllib.request.Request(
        url=url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": api_key
        },
        method="POST"
    )

    # ⑤ APIへの送信とレスポンスの取得
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            result = json.loads(response.read())

    except urllib.error.HTTPError as error:
        print("HTTPステータスコード:", error.code)
        print("エラー理由:", error.reason)
        print("エラー詳細:", error.read().decode("utf-8"))
        raise

    # ⑥ 回答の取り出し
    return result["candidates"][0]["content"]["parts"][0]["text"]


# 単体テスト
if __name__ == "__main__":
    message = "Pythonとは何ですか？一文で説明してください。"
    answer = ask_gemini(message)

    print("質問:", message)
    print("回答:", answer)
