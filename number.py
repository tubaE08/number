from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)


@app.route("/", methods=["GET"])
def number_info():
    number = request.args.get("number")

    if not number:
        return jsonify({
            "success": False,
            "error": "Number is required"
        }), 400

    api_key = os.environ.get("HEXA_API_KEY")

    if not api_key:
        return jsonify({
            "success": False,
            "error": "HEXA_API_KEY is not configured"
        }), 500

    try:
        response = requests.get(
            "https://hexaapi.com/api/v1/proxy/number-info",
            params={
                "api_key": api_key,
                "number": number
            },
            timeout=20
        )

        try:
            data = response.json()
        except ValueError:
            data = {
                "success": False,
                "api_response": response.text
            }

        return jsonify(data), response.status_code

    except requests.RequestException:
        return jsonify({
            "success": False,
            "error": "Upstream API request failed"
        }), 502


if __name__ == "__main__":
    app.run()
