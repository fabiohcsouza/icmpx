# Troubleshooting

Messages you may see and what to do about them.

## ICMP needs a ping socket, root or CAP_NET_RAW

Linux only: your group cannot open a ping socket and the process has no raw socket either.
Set `net.ipv4.ping_group_range` as shown in [Permissions](permissions.md).

## Cannot resolve host

The name has no IPv4 address. Check the spelling and your DNS. icmpx works over IPv4 only,
so a host that has only an IPv6 address does not resolve.

## The desktop app needs Python 3.14+

`icmpx gui` found no desktop toolkit. Use Python 3.14 or newer and install the extra.

```bash
pip install 'icmpx[desktop]'
```

## A hop shows `*`

That router sent no answer in time. Routers often ignore probes or answer only some of them.
If the hops after it answer, the path works. If every hop up to the end is silent, a firewall may be
dropping ICMP. A longer timeout helps on slow links: `-W 3`.

## Every ping times out

The host or a firewall may drop echo requests. Run `icmpx trace HOST` to see how far the packets get.
