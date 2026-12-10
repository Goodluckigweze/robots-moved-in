"""Water It From the Hallway.

After a week of robot plant-watering, my fern had the sunny reading chair, a strict rota, and a note asking me to water it from the hallway; the robot refilled its saucer and told me to keep my voice down.
"""

import os

JOKE = "After a week of robot plant-watering, my fern had the sunny reading chair, a strict rota, and a note asking me to water it from the hallway; the robot refilled its saucer and told me to keep my voice down."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    print(JOKE)


if __name__ == "__main__":
    main()
