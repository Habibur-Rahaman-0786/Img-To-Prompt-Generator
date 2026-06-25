import socket

def check_internet():
    """Checks for an active internet connection."""
    try:
        socket.create_connection(("1.1.1.1", 53), timeout=3)
        return True
    except OSError:
        pass
    return False