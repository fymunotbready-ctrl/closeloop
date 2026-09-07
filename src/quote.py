"""CloseLoop v0 — quote math only."""

from dataclasses import dataclass


@dataclass
class Device:
    name: str
    watts: float
    hours_per_day: float

    def watt_hours(self) -> float:
        return self.watts * self.hours_per_day


def site_watt_hours(devices: list[Device]) -> float:
    return sum(d.watt_hours() for d in devices)


def suggest_system(daily_wh: float, sun_hours: float = 4.5) -> dict:
    if sun_hours <= 0:
        raise ValueError("sun_hours must be positive")
    panel_w = daily_wh / sun_hours
    battery_wh = daily_wh * 1.5
    return {
        "daily_wh": round(daily_wh, 1),
        "panel_w_suggested": round(panel_w, 1),
        "battery_wh_suggested": round(battery_wh, 1),
        "sun_hours_assumed": sun_hours,
    }


def demo() -> dict:
    devices = [
        Device("LED lights", 10, 5),
        Device("LED lights x9 more", 90, 5),
        Device("Phone charging", 15, 3),
        Device("Fan", 60, 6),
    ]
    # 10 lights at 10 W × 5 h = 500 Wh is the unit test; demo uses mixed load
    return suggest_system(site_watt_hours(devices))


if __name__ == "__main__":
    print(demo())
