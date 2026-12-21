# Socket Microservices Demo

A minimal example of two microservices talking over a raw TCP socket, each in its own Docker container. The client sends two numbers (`"4,5"`), and the server adds them and replies (`9`).

It's a teaching demo for container networking: how one container finds another by name on a shared Docker network.

![Python](https://img.shields.io/badge/Python-3.10-blue) ![Docker](https://img.shields.io/badge/Docker-containers-2496ED)

## How it works

```text
┌──────────────┐   "4,5"  (TCP 65432)   ┌──────────────┐
│ socket-client│ ─────────────────────▶ │ socket-server│
│  client.py   │ ◀───────────────────── │  server.py   │
└──────────────┘          "9"           └──────────────┘
        both containers on the Docker network "socket-net"
```

- `socket-server/server.py` listens on port `65432` and answers `a + b`, or an error message if the input is not two numbers.
- `socket-client/client.py` waits 5 seconds, connects to the host name `socket-server`, sends `4,5` and prints the reply.

## Run it

Requirements: Docker.

```bash
git clone https://github.com/yahya-khalaf/socket-microservices-demo.git
cd socket-microservices-demo

docker network create socket-net
docker build -t socket-server ./socket-server
docker build -t socket-client ./socket-client

docker run -d --name socket-server --network socket-net socket-server
docker run --rm --network socket-net socket-client
# Connected to server
# Received from server: 9

docker rm -f socket-server && docker network rm socket-net   # clean up
```

The container must be named `socket-server`, because that is the host name the client connects to.

## Try next

- Change the message in `client.py` and rebuild the client.
- Make the server loop so it can serve more than one client.
- Replace the two `docker run` commands with a `docker-compose.yml`.

## Developer

Developed by **Yahya Alariny**. Questions or collaboration: [yahya.alariny.org](https://yahya.alariny.org/).
