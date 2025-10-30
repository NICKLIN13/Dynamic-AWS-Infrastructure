from flask import Flask
import subprocess, socket

app = Flask(__name__)

@app.route("/", methods = ['GET'])
def get_ip():
    ip_address = socket.gethostbyname(socket.gethostname())
    return ip_address, 200


@app.route("/", methods = ['POST'])
def stress_cpu():
    subprocess.Popen(["python3", "stress_cpu.py"])
    return "subprocess started!", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)