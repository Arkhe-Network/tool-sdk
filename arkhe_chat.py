import urllib.request
import json

def chat():
    while True:
        try:
            user_input = input("ARKHE> ")
            if user_input.lower() in ['exit', 'quit']:
                break

            data = json.dumps({
                "prompt": user_input,
                "n_predict": 128
            }).encode('utf-8')

            req = urllib.request.Request(
                "http://localhost:8080/completion",
                data=data,
                headers={"Content-Type": "application/json"}
            )

            response = urllib.request.urlopen(req)
            result = json.loads(response.read().decode('utf-8'))
            print("OS:", result.get("content", ""))

        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    chat()
