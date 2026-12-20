from .benchmark import print_report, run_benchmark, write_csv


def main():
    rows = run_benchmark()
    write_csv(rows)
    for r in rows:
        print(r)
    print_report(rows)


if __name__ == "__main__":
    main()