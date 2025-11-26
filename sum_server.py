import socket


def run_tcp_sum_server(host: str = "127.0.0.1", port: int = 6060) -> None:
	with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
		server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
		server.bind((host, port))
		server.listen(5)
		print(f"Listening (TCP) on {host}:{port}")
		while True:
			conn, addr = server.accept()
			with conn:
				buf = b""
				while True:
					chunk = conn.recv(4096)
					if not chunk:
						break
					buf += chunk
					while b"\n" in buf:
						line, _, buf = buf.partition(b"\n")
						try:
							parts = line.strip().split()
							if len(parts) != 2:
								raise ValueError("expected two integers")
							a = int(parts[0])
							b = int(parts[1])
							result = a + b
							conn.sendall(f"{result}\n".encode("utf-8"))
						except Exception:
							conn.sendall(b"ERR\n")


if __name__ == "__main__":
	run_tcp_sum_server()

