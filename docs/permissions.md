# Permissions

Sending ICMP may need privileges. icmpx asks for the least each system allows.

=== "Linux"

    Most systems need no root. icmpx tries two things, in order.

    **1. Unprivileged ping socket.** Allowed when your group is in `net.ipv4.ping_group_range`.

    ```bash
    sysctl net.ipv4.ping_group_range            # check
    sudo sysctl -w net.ipv4.ping_group_range="0 2147483647"
    ```

    To keep it after a reboot, add the setting to a file in `/etc/sysctl.d/`.

    ```text
    net.ipv4.ping_group_range = 0 2147483647
    ```

    **2. Raw socket.** Used when the ping socket is closed. It needs root or `CAP_NET_RAW`.

    !!! warning

        Prefer the sysctl. `setcap` on the Python interpreter gives raw sockets to every script
        that interpreter runs.

=== "Windows"

    icmpx uses the system ICMP API. No administrator rights are needed. The API ignores `source`.

=== "macOS"

    icmpx uses the unprivileged ICMP socket. No root is needed.

If no socket can be opened, the library raises `SocketPermissionError`.
`Client(privileged=True)` skips the ping socket and always uses a raw socket.
