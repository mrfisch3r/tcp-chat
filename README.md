# TCP Chat (Two-Thread Peer Chat) — Python

A minimal two-way chat program built with **TCP sockets** and **threads**.

Each running instance:
- Starts a local listening socket on `127.0.0.1` using an **auto-assigned port** and prints it (receive side).
- Starts a second thread that connects to the peer’s port and sends typed messages (send side).

This is a learning project to practice socket programming and basic concurrency.

## Requirements
- Python 3.x
- Standard library only (`socket`, `threading`)

## Run (local demo)

Open **two terminals** in this folder.

### Terminal A
```bash
python chat.py
```
It will print something like:
```
Listening on port:  52001
Enter the port number of the other user:
```

### Terminal B
```bash
python chat.py
```
It will print a different port, e.g. `52002`.

Now swap ports:
- In Terminal A, enter **52002**
- In Terminal B, enter **52001**

After that, type messages in either terminal and they will appear in the other.
Type `exit` to stop the sending loop.

## Notes / limitations
- Localhost-only (`127.0.0.1`) by default.
- Accepts a single incoming connection per run.
- If the port number is wrong or the peer isn’t listening yet, the program may block/hang (kept simple intentionally).

## Repo contents
- `chat.py` — main program (listening + receive loop + sender thread)
