import queue
import time
import random

# створюємо чергу заявок
request_queue = queue.Queue()

# лічильник для унікальних номерів заявок
request_id = 1  

def generate_request():
    """
    Генерує нову заявку та додає її до черги
    """
    global request_id
    request = f" №{request_id}"
    request_queue.put(request)
    print(f"[+] Створено {request}")
    request_id += 1

def process_request():
    """
    Обробляє заявку, якщо черга не пуста
    """
    if not request_queue.empty():
        request = request_queue.get()
        print(f"[-] Обробляється {request}")
    else:
        print("[!] Черга пуста, немає заявок для обробки")

def main():
    print("System is running. Press Ctrl + C to stop.")
    try:
        while True:
            if random.choice([True, False]):
                generate_request()
            process_request()
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n Closing the application.")

if __name__ == "__main__":
    main()
