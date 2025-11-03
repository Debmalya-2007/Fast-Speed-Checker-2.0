from flask import Flask, jsonify
from flask_cors import CORS
import speedtest

app = Flask("Fast Speed Checker 2.0")
# Allow all origins (frontend can be anywhere)
CORS(app)

@app.route("/test-speed")
def test_speed():
    try:
        st = speedtest.Speedtest()
        st.get_best_server()
        ping = st.results.ping
        download = st.download() / 1_000_000
        upload = st.upload() / 1_000_000
        return jsonify({
            "ping": round(ping, 2),
            "download": round(download, 2),
            "upload": round(upload, 2)
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
