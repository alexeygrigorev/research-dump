# ThinkStation PGX boxes

Two Lenovo ThinkStation PGX machines (NVIDIA GB10, aarch64, ~121 GB unified memory, Ubuntu 24.04) on Alexey's home LAN. Set up for remote access on 2026-12-10: SSH from the laptop, win35 and Hetzner, with Tailscale connecting Hetzner.

**Status:** live, verified 2026-12-10.

## Machines

| Alias | Hostname | LAN IP | Tailscale IP |
| --- | --- | --- | --- |
| `pgx1` | `thinkstationpgx-8225` | 192.168.86.61 | 100.96.95.31 |
| `pgx2` | `thinkstationpgx-8ab0` | 192.168.86.62 | 100.78.48.109 |
| `hetzner` | Hetzner server | — | 100.69.98.37 |

- User `alexey` on both boxes, with passwordless sudo (`/etc/sudoers.d/alexey-nopasswd`), also in the `docker` group.
- Docker and the NVIDIA Container Toolkit are installed on both.
- pgx1 holds synced models (about 200 GB on disk). pgx2 was nearly empty at setup time.

## SSH access

- **Laptop and win35 (LAN):** key `id_ed25519_thinkstation_pgx` (fingerprint `SHA256:fYcArxcpN0A93VMm9D7k4a5Qm4EZCpFv4E1+NfOhle4`). One key works for both boxes.
  - The original is in the win35 `User` profile (`C:\Users\User\.ssh`). From the `dev` account, reach it through the `sudo` hop to `User@localhost`.
  - The laptop copy is in `C:\Users\alexey\.ssh`, with `pgx1` and `pgx2` entries in `~/.ssh/config` pointing at the LAN IPs.
- **Hetzner (Tailscale):** key `~/.ssh/id_pgx`, authorized on both boxes. Hetzner's `~/.ssh/config` maps `pgx1` and `pgx2` to the Tailscale IPs, so `ssh pgx1` works there.

## Tailscale

We picked Tailscale over reverse SSH tunnels for reliability. It reconnects on its own after IP or router changes and falls back to relays, and it carries any port, not just SSH.

- **Tailnet:** `datatalks.club`, owner `orin@datatalks.club`. It was created with Google SSO from Orin's Chrome profile on the desktop.
  - Admin: <https://login.tailscale.com/admin/machines>.
  - It started on the Enterprise trial and should fall back to the free plan, which covers this setup.
- **Node key expiry** is disabled for all three machines.
- **All three machines** run the standard `tailscaled` system service.
  - Hetzner joined with `--accept-dns=false`, so its DNS is unchanged.
  - The PGX boxes first ran a rootless userspace daemon. Once sudo was available, they moved to the system service, and their node state was copied, so the IPs stayed the same.
- **Adding a machine:** generate a short-lived (1-day) auth key under Settings → Keys in Orin's profile, then run `sudo tailscale up --auth-key=… --hostname=<name>`. Never commit the key.

## Checks

```bash
# from Hetzner
tailscale status
ssh -o BatchMode=yes pgx1 hostname   # thinkstationpgx-8225
ssh -o BatchMode=yes pgx2 hostname   # thinkstationpgx-8ab0

# on a box that dropped off the tailnet
sudo systemctl status tailscaled
sudo journalctl -u tailscaled -n 50
```

## Services

- **Speech-to-text on pgx2, default: Cohere Transcribe 2.** It runs on vLLM (`vllm/vllm-openai:cohere-asr-v2`) on port 9001 and has been on since 2026-12-10.
  - It was the best open English model in Dec 2026, at 4.39% WER.
  - It gives word timestamps and covers 14 languages, with no Russian and no speaker labels.
- **Speech-to-text on pgx2, alternative: Nemotron 3.5 Transcribe.** It runs as NVIDIA NIM `nemotron-transcribe:1.0.0` (NVFP4) on port 9000 and is off by default.
  - It covers 40 languages, including Russian, and does speaker diarization.
  - The NVIDIA account is `orin@datatalks.club`. Its password and NGC key are in DataOps secrets as `orin.nvidia` and `orin.nvidia-ngc-api-key`.
- **Endpoints, usage and on/off commands:** the `pgx-boxes` skill in bots-management (`references/transcribe.md`).
