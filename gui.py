import socket
import tkinter as tk
from tkinter import messagebox

def send_message():
    server_ip = entry_ip.get()
    port = 65432  # must match your server
    message = entry_message.get()
    protocol_choice = protocol_var.get()

    if not server_ip or not message:
        messagebox.showwarning("Input error", "Please enter server IP and message")
        return

    try:
        if protocol_choice == "TCP":
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.connect((server_ip, port))
                s.sendall(message.encode())
                data = s.recv(1024)
                text_response.config(state=tk.NORMAL)
                text_response.delete("1.0", tk.END)
                text_response.insert(tk.END, data.decode())
                text_response.config(state=tk.DISABLED)
        else:  # UDP
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
                s.sendto(message.encode(), (server_ip, port))
                data, _ = s.recvfrom(1024)
                text_response.config(state=tk.NORMAL)
                text_response.delete("1.0", tk.END)
                text_response.insert(tk.END, data.decode())
                text_response.config(state=tk.DISABLED)
    except Exception as e:
        messagebox.showerror("Connection Error", str(e))

# ----------------- GUI -----------------
root = tk.Tk()
root.title("TCP/UDP Client")

tk.Label(root, text="Server IP:").grid(row=0, column=0, padx=5, pady=5, sticky=tk.W)
entry_ip = tk.Entry(root)
entry_ip.grid(row=0, column=1, padx=5, pady=5)
entry_ip.insert(0, "127.0.0.1")  # default local IP

protocol_var = tk.StringVar(value="TCP")
tk.Radiobutton(root, text="TCP", variable=protocol_var, value="TCP").grid(row=1, column=0, padx=5, pady=5)
tk.Radiobutton(root, text="UDP", variable=protocol_var, value="UDP").grid(row=1, column=1, padx=5, pady=5)

tk.Label(root, text="Message:").grid(row=2, column=0, padx=5, pady=5, sticky=tk.W)
entry_message = tk.Entry(root, width=40)
entry_message.grid(row=2, column=1, padx=5, pady=5)

btn_send = tk.Button(root, text="Send", command=send_message)
btn_send.grid(row=3, column=0, columnspan=2, pady=10)

tk.Label(root, text="Response:").grid(row=4, column=0, padx=5, pady=5, sticky=tk.W)
text_response = tk.Text(root, height=5, width=40, state=tk.DISABLED)
text_response.grid(row=5, column=0, columnspan=2, padx=5, pady=5)

root.mainloop()