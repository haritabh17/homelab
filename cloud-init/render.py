import argparse
import getpass
import json
import os
import re
from pathlib import Path
from string import Template

# Restrict permissions on newly generated files
os.umask(0o077)

parser = argparse.ArgumentParser(
    description="Generate Cloud-Init configuration"
)

parser.add_argument("--hostname", required=True)
parser.add_argument("--public-key", required=True)
parser.add_argument("--instance-id")

args = parser.parse_args()

if not re.fullmatch(
    r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?",
    args.hostname
):
    parser.error("Invalid hostname")

base = Path(__file__).resolve().parent
output = base / "generated" / args.hostname

public_key = Path(
    args.public_key
).expanduser().read_text().strip()

if not public_key.startswith("ssh-") or "\n" in public_key:
    parser.error("Invalid SSH public key")

tailscale_auth_key = getpass.getpass(
    "Enter Tailscale authentication key: "
).strip()

if not tailscale_auth_key.startswith("tskey-auth-"):
    parser.error("Invalid Tailscale authentication key")

values = {
    "HOSTNAME": json.dumps(args.hostname),
    "INSTANCE_ID": json.dumps(
        args.instance_id or f"iid-{args.hostname}-01"
    ),
    "SSH_PUBLIC_KEY": json.dumps(public_key),
    "TAILSCALE_AUTH_KEY": json.dumps(tailscale_auth_key),
}

output.mkdir(parents=True, exist_ok=True)
output.parent.chmod(0o700)
output.chmod(0o700)

for name in ["user-data", "meta-data"]:
    source = base / "templates" / f"{name}.yaml.tmpl"
    rendered = Template(source.read_text()).substitute(values)

    target = output / name
    target.write_text(rendered)
    target.chmod(0o600)

print(f"Cloud-Init configuration generated: {output}")
