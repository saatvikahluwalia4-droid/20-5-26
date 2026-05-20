def main():
    try:
        n = int(input("Enter n: "))
    except ValueError:
        print("Please enter a valid integer.")
        return

    count = 0
    for i in range(n):
        for j in range(n):
            count += 1

    print(f"For n = {n}, the nested loops execute {count} steps.")
    print("This demonstrates a quadratic time complexity: O(n^2).")


if __name__ == "__main__":
    main()
