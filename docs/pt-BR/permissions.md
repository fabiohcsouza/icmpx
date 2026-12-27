# Permissões

Enviar ICMP pode exigir privilégios. O icmpx pede o mínimo que cada sistema permite.

=== "Linux"

    Na maioria dos sistemas não precisa de root. O icmpx tenta duas coisas, nesta ordem.

    **1. Socket de ping sem privilégio.** Permitido quando o seu grupo está em `net.ipv4.ping_group_range`.

    ```bash
    sysctl net.ipv4.ping_group_range            # conferir
    sudo sysctl -w net.ipv4.ping_group_range="0 2147483647"
    ```

    Para manter depois de reiniciar, ponha a configuração em um arquivo em `/etc/sysctl.d/`.

    ```text
    net.ipv4.ping_group_range = 0 2147483647
    ```

    **2. Socket raw.** Usado quando o socket de ping está fechado. Precisa de root ou `CAP_NET_RAW`.

    !!! warning "Atenção"

        Prefira o sysctl. `setcap` no interpretador Python dá sockets raw a todos os scripts que ele roda.

=== "Windows"

    O icmpx usa a API ICMP do sistema. Não precisa de administrador. A API ignora `source`.

=== "macOS"

    O icmpx usa o socket ICMP sem privilégio. Não precisa de root.

Se nenhum socket puder ser aberto, a biblioteca levanta `SocketPermissionError`.
`Client(privileged=True)` pula o socket de ping e sempre usa um socket raw.
