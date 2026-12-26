# Hermes Agent

## Architecture

- Deployment managed by Argo CD
- Persistent storage: 20 GiB, local-path-retain
- Model provider: OpenAI Codex (ChatGPT subscription)
- Dashboard authentication: Nous OAuth
- Secret management: SOPS and age
- HTTPS access: Tailscale Kubernetes Operator
- Reverse proxy: NGINX

## Verification

    kubectl -n hermes get pods
    kubectl -n hermes get pvc
    kubectl -n hermes logs deployment/hermes -c hermes

## Model Authentication

    kubectl -n hermes exec -it deployment/hermes -c hermes -- hermes model

## Recovery Test

    kubectl -n hermes delete pod -l app=hermes

Verified that conversations and authentication survive
pod recreation.

## Known Networking Workaround

UDP GSO is disabled on the Tailscale ingress proxy
through a dedicated ProxyClass.

References:
- https://github.com/tailscale/tailscale/issues/20109
- https://github.com/tailscale/tailscale/issues/20858

Revisit this workaround when the upstream issue is resolved.

## Limitations

- Persistent storage is node-local.
- Pod recreation is supported.
- Automatic storage failover is not configured.
- Backups are not yet configured.
- GitOps restores deployment configuration, not lost application data.
