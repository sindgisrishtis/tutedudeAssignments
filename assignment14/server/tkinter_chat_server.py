import socket
import threading
import queue
import tkinter as tk
from tkinter import scrolledtext, messagebox

# Server configuration
HOST = '0.0.0.0'
PORT = 12345
ENCODING = 'utf-8'

class ChatServer:
    def __init__(self, root):
        self.root = root
        self.root.title("Chat Server")
        self.server_socket = None
        self.clients = {}  # socket -> name
        self.running = False
        self.queue = queue.Queue()

        # GUI
        self.frame = tk.Frame(root)
        self.frame.pack(padx=10, pady=10)

        self.status_label = tk.Label(self.frame, text="Server Stopped", fg="red")
        self.status_label.grid(row=0, column=0, columnspan=2, sticky="w")

        self.start_btn = tk.Button(self.frame, text="Start Server", command=self.start_server)
        self.start_btn.grid(row=1, column=0, pady=5)

        self.stop_btn = tk.Button(self.frame, text="Stop Server", command=self.stop_server, state=tk.DISABLED)
        self.stop_btn.grid(row=1, column=1, pady=5)

        self.log = scrolledtext.ScrolledText(self.frame, width=60, height=20, state='disabled')
        self.log.grid(row=2, column=0, columnspan=2, pady=(5,0))

        # Broadcast entry
        self.broadcast_entry = tk.Entry(self.frame, width=45)
        self.broadcast_entry.grid(row=3, column=0, pady=5, sticky='w')
        self.broadcast_btn = tk.Button(self.frame, text="Broadcast", command=self.broadcast_from_ui)
        self.broadcast_btn.grid(row=3, column=1, pady=5, sticky='e')

        # Poll queue periodically to update GUI from threads
        self.root.after(100, self.process_queue)

    def start_server(self):
        if self.running:
            return
        try:
            self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.server_socket.bind((HOST, PORT))
            self.server_socket.listen(5)
            self.running = True
            self.status_label.config(text=f"Server Running on {HOST}:{PORT}", fg="green")
            self.start_btn.config(state=tk.DISABLED)
            self.stop_btn.config(state=tk.NORMAL)
            self.log_message("Server started.")
            threading.Thread(target=self.accept_clients, daemon=True).start()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to start server: {e}")

    def stop_server(self):
        if not self.running:
            return
        self.running = False
        # close client sockets
        for client_sock in list(self.clients.keys()):
            try:
                client_sock.shutdown(socket.SHUT_RDWR)
                client_sock.close()
            except:
                pass
        self.clients.clear()
        try:
            self.server_socket.close()
        except:
            pass
        self.server_socket = None
        self.status_label.config(text="Server Stopped", fg="red")
        self.start_btn.config(state=tk.NORMAL)
        self.stop_btn.config(state=tk.DISABLED)
        self.log_message("Server stopped.")

    def accept_clients(self):
        while self.running:
            try:
                client_sock, addr = self.server_socket.accept()
                self.log_message(f"Connection from {addr}")
                # Start a thread to handle this client
                threading.Thread(target=self.handle_client, args=(client_sock,), daemon=True).start()
            except OSError:
                break
            except Exception as e:
                self.log_message(f"Accept error: {e}")
                break

    def handle_client(self, client_sock):
        name = None
        addr = client_sock.getpeername()
        try:
            # first message expected to be the client's name
            data = client_sock.recv(1024).decode(ENCODING)
            if not data:
                client_sock.close()
                return
            name = data.strip()
            self.clients[client_sock] = name
            self.log_message(f"{name} connected from {addr}")
            self.send_to_all(f"*** {name} has joined the chat ***")
            # receive loop
            while True:
                msg = client_sock.recv(4096)
                if not msg:
                    break
                text = msg.decode(ENCODING).strip()
                self.log_message(f"{name}: {text}")
                self.send_to_all(f"{name}: {text}", exclude=client_sock)
        except ConnectionResetError:
            pass
        except Exception as e:
            self.log_message(f"Client error: {e}")
        finally:
            if client_sock in self.clients:
                left_name = self.clients.pop(client_sock)
                self.log_message(f"{left_name} disconnected")
                self.send_to_all(f"*** {left_name} has left the chat ***")
            try:
                client_sock.close()
            except:
                pass

    def send_to_all(self, message, exclude=None):
        # send to all connected clients (exclude is a socket to skip)
        for client_sock in list(self.clients.keys()):
            if client_sock is exclude:
                continue
            try:
                client_sock.sendall((message + '\n').encode(ENCODING))
            except:
                # remove broken sockets
                try:
                    client_sock.close()
                except:
                    pass
                self.clients.pop(client_sock, None)
        # also log on server
        self.log_message("[Broadcast] " + message)

    def broadcast_from_ui(self):
        msg = self.broadcast_entry.get().strip()
        if msg:
            self.send_to_all("[Server] " + msg)
            self.broadcast_entry.delete(0, tk.END)

    def log_message(self, text):
        # thread-safe enqueue
        self.queue.put(text)

    def process_queue(self):
        while not self.queue.empty():
            text = self.queue.get_nowait()
            self.log.configure(state='normal')
            self.log.insert(tk.END, text + '\n')
            self.log.configure(state='disabled')
            self.log.see(tk.END)
        self.root.after(100, self.process_queue)

if __name__ == "__main__":
    root = tk.Tk()
    app = ChatServer(root)
    root.protocol("WM_DELETE_WINDOW", lambda: (app.stop_server(), root.destroy()))
    root.mainloop()
