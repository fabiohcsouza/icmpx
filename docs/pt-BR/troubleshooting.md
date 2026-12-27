# Solução de problemas

Mensagens que podem aparecer e o que fazer.

## ICMP needs a ping socket, root or CAP_NET_RAW

Só no Linux: o seu grupo não pode abrir um socket de ping e o processo também não tem socket raw.
Ajuste `net.ipv4.ping_group_range` como em [Permissões](permissions.md).

## Cannot resolve host

O nome não tem endereço IPv4. Confira a grafia e o seu DNS. O icmpx funciona só com IPv4, então um host
que só tem endereço IPv6 não resolve.

## The desktop app needs Python 3.14+

O `icmpx gui` não achou o toolkit desktop. Use Python 3.14 ou mais novo e instale o extra.

```bash
pip install 'icmpx[desktop]'
```

## Um salto mostra `*`

Aquele roteador não respondeu a tempo. É comum roteadores ignorarem os pedidos ou responderem só a alguns.
Se os saltos depois dele respondem, o caminho funciona. Se todos os saltos até o fim ficam calados, um firewall
pode estar descartando ICMP. Um timeout maior ajuda em links lentos: `-W 3`.

## Todos os pings dão timeout

O host ou um firewall pode descartar echo requests. Rode `icmpx trace HOST` para ver até onde os pacotes chegam.
