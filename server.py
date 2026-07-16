import os
import sqlite3
from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/get_product", methods=["GET"])
def get_product():
    barcode = request.args.get("barcode")
    if not barcode:
        return jsonify({"status": "error", "message": "الباركود مفقود!"})

    try:
        conn = sqlite3.connect("products.db")
        cursor = conn.cursor()
        cursor.execute(
            "SELECT produit, image_name FROM products WHERE code = ?",
            (str(barcode),),
        )
        row = cursor.fetchone()
        conn.close()

        if row:
            return jsonify(
                {
                    "status": "success",
                    "produit": row[0],
                    "image_name": row[1],
                }
            )
        else:
            return jsonify({"status": "not_found"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})


if __name__ == "__main__":
    # هذا السطر يجعل Render يحدد المنفذ (Port) تلقائياً للسيرفر
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
