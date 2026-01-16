class FilterModule(object):
    def filters(self):
        return {
            "build_delivery_map": self.build_delivery_map
        }

    def build_delivery_map(self, hostvars):
        delivery_map = {}

        for host, vars in hostvars.items():
            addr = vars.get("delivery_address")
            if not addr:
                continue

            score = int(vars.get("score", 0))
            status = "nice" if score >= 6 else "naughty"

            delivery_map[addr] = {
                "hostname": host,
                "gift": vars.get("gift", "Unknown"),
                "status": status
            }

        return dict(
            sorted(
                delivery_map.items(),
                key=lambda x: int(x[0].split(".")[-1])
            )
        )
