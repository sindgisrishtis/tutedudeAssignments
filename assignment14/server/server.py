import socket
import threading
from tkinter import *

client = None
client_addr = None

def send_message():
    """Server sends a message labeled 'Server: <text>' to client and shows raw locally."""
    global client
    text = entry.get().strip()
    if not text:
        return
    # Show locally **raw** (user wanted local message without "Server:" prefix)
    listbox.insert(END, text)
    entry.delete(0, END)
    try:
        if client:
            # send framed message; include prefix so client can show "Server: hello"
            msg = f"Server: {text}\n"
            client.sendall(msg.encode("utf-8"))
    except Exception:
        pass

def handle_received_from_client(data: bytes):
    """Server receives raw bytes from client.
       Server displays 'Client: <msg>' and echoes raw message back (framed) so client can Receive it later."""
    try:
        text = data.decode("utf-8")
    except:
        text = repr(data)
    # server view should show "Client: <msg>"
    listbox.insert(END, f"Client: {text}")
    # echo raw message back to client framed with newline (no "Client:" prefix)
    try:
        if client:
            echo_msg = text + "\n"  # raw echo (client will display this as raw)
            client.sendall(echo_msg.encode("utf-8"))
    except Exception:
        pass

def accept_thread_fn():
    """Run accept() in background to avoid blocking GUI."""
    global client, client_addr
    try:
        c, addr = server.accept()
        client = c
        client_addr = addr
        client.setblocking(False)  # non-blocking for polls
        root.after(0, lambda: listbox.insert(END, f"Connected with {addr}"))
    except Exception as e:
        root.after(0, lambda: listbox.insert(END, f"Accept error: {e}"))

def poll_recv():
    """Poll client for incoming data and process immediately on server side."""
    global client
    if client:
        try:
            data = client.recv(4096)
            if data:
                # data may contain multiple framed messages or partial; split by newline:
                # but handle_received_from_client expects raw text without newline
                parts = data.decode("utf-8").splitlines()
                for part in parts:
                    if part:
                        handle_received_from_client(part.encode("utf-8"))
        except BlockingIOError:
            pass
        except ConnectionResetError:
            listbox.insert(END, "Client disconnected")
            try:
                client.close()
            except:
                pass
            client = None
    root.after(100, poll_recv)

# ---- GUI ----
root = Tk()
root.title("Server")

listbox = Listbox(root, width=60, height=16)
listbox.pack(padx=8, pady=8)

entry = Entry(root, width=60)
entry.pack(padx=8, pady=(0,8))

buttons_frame = Frame(root)
buttons_frame.pack(pady=(0,8))

recv_btn = Button(buttons_frame, text="Receive", width=12, command=poll_recv)
recv_btn.pack(side=LEFT, padx=6)

send_btn = Button(buttons_frame, text="Send", width=12, command=send_message)
send_btn.pack(side=LEFT, padx=6)

# ---- Socket setup ----
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("127.0.0.1", 12345))
server.listen(1)

listbox.insert(END, "Waiting for connection...")

# Accept in background thread
t = threading.Thread(target=accept_thread_fn, daemon=True)
t.start()

# Start polling and run GUI
root.after(100, poll_recv)
root.mainloop()

# cleanup
try:
    server.close()
except:
    pass
