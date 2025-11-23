import socket
import threading
import tkinter as tk
from tkinter import scrolledtext, messagebox

ENCODING = 'utf-8'
BUFFER = 4096

class ChatClient:
    def __init__(self, root):
        self.root = root
        self.root.title("Chat Client")
        self.sock = None
        self.listener_thread = None
        self.running = False

        # GUI
        self.frame = tk.Frame(root)
        self.frame.pack(padx=10, pady=10)

        # connection fields
        tk.Label(self.frame, text="Name:").grid(row=0, column=0, sticky='e')
        self.name_entry = tk.Entry(self.frame, width=20)
        self.name_entry.grid(row=0, column=1, sticky='w')
        self.name_entry.insert(0, "User")

        tk.Label(self.frame, text="Server IP:").grid(row=1, column=0, sticky='e')
        self.ip_entry = tk.Entry(self.frame, width=20)
        self.ip_entry.grid(row=1, column=1, sticky='w')
        self.ip_entry.insert(0, "127.0.0.1")

        tk.Label(self.frame, text="Port:").grid(row=2, column=0, sticky='e')
        self.port_entry = tk.Entry(self.frame, width=20)
        self.port_entry.grid(row=2, column=1, sticky='w')
        self.port_entry.insert(0, "12345")

        self.connect_btn = tk.Button(self.frame, text="Connect", command=self.connect_to_server)
        self.connect_btn.grid(row=3, column=0, pady=5)
        self.disconnect_btn = tk.Button(self.frame, text="Disconnect", command=self.disconnect, state=tk.DISABLED)
        self.disconnect_btn.grid(row=3, column=1, pady=5)

        # chat display
        self.chat_display = scrolledtext.ScrolledText(self.frame, width=60, height=15, state='disabled')
        self.chat_display.grid(row=4, column=0, columnspan=2, pady=(5,0))

        # message input
        self.msg_entry = tk.Entry(self.frame, width=45)
        self.msg_entry.grid(row=5, column=0, sticky='w', padx=(0,5))
        self.send_btn = tk.Button(self.frame, text="Send", command=self.send_message, state=tk.DISABLED)
        self.send_btn.grid(row=5, column=1, sticky='e')

        # bind Enter key to send
        self.root.bind('<Return>', lambda event: self.send_message())

    def connect_to_server(self):
        if self.running:
            return
        name = self.name_entry.get().strip()
        ip = self.ip_entry.get().strip()
        port = int(self.port_entry.get().strip())
        if not name:
            messagebox.showerror("Error", "Please enter a name")
            return
        try:
            self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.sock.connect((ip, port))
            # send name as first message
            self.sock.sendall(name.encode(ENCODING))
            self.running = True
            self.connect_btn.config(state=tk.DISABLED)
            self.disconnect_btn.config(state=tk.NORMAL)
            self.send_btn.config(state=tk.NORMAL)
            self.log_message(f"Connected to {ip}:{port} as {name}")
            # start listener thread
            self.listener_thread = threading.Thread(target=self.listen_for_messages, daemon=True)
            self.listener_thread.start()
        except Exception as e:
            messagebox.showerror("Connection Error", str(e))
            self.sock = None
            self.running = False

    def disconnect(self):
        if not self.running:
            return
        self.running = False
        try:
            if self.sock:
                try:
                    self.sock.shutdown(socket.SHUT_RDWR)
                except:
                    pass
                self.sock.close()
        finally:
            self.sock = None
            self.connect_btn.config(state=tk.NORMAL)
            self.disconnect_btn.config(state=tk.DISABLED)
            self.send_btn.config(state=tk.DISABLED)
            self.log_message("Disconnected from server")

    def listen_for_messages(self):
        try:
            while self.running and self.sock:
                data = self.sock.recv(BUFFER)
                if not data:
                    break
                text = data.decode(ENCODING).strip()
                # show message
                self.log_message(text)
        except Exception as e:
            # when server disconnects or error occurs
            self.log_message(f"Listener error: {e}")
        finally:
            # auto cleanup
            self.running = False
            try:
                if self.sock:
                    self.sock.close()
            except:
                pass
            # update buttons in main thread
            self.root.after(0, lambda: (self.connect_btn.config(state=tk.NORMAL),
                                        self.disconnect_btn.config(state=tk.DISABLED),
                                        self.send_btn.config(state=tk.DISABLED)))

    def send_message(self):
        if not self.running or not self.sock:
            return
        msg = self.msg_entry.get().strip()
        if not msg:
            return
        try:
            self.sock.sendall(msg.encode(ENCODING))
            # also show locally
            self.log_message(f"You: {msg}")
            self.msg_entry.delete(0, tk.END)
        except Exception as e:
            self.log_message(f"Send error: {e}")

    def log_message(self, text):
        self.chat_display.configure(state='normal')
        self.chat_display.insert(tk.END, text + '\n')
        self.chat_display.configure(state='disabled')
        self.chat_display.see(tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    client = ChatClient(root)
    root.protocol("WM_DELETE_WINDOW", lambda: (client.disconnect(), root.destroy()))
    root.mainloop()
