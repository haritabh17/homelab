# Home Lab

A GitOps-managed, multi-architecture Kubernetes home lab
running on Proxmox and Apple Silicon.

## Planned Architecture

- Lenovo Mini PC: K3s control plane and worker
- Apple Mac Mini: K3s worker

## Technology Stack

- Proxmox
- Lume
- Ubuntu Server
- Cloud-Init
- Ansible
- K3s
- Argo CD
- GitHub Actions
- Renovate
- SOPS and age

## Repository Structure

- cloud-init: Reusable VM provisioning templates
- ansible: Server configuration and cluster provisioning
- kubernetes: Infrastructure and application manifests

## Security

Machine-specific configuration and private credentials
are not committed to this repository.
