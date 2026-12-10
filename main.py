import psutil


def find_client():
    for p in psutil.process_iter(['name']):
        if p.info['name'] != "LeagueClientUx.exe":
            continue

        port = None
        token = None

        try:
            cmdline = p.cmdline()
        except (psutil.AccessDenied, psutil.NoSuchProcess):
            continue  # başka LoL süreci var mı diye bakmanın zararı yok

        for arg in cmdline:
            if arg.startswith('--app-port='):
                port = arg.split('=', 1)[1]
            elif arg.startswith('--remoting-auth-token='):
                token = arg.split('=', 1)[1]

        if port and token:
            return port, token

    return None


def main():
    result = find_client()

    if result is None:
        print("Client açık değil")
        return

    port, token = result
    print(f"Port: {port}")
    print(f"Token: {token}")


if __name__ == "__main__":
    main()