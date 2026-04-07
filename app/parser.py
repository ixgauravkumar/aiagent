def parse_command(text: str):
    words = text.strip().split()

    cmd = {
        "action": "unknown",
        "image": None,
        "name": None,
        "port": None,
        "env": {},
        "volumes": {}
    }

    if not words:
        return cmd

    cmd["action"] = words[0].lower()

    if cmd["action"] in ["create", "run", "start", "stop", "delete"]:
        if len(words) > 1:
            cmd["image"] = words[1]

    i = 2
    while i < len(words):
        key = words[i].lower()

        if key == "port":
            cmd["port"] = words[i + 1]
            i += 2

        elif key == "name":
            cmd["name"] = words[i + 1]
            i += 2

        elif key == "env":
            i += 1
            while i < len(words) and "=" in words[i]:
                k, v = words[i].split("=")
                cmd["env"][k] = v
                i += 1

        elif key == "volume":
            i += 1
            while i < len(words) and ":" in words[i]:
                host, container = words[i].split(":")
                cmd["volumes"][host] = {"bind": container, "mode": "rw"}
                i += 1

        else:
            i += 1

    return cmd


# 🔥 FULL docker run parser
def parse_docker_command(text: str):
    words = text.strip().split()

    cmd = {
        "image": None,
        "name": None,
        "ports": {},
        "env": {},
        "detach": True
    }

    i = 0
    while i < len(words):
        w = words[i]

        if w in ["-it", "-i", "-t"]:
            pass

        elif w == "-d":
            cmd["detach"] = True

        elif w == "--name":
            cmd["name"] = words[i + 1]
            i += 1

        elif w == "-p":
            host, container = words[i + 1].split(":")
            cmd["ports"][f"{container}/tcp"] = int(host)
            i += 1

        elif w == "-e":
            k, v = words[i + 1].split("=")
            cmd["env"][k] = v
            i += 1

        elif not w.startswith("-"):
            cmd["image"] = w

        i += 1

    return cmd

def parse_pull_command(text: str):
    words = text.strip().split()

    if len(words) >= 3:
        return {
            "action": "pull",
            "image": words[2]
        }

    return {"action": "unknown"}
