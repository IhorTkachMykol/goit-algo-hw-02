import queue
import random
import time

# створюємо чергу
request_queue = queue.Queue()

# глобальний лічильник заявок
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


# головний цикл
def main():
    while True:
        # випадково генеруємо заявки
        if random.random() < 0.7:
            generate_request()

        # обробляємо заявки
        process_request()

        time.sleep(1)  # пауза для наглядності


if __name__ == "__main__":
    main()