from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from app import docker_ctl
from app import parser

app = FastAPI()


# ✅ SIMPLE UI
@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
    <head>
        <title>AI Docker Agent</title>
    </head>
    <body>
        <h2>🤖 AI Docker Agent</h2>

        <input id="cmd" type="text"
        placeholder="create nginx OR docker run -d -p 8081:80 nginx"
        style="width:500px;">
        <button onclick="run()">Run</button>

        <pre id="output"></pre>

        <script>
        async function run() {
            let cmd = document.getElementById("cmd").value;

            let res = await fetch("/ai?query=" + encodeURIComponent(cmd));
            let data = await res.json();

            document.getElementById("output").innerText =
                JSON.stringify(data, null, 2);
        }
        </script>
    </body>
    </html>
    """


# ✅ AI API
@app.get("/ai")
def ai(query: str):

    # 🔥 normalize spaces
    query = " ".join(query.strip().split())

    words = query.split()

    # ✅ docker pull
    if words[:2] == ["docker", "pull"]:
        cmd = parser.parse_pull_command(query)
        return docker_ctl.pull_image(cmd["image"])

    # ✅ docker run
    if words[:2] == ["docker", "run"]:
        parsed = parser.parse_docker_command(
            query.replace("docker run", "", 1).strip()
        )
        return docker_ctl.run_full_container(parsed)

    # ✅ normal commands
    cmd = parser.parse_command(query)

    if cmd["action"] == "list":
        return docker_ctl.list_containers()

    if cmd["action"] in ["create", "run"]:
        return docker_ctl.create_container(
            image=cmd["image"],
            name=cmd["name"],
            port=cmd["port"],
            env=cmd["env"],
            volumes=cmd["volumes"]
        )

    if cmd["action"] == "start":
        return docker_ctl.start_container(cmd["image"])

    if cmd["action"] == "stop":
        return docker_ctl.stop_container(cmd["image"])

    if cmd["action"] == "delete":
        return docker_ctl.delete_container(cmd["image"])

    return {"error": "command not understood"}
