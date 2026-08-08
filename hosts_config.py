HOSTS = {
    "winserver": {
        "host_name": "Winserver 2hta",
        "items": {
            "70124": ("cpu_util", 0),
            "70136": ("mem_util", 0),
            "70234": ("disk_used_pct", 0),
            "70170": ("net_bits_in", 3),
            "70173": ("net_bits_out", 3),
            "70120": ("context_switches", 0),
            "70596": ("dhcp_status", 3),
            "70598": ("dns_status", 3),
            "70597": ("adds_status", 3),
        }
    },
    "pc1": {
        "host_name": "PC1-Win10 2hta",
        "items": {
            "70254": ("cpu_util", 0),
            "70266": ("mem_util", 0),
            "70362": ("disk_used_pct", 0),
            "70300": ("net_bits_in", 3),
            "70303": ("net_bits_out", 3),
            "70250": ("context_switches", 0),
        }
    },
    "pc2": {
        "host_name": "PC2-Win10 2hta",
        "items": {
            "70381": ("cpu_util", 0),
            "70393": ("mem_util", 0),
            "70445": ("disk_used_pct", 0),
            "70435": ("net_bits_in", 3),
            "70438": ("net_bits_out", 3),
            "70377": ("context_switches", 0),
        }
    },
    "linuxclient": {
        "host_name": "linuxClient-2hta",
        "items": {
            "70532": ("cpu_util", 0),
            "70533": ("mem_util", 0),
            "70574": ("disk_used_pct", 0),
            "70579": ("net_bits_in", 3),
            "70582": ("net_bits_out", 3),
            "70504": ("context_switches", 0),
        }
    },
}