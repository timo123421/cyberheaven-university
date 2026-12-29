# STATUS: Source-only — NOT compiled or mechanically checked on this machine (toolchain not installed)
# Course: PRG-211 / SYS-221 (Reproducible Hermetic Tartarus-Lite NixOS VM Blueprint)
# Scope: Deterministic, air-gapped synthetic cyber-range VM image with read-only /nix/store
#        and explicit external-egress firewall drop rules.

{
  description = "CyberHeaven University (CHU v1.1) — Tartarus-Lite Hermetic Air-Gapped NixOS VM";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-24.11";
  };

  outputs = { self, nixpkgs }:
    let
      system = "x86_64-linux";
      pkgs = import nixpkgs { inherit system; };
    in
    {
      nixosConfigurations.tartarus-lite-vm = nixpkgs.lib.nixosSystem {
        inherit system;
        modules = [
          ({ config, lib, pkgs, ... }: {
            system.stateVersion = "24.11";
            networking.hostName = "tartarus-lite-enclave";

            # Hermetic air-gapped networking: no external default gateway, strict firewall
            networking.useDHCP = false;
            networking.interfaces.eth0.ipv4.addresses = [{
              address = "10.240.20.10";
              prefixLength = 24;
            }];
            networking.interfaces.eth1.ipv4.addresses = [{
              address = "10.240.30.10";
              prefixLength = 24;
            }];
            networking.firewall = {
              enable = true;
              allowPing = false;
              allowedTCPPorts = [ 8443 ];
              extraCommands = ''
                # Explicitly block forwarding and any non-RFC1918 egress
                iptables -P FORWARD DROP
                iptables -A OUTPUT -d 10.240.0.0/16 -j ACCEPT
                iptables -A OUTPUT -o lo -j ACCEPT
                iptables -A OUTPUT -j REJECT --reject-with icmp-net-prohibited
              '';
            };

            # Ephemeral tmpfs /tmp and strict kernel hardening sysctls
            boot.tmp.useTmpfs = true;
            boot.kernel.sysctl = {
              "net.ipv4.ip_forward" = 0;
              "kernel.kptr_restrict" = 2;
              "kernel.dmesg_restrict" = 1;
              "kernel.unprivileged_bpf_disabled" = 1;
              "fs.protected_hardlinks" = 1;
              "fs.protected_symlinks" = 1;
            };

            # Minimal unprivileged range operator account (no root SSH)
            services.openssh = {
              enable = true;
              settings = {
                PermitRootLogin = "no";
                PasswordAuthentication = false;
              };
            };

            users.mutableUsers = false;
            users.users.rangeops = {
              isNormalUser = true;
              description = "CHU Tartarus-Lite Ephemeral Lab Operator";
              extraGroups = [ "systemd-journal" ];
            };

            # Read-only immutable package set for synthetic telemetry verification
            environment.systemPackages = with pkgs; [
              tcpdump
              iproute2
              nftables
              jq
              python312
            ];

            # Deterministic synthetic telemetry heartbeat emitter targeting local collector
            systemd.services.chu-synthetic-telemetry = {
              description = "CHU Synthetic Range Telemetry Emitter (Air-Gapped)";
              wantedBy = [ "multi-user.target" ];
              serviceConfig = {
                DynamicUser = true;
                ProtectSystem = "strict";
                ProtectHome = true;
                PrivateTmp = true;
                NoNewPrivileges = true;
                CapabilityBoundingSet = "";
                RestrictAddressFamilies = [ "AF_INET" "AF_UNIX" ];
                ExecStart = "${pkgs.python312}/bin/python3 -c 'import time; print(\"tartarus-lite heartbeat\", flush=True); time.sleep(3600)'";
                Restart = "on-failure";
              };
            };
          })
        ];
      };

      devShells.${system}.default = pkgs.mkShell {
        name = "chu-tartarus-lite-shell";
        packages = with pkgs; [
          opentofu
          kubectl
          python312
          jq
        ];
      };
    };
}
