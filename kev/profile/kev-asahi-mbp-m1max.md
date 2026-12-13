---
name: kev-asahi-mbp-m1max
description: Kev's main machine, MacBook Pro 16" M1 Max running Asahi Debian 13
  + Sway, partition/UUID map, unencrypted as of Oct 2026
metadata:
  node_type: memory
  type: project
  originSessionId: sess_eb2b5e78-42ee-4858-b286-e68b29b598bd
---

Kev's only computer is a MacBook Pro 16" M1 Max 2021, 64GB RAM, 1TB NVMe, running Debian 13 trixie Asahi (kernel 6.17.9+deb13.2-asahi), Sway 1.10 via GDM (niri also installed), zsh.

Disk layout (as of 2026-10-30): p1 iBootSystemContainer 500M, p2 macOS APFS 204G (still bootable, kept as safety net), p3 APFS 2.3G, p4 ESP 500M FAT32 (CCEA-8770) at /boot/efi, p5 ext4 1.5G /boot (46ef9a28), p6 ext4 616G / (5e7aa0b2, 248G used), p7 RecoveryOS 5G. Boot chain m1n1 1.4.21 → U-Boot 2025.01 → GRUB 2.12 shim on ESP → kernel from unencrypted p5. NO disk encryption yet, no swap, no zram. cryptsetup 2.7.5 + cryptsetup-initramfs + initramfs-tools already installed. macOS was shrunk (not deleted) by the Asahi Debian installer on 2025-08-15, so the installer can be rerun from macOS if ever needed.

Home 212G. ~/dev 98G Rust/code projects, ~/.local 28G, ~/.cache 14G, ~/.rustup 9.2G, ~/.npm 7.9G, ~/.mozilla 1.2G. 3716 packages, 484 apt-manual. Extra repos protonvpn, docker, box64, google-chrome. dotfiles are a git repo at github.com/crategate/mbp-dts (zsh, nvim, tmux, some .config) with symlinks from home. Heavy AI-tool config dirs with auth tokens (~/.claude, ~/.codex, ~/.zcode, ~/.config, ~/.cc-switch, ~/.hermes, ~/.kimi-code). Flatpak present, no snap. Cron has @reboot ~/alsarestore.sh.

Oct 2026 conclusion from encryption analysis. Asahi Debian installer has no LUKS option, so full reinstall buys nothing toward encryption. Recommended path is offline LUKS2 in-place reencrypt of p6 from an arm64 rescue USB, with external backup + tested rescue USB as prerequisites; separate unencrypted /boot (p5) makes this clean since GRUB never touches LUKS. See [[kev-livelihood-no-wages]] for why data-loss risk matters extra on this machine.

Sway desktop details (Nov 2026): live config at ~/.config/sway/config (autotiling, swaylock on $mod+Ctrl+q, pactl/brightnessctl media keys, bar {} block). His must-dismiss UI pattern is swaynag banners, established by the exit confirm on $mod+Shift+e (`swaynag -t warning -m 'fuck off fr?' -B 'Yes, exit sway' 'swaymsg exit'`); the casual profane message tone is his, match it. Battery sysfs = /sys/class/power_supply/macsmc-battery (Asahi SMC; charger is macsmc-ac, tps6598x-* entries are USB-C PD sources). Added 11/19/26: ~/.config/sway/battery-warn.sh, 60s poll, swaynag warning at <=15% while Discharging, re-arms after recovery or plug-in, launched via `exec` in config. Gotcha: sway `exec` lines fire at session start only and are skipped on `swaymsg reload` (only `exec_always` refires), so a newly added exec needs a manual start or relogin.
