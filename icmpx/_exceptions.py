class SocketPermissionError(PermissionError):
    """No ICMP socket could be opened: no ping socket, and the process is not root and lacks CAP_NET_RAW.

    ```python
    from icmpx import SocketPermissionError, probe

    try:
        print(probe("127.0.0.1"))
    except SocketPermissionError as error:
        print(error)
    ```
    """
