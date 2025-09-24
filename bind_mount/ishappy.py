def isHappy(n: int) -> bool:
    if n < 1 or n >= 2**31:
        return False

    num_set = set()
    while n != 1 and n not in num_set:
        num_set.add(n)
        n = sum(int(digit)**2 for digit in str(n))
    return n == 1



if __name__ == "__main__":
    num0 = 19
    num1 = 2

    sameple0_output = isHappy(num0)
    sameple1_output = isHappy(num1)

    save_path = "bind_mount/output.txt"

    with open(save_path, "w") as f:
        f.write(f"{num0}: {sameple0_output}\n")
        f.write(f"{num1}: {sameple1_output}\n")

    print(f"Results saved to {save_path}")