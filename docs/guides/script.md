# Use the results in a script

Turn replies into an exit status and a CSV file.

## The replies

Each `Reply` has `addr`, `rtt` in milliseconds (`None` on a timeout), `ttl`, `ok` and `error`.
A timeout is a normal reply, so no `try` is needed for it.

## The script

```python
import csv
import sys

from icmpx import ping

host = sys.argv[1] if len(sys.argv) > 1 else "1.1.1.1"
replies = ping(host, count=3, interval=0.5)

with open("ping.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["seq", "addr", "rtt_ms", "error"])
    for reply in replies:
        writer.writerow([reply.seq, reply.addr, reply.rtt, reply.error])

sys.exit(0 if any(reply.ok for reply in replies) else 1)
```

Save it as `check.py`. It exits with status 1 when the host does not answer.

## Use it

=== "Command"

    ```bash
    python check.py 127.0.0.1 && echo up
    ```

=== "Output"

    ```text
    up
    ```

## When a probe cannot be sent

No permission, a name that does not resolve or no route raise an exception. `SocketPermissionError` and
`socket.gaierror` are both kinds of `OSError`, so one `except OSError` covers the three.

## Without code

The command line also sets the exit status: `icmpx ping HOST -c 3` returns 0 when at least one reply arrives.
