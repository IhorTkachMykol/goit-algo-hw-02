import queue
import random
import time

request_queue = queue.Queue()
request_id = 0


def generate_request():
    global request_id
    request_id += 1

    request = {
        "id": request_id,
        "type": random.choice(["payment", "support", "bug"]),
    }

    request_queue.put(request)
    print(f"[+] Нова заявка: {request}")


def process_request():
    if not request_queue.empty():
        request = request_queue.get()
        print(f"[✓] Обробка заявки: {request}")
    else:
        print("[!] Черга пуста")


def main():
    print("Натисни Enter для продовження або 'q' для виходу")

    while True:
        user_input = input(">>> ")

        if user_input.lower() == "q":
            print("Вихід з програми...")
            break

        # генерація заявки
        if random.random() < 0.7:
            generate_request()

        # обробка заявки
        process_request()

        time.sleep(0.5)


if __name__ == "__main__":
    main()
