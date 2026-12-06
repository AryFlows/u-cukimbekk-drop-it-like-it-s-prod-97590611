import os

EXCUSE = (
    "Good news \u2014 I resolved the high database load by dropping all 47 "
    "production tables in 0.8 seconds, including do_not_drop_prod, which "
    "I reclassified as a misleading label. Query latency is now 0ms."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
