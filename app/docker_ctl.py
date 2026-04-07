import docker

client = docker.from_env()


# ✅ SIMPLE CREATE
def create_container(image, name=None, port=None, env=None, volumes=None):
    try:
        # 🔥 auto pull
        client.images.pull(image)

        ports = {}
        if port:
            ports[f"{port}/tcp"] = int(port)

        container = client.containers.run(
            image=image,
            name=name,
            detach=True,
            ports=ports if ports else None,
            environment=env if env else None,
            volumes=volumes if volumes else None
        )

        return {
            "status": "created",
            "name": container.name,
            "id": container.id[:12]
        }

    except Exception as e:
        return {"error": str(e)}


# ✅ FULL COMMAND
def run_full_container(cmd):
    try:
        # 🔥 auto pull
        client.images.pull(cmd["image"])

        container = client.containers.create(
            image=cmd["image"],
            name=cmd["name"],
            ports=cmd["ports"] if cmd["ports"] else None,
            environment=cmd["env"] if cmd["env"] else None
        )

        container.start()

        return {
            "status": "started",
            "name": container.name,
            "id": container.id[:12]
        }

    except Exception as e:
        try:
            container.remove(force=True)
        except:
            pass

        return {"error": str(e)}


# ✅ LIST
def list_containers():
    return [{"name": c.name, "status": c.status}
            for c in client.containers.list(all=True)]


# ✅ START
def start_container(name):
    try:
        c = client.containers.get(name)
        c.start()
        return {"status": f"{name} started"}
    except Exception as e:
        return {"error": str(e)}


# ✅ STOP
def stop_container(name):
    try:
        c = client.containers.get(name)
        c.stop()
        return {"status": f"{name} stopped"}
    except Exception as e:
        return {"error": str(e)}


# ✅ DELETE
def delete_container(name):
    try:
        c = client.containers.get(name)
        c.remove(force=True)
        return {"status": f"{name} deleted"}
    except Exception as e:
        return {"error": str(e)}

def pull_image(image):
    try:
        img = client.images.pull(image)
        return {
            "status": "image pulled",
            "image": image
        }
    except Exception as e:
        return {"error": str(e)}
