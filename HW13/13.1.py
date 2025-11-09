def cycle_numbers(nums):
    while True:
        for i in nums:
            yield i
def main():
    n = int(input("Введите количество чисел для вывода "))
    generator = cycle_numbers(n)
    for i in generator:
        print(i)

if __name__ == "__main__":
    main()
