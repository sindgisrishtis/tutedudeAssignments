import socket
from tkinter import *

# buffer to accumulate incoming bytes and preserve order
recv_buffer = ""

def send_message():
    """Client sends raw message to server but does NOT display it locally now.
       Server will display 'Client: <msg>' and echo raw back so client can Receive later."""
    text = entry.get().strip()
    if not text:
        return
    entry.delete(0, END)
    try:
        # send raw text (no prefix)
        msg = text + "\n"
        srv.sendall(msg.encode("utf-8"))
    except Exception:
        pass
    # do NOT insert into client's listbox here by design

def receive_once():
    """Manual receive: consume buffered messages (messages framed by newline) in FIFO order
       and display them exactly as they were sent by the server (raw or prefixed)."""
    global recv_buffer
    # fetch any new bytes first (non-blocking)
    try:
        data = srv.recv(4096)
        if data:
            recv_buffer += data.decode("utf-8")
    except BlockingIOError:
        pass
    except ConnectionResetError:
        listbox.insert(END, "Server disconnected")
        return

    # process complete framed messages in order (split by newline)
    while "\n" in recv_buffer:
        msg, recv_buffer = recv_buffer.split("\n", 1)
        if not msg:
            continue
        # server might send messages prefixed as "Server: ..." (we should show that)
        # or echo raw messages (no prefix) — display raw in that case.
        listbox.insert(END, msg)

# optional auto-poll (keeps buffer filled even without pressing Receive)
def poll_fill_buffer():
    global recv_buffer
    try:
        data = srv.recv(4096)
        if data:
            recv_buffer += data.decode("utf-8")
    except BlockingIOError:
        pass
    except ConnectionResetError:
        listbox.insert(END, "Server disconnected")
    root.after(100, poll_fill_buffer)

# ---- GUI ----
root = Tk()
root.title("Client")

listbox = Listbox(root, width=60, height=16)
listbox.pack(padx=8, pady=8)

entry = Entry(root, width=60)
entry.pack(padx=8, pady=(0,8))

buttons_frame = Frame(root)
buttons_frame.pack(pady=(0,8))

recv_btn = Button(buttons_frame, text="Receive", width=12, command=receive_once)
recv_btn.pack(side=LEFT, padx=6)

send_btn = Button(buttons_frame, text="Send", width=12, command=send_message)
send_btn.pack(side=LEFT, padx=6)

# ---- Socket connect ----
srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
srv.connect(("127.0.0.1", 12345))
srv.setblocking(False)

listbox.insert(END, "Connected to server")

# start background poll to accumulate bytes into recv_buffer
root.after(100, poll_fill_buffer)
root.mainloop()

try:
    srv.close()
except:
    pass
